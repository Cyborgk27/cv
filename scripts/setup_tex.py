# -*- coding: utf-8 -*-
"""Descarga Tectonic (motor LaTeX portátil) dentro del repositorio.

No requiere permisos de administrador ni modificar el PATH.

    python scripts/setup_tex.py            # descarga si falta
    python scripts/setup_tex.py --force    # vuelve a descargar
    python scripts/setup_tex.py --check    # solo informa la ruta
"""
from __future__ import annotations

import argparse
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import tarfile
import urllib.request
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOOLS = os.path.join(ROOT, ".tools", "tectonic")
VERSION = "0.17.0"
BASE_URL = f"https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%40{VERSION}"

# plataforma -> (archivo, sha256, formato)
TARGETS: dict[tuple[str, str], tuple[str, str, str]] = {
    ("Windows", "AMD64"): (
        f"tectonic-{VERSION}-x86_64-pc-windows-msvc.zip",
        "f61ce51f0b0ade1015b7de7ef368541c5424e9756ecbd0d7af97d6d48030845f",
        "zip",
    ),
    ("Linux", "x86_64"): (
        f"tectonic-{VERSION}-x86_64-unknown-linux-musl.tar.gz",
        "8533d07f9ccbd7a65824b9e0459041bca34af1eb33daba48f59215593753a3b7",
        "tar.gz",
    ),
    ("Linux", "aarch64"): (
        f"tectonic-{VERSION}-aarch64-unknown-linux-musl.tar.gz",
        "b10954a95404f3ab2328d2fa59a5ebab8e657f893fab096f98be8db7c0c979b8",
        "tar.gz",
    ),
    ("Darwin", "x86_64"): (
        f"tectonic-{VERSION}-x86_64-apple-darwin.tar.gz",
        "7c90ef5b6ddb1eb1937e4337add5237b79338e4b9676459fa91187d24d6cdf80",
        "tar.gz",
    ),
    ("Darwin", "arm64"): (
        f"tectonic-{VERSION}-aarch64-apple-darwin.tar.gz",
        "a3f1cac7c5678f01661a92212f58480ae3b0634115d880dbc59e2953ded45667",
        "tar.gz",
    ),
}

BINARY = "tectonic.exe" if os.name == "nt" else "tectonic"


def local_binary() -> str:
    return os.path.join(TOOLS, BINARY)


def find_tectonic() -> str | None:
    env = os.environ.get("TECTONIC_BIN")
    if env and os.path.exists(env):
        return env
    if os.path.exists(local_binary()):
        return local_binary()
    return shutil.which("tectonic")


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, destination: str) -> None:
    request = urllib.request.Request(url, headers={"User-Agent": "cv-build/1.0"})
    with urllib.request.urlopen(request, timeout=120) as response, open(destination, "wb") as fh:
        shutil.copyfileobj(response, fh)


def extract(archive: str, kind: str) -> None:
    if kind == "zip":
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(TOOLS)
    else:
        with tarfile.open(archive, "r:gz") as tf:
            try:
                tf.extractall(TOOLS, filter="data")
            except TypeError:  # Python < 3.12
                tf.extractall(TOOLS)

    for root, _dirs, files in os.walk(TOOLS):
        if BINARY in files:
            found = os.path.join(root, BINARY)
            os.chmod(found, 0o755)
            if os.path.abspath(found) != os.path.abspath(local_binary()):
                shutil.move(found, local_binary())
            return
    raise SystemExit("No se encontró el binario de Tectonic dentro del archivo descargado")


def version_of(binary: str) -> str:
    try:
        result = subprocess.run(
            [binary, "--version"], capture_output=True, text=True, timeout=30
        )
        return (result.stdout or result.stderr).strip().splitlines()[0]
    except (OSError, subprocess.SubprocessError, IndexError):
        return "versión desconocida"


def main() -> int:
    parser = argparse.ArgumentParser(description="Instala Tectonic de forma portátil")
    parser.add_argument("--force", action="store_true", help="Descarga aunque ya exista")
    parser.add_argument("--check", action="store_true", help="No descarga: solo reporta")
    args = parser.parse_args()

    existing = find_tectonic()
    if existing and not args.force:
        print(f"Tectonic disponible: {existing}")
        print(version_of(existing))
        return 0
    if args.check:
        print("Tectonic no está instalado. Ejecuta: python scripts/setup_tex.py")
        return 1

    key = (platform.system(), platform.machine())
    if key not in TARGETS:
        print(f"Plataforma no soportada: {key[0]} / {key[1]}")
        print("Instala Tectonic manualmente y define TECTONIC_BIN.")
        return 1

    filename, expected, kind = TARGETS[key]
    os.makedirs(TOOLS, exist_ok=True)
    archive = os.path.join(TOOLS, filename)

    print(f"Descargando {filename} ...")
    try:
        download(f"{BASE_URL}/{filename}", archive)
    except Exception as exc:  # noqa: BLE001 - mensaje útil al usuario
        print(f"No se pudo descargar: {exc}")
        print("Alternativa: winget install MiKTeX.MiKTeX y define TECTONIC_BIN.")
        return 1

    actual = sha256(archive)
    if actual != expected:
        os.remove(archive)
        print("La verificación SHA-256 falló. Descarga abortada.")
        return 1

    extract(archive, kind)
    os.remove(archive)

    if not os.path.exists(local_binary()):
        print("La extracción no produjo el binario esperado.")
        return 1

    print(f"Instalado en {local_binary()}")
    print(version_of(local_binary()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
