# -*- coding: utf-8 -*-
"""Genera el CV imprimible en LaTeX y lo compila con Tectonic.

Uso:
    python scripts/build_pdf.py [--lang es] [--no-pdf]

Requiere Tectonic: python scripts/setup_tex.py
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMPLATE = os.path.join(ROOT, "templates", "cv.tex")
DIST = os.path.join(ROOT, "dist")

MESES = {
    1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril", 5: "Mayo", 6: "Junio",
    7: "Julio", 8: "Agosto", 9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre",
}


def esc(text: str) -> str:
    """Escapa los caracteres especiales de LaTeX."""
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in str(text))


def fmt_month(value: str | None) -> str:
    if not value:
        return ""
    year, month = value.split("-")
    return f"{MESES[int(month)]} {year}"


def fmt_range(start: str | None, end: str | None, current: bool) -> str:
    if current:
        return f"{fmt_month(start)} -- Presente"
    return f"{fmt_month(start)} -- {fmt_month(end)}"


def months_between(start: str, end: str | None) -> int:
    y1, m1 = int(start[:4]), int(start[5:7])
    if end:
        y2, m2 = int(end[:4]), int(end[5:7])
    else:
        today = date.today()
        y2, m2 = today.year, today.month
    return max(1, (y2 - y1) * 12 + (m2 - m1) + 1)


def fmt_duration(months: int) -> str:
    years, rest = divmod(months, 12)
    parts = []
    if years:
        parts.append(f"{years} año" + ("s" if years > 1 else ""))
    if rest:
        parts.append(f"{rest} mes" + ("es" if rest > 1 else ""))
    return " y ".join(parts) if parts else "1 mes"


def group_by_company(entries: list[dict]) -> list[dict]:
    groups: list[dict] = []
    for entry in entries:
        if groups and groups[-1]["company"] == entry["company"]:
            groups[-1]["entries"].append(entry)
        else:
            groups.append({"company": entry["company"], "entries": [entry]})
    return groups


def replace_region(tex: str, key: str, payload: str) -> str:
    begin = f"%% CV:{key}"
    end = f"%% /CV:{key}"
    i = tex.find(begin)
    j = tex.find(end)
    if i == -1 or j == -1:
        raise SystemExit(f"Marcador {key} no encontrado en templates/cv.tex")
    return tex[:i] + payload.strip() + tex[j + len(end):]


# --------------------------------------------------------------------------
# Renderizadores LaTeX
# --------------------------------------------------------------------------
def render_header(cv: dict) -> str:
    person = cv["person"]
    site = cv["meta"].get("site_url", "").rstrip("/")
    site_label = site.replace("https://", "").replace("http://", "")
    contact = [
        esc(person["location"]),
        esc(person["phone"]),
        rf'\href{{mailto:{person["email"]}}}{{{esc(person["email"])}}}',
        rf'\href{{{person["links"]["linkedin"]}}}{{LinkedIn}}',
        rf'\href{{{person["links"]["github"]}}}{{GitHub}}',
    ]
    if site_label:
        contact.append(rf'\href{{{site}}}{{{esc(site_label)}}}')

    return f"""\\begin{{center}}
{{\\fontsize{{25}}{{27}}\\selectfont\\bfseries {esc(person["name"])}\\par}}
\\vspace{{1pt}}
{{\\fontsize{{10.4}}{{12.4}}\\selectfont\\color{{accent}} {esc(person["title"])}\\par}}
\\vspace{{3pt}}
{{\\fontsize{{8.4}}{{9.8}}\\selectfont\\color{{muted}} {' \\textbar{} '.join(contact)}\\par}}
\\end{{center}}
\\vspace{{-3pt}}"""


def render_profile(cv: dict) -> str:
    return f'{{\\fontsize{{9.7}}{{12.2}}\\selectfont {esc(cv["profile"])}\\par}}'


def render_position(item: dict, group_dates: str, employer: str = "") -> list[str]:
    client = ""
    if item.get("client"):
        client = esc(item["client"])
        if item.get("client_note"):
            client += f" ({esc(item['client_note'])})"
    if client:
        detail = f"Cliente: {client}"
        if employer:
            detail = f"{employer} \\textperiodcentered{{}} {detail}"
    else:
        detail = employer

    job_dates = fmt_range(item["start"], item["end"], item["current"])
    if job_dates == group_dates:
        job_dates = ""

    lines = [
        f"\\cvrole{{{esc(item['role'])}}}{{{job_dates}}}{{{detail}}}",
        "\\begin{itemize}",
    ]
    for bullet in item["bullets"]:
        lines.append(f"\\item \\textbf{{{esc(bullet['lead'])}}} {esc(bullet['text'])}")
    lines.append("\\end{itemize}")
    return lines


def render_experience(cv: dict) -> str:
    blocks = []
    for group in group_by_company(cv["experience"]):
        items = group["entries"]
        start = min(item["start"] for item in items)
        ends = [item["end"] for item in items if item["end"]]
        current = any(item["current"] for item in items)
        end = max(ends) if ends else None
        dates = fmt_range(start, end, current)
        duration = fmt_duration(months_between(start, end))

        header = [f"\\cvgroup{{{esc(group['company'])}}}{{{dates}}}{{{duration}}}"]
        if items[0].get("company_role"):
            header.append(f"\\cvprogress{{{esc(items[0]['company_role'])}}}")

        blocks.append("\\needspace{14\\baselineskip}")
        blocks.extend(header)
        blocks.extend(render_position(items[0], dates))
        for item in items[1:]:
            blocks.append("\\needspace{11\\baselineskip}")
            blocks.extend(render_position(item, dates, esc(group["company"])))
    return "\n".join(blocks)


def render_projects(cv: dict) -> str:
    blocks = []
    for project in cv.get("projects", []):
        stack = " \\textperiodcentered{} ".join(esc(item) for item in project.get("stack", []))
        blocks.append(
            f"\\cvproject{{{esc(project['name'])}}}"
            f"{{{esc(project.get('badge', ''))}}}"
            f"{{{esc(project.get('description', ''))}}}"
            f"{{{stack}}}"
        )
    return "\n".join(blocks)


def render_education(cv: dict) -> str:
    blocks = []
    for item in cv["education"]:
        dates = fmt_range(item["start"], item["end"], False)
        blocks.append(
            f"\\noindent{{\\bfseries {esc(item['institution'])}}}"
            f"\\hfill{{\\footnotesize\\color{{muted}}{dates}}}\\par\n"
            f"{{\\itshape {esc(item['degree'])}}}\\par"
        )
        if item.get("note"):
            blocks.append(
                f"{{\\fontsize{{8.4}}{{10.6}}\\selectfont\\color{{muted}} {esc(item['note'])}}}\\par"
            )
    return "\n".join(blocks)


def render_skills(cv: dict) -> str:
    rows = cv["skills"].get("groups") or []
    return "\n".join(
        f"\\cvskill{{{esc(row['label'])}}}{{{esc(row['items'])}}}" for row in rows
    )


def render_certifications(cv: dict) -> str:
    blocks = []
    for cert in cv.get("certifications", []):
        blocks.append(
            f"\\noindent{{\\bfseries {esc(cert['name'])}}} --- "
            f"{esc(cert['issuer'])}, {esc(cert['year'])}\\par"
        )
    return "\n".join(blocks)


def render_languages(cv: dict) -> str:
    blocks = []
    for language in cv.get("languages", []):
        detail = language.get("level") or language.get("display", "")
        blocks.append(
            f"\\noindent{{\\bfseries {esc(language['name'])}}}: {esc(detail)}\\par"
        )
    return "\n".join(blocks)


# --------------------------------------------------------------------------
# Compilación
# --------------------------------------------------------------------------
def find_tectonic() -> str | None:
    env = os.environ.get("TECTONIC_BIN")
    if env and os.path.exists(env):
        return env
    local = os.path.join(
        ROOT, ".tools", "tectonic", "tectonic.exe" if os.name == "nt" else "tectonic"
    )
    if os.path.exists(local):
        return local
    return shutil.which("tectonic")


def compile_pdf(tex_path: str) -> str:
    tectonic = find_tectonic()
    if not tectonic:
        raise SystemExit(
            "Tectonic no encontrado. Ejecuta: python scripts/setup_tex.py"
        )

    result = subprocess.run(
        [tectonic, "--outdir", DIST, tex_path],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    if result.returncode != 0:
        print(result.stdout)
        raise SystemExit("La compilación LaTeX falló")

    pdf_path = os.path.splitext(tex_path)[0] + ".pdf"
    if not os.path.exists(pdf_path):
        raise SystemExit("Tectonic no generó el PDF esperado")
    return pdf_path


def build(lang: str = "es", make_pdf: bool = True) -> dict[str, str]:
    with open(os.path.join(ROOT, "data", f"cv.{lang}.json"), encoding="utf-8") as fh:
        cv = json.load(fh)
    with open(TEMPLATE, encoding="utf-8") as fh:
        tex = fh.read()

    tex = replace_region(tex, "HEADER", render_header(cv))
    tex = replace_region(tex, "PROFILE", render_profile(cv))
    tex = replace_region(tex, "EXPERIENCE", render_experience(cv))
    tex = replace_region(tex, "PROJECTS", render_projects(cv))
    tex = replace_region(tex, "EDUCATION", render_education(cv))
    tex = replace_region(tex, "SKILLS", render_skills(cv))
    tex = replace_region(tex, "CERTIFICATIONS", render_certifications(cv))
    tex = replace_region(tex, "LANGUAGES", render_languages(cv))

    if "%% CV:" in tex:
        raise SystemExit("Quedaron marcadores sin resolver en templates/cv.tex")

    os.makedirs(DIST, exist_ok=True)
    base = cv["meta"]["file_name"]
    tex_path = os.path.join(DIST, base + ".tex")
    with open(tex_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(tex)

    result = {"tex": tex_path}
    if make_pdf:
        result["pdf"] = compile_pdf(tex_path)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Genera el CV imprimible en LaTeX")
    parser.add_argument("--lang", default="es")
    parser.add_argument("--no-pdf", action="store_true")
    args = parser.parse_args()

    result = build(args.lang, not args.no_pdf)
    for key, value in result.items():
        print(f"{key.upper()}: {os.path.relpath(value, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
