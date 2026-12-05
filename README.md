# 📄 Kevin Cepeda — CV Web + CV LaTeX

[![Live Demo](https://img.shields.io/badge/demo-en%20vivo-brightgreen?style=for-the-badge&logo=githubpages)](https://cyborgk27.github.io/cv/)
[![PDF](https://img.shields.io/badge/CV-PDF-red?style=for-the-badge&logo=adobeacrobatreader)](https://cyborgk27.github.io/cv/dist/Kevin_Cepeda_CV.pdf)
[![LinkedIn](https://img.shields.io/badge/linkedin-conectar-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/kevincepeda27/)

Currículum de **Kevin Cepeda** — Ingeniero de Software Full Stack (.NET 8 / Angular) con foco en banca, seguridad de aplicaciones y observabilidad.

El repositorio mantiene **dos salidas desde una sola fuente de verdad**:

| Salida | Archivo | Uso |
|---|---|---|
| CV web interactivo | `index.html` | Compartir por LinkedIn / WhatsApp |
| CV imprimible (LaTeX) | `dist/Kevin_Cepeda_CV.pdf` | Postulaciones y ATS |

**Demo:** [cyborgk27.github.io/cv](https://cyborgk27.github.io/cv/) · **PDF:** [descargar](https://cyborgk27.github.io/cv/dist/Kevin_Cepeda_CV.pdf)

---

## 🏗️ Arquitectura

```
cv/
├─ data/
│  └─ cv.es.json              ← ÚNICA fuente de verdad (contenido)
├─ templates/
│  ├─ index.html.tpl          ← maqueta del sitio (placeholders {{KEY}})
│  └─ cv.tex                  ← plantilla LaTeX (marcadores %% CV:KEY)
├─ scripts/
│  ├─ build.py                ← orquesta todo
│  ├─ build_site.py           ← JSON + tpl → index.html + SEO
│  ├─ build_pdf.py            ← JSON + tex → dist/*.tex + *.pdf
│  ├─ setup_tex.py            ← descarga Tectonic portátil (sin admin)
│  └─ gen_assets.py           ← opcional: regenera OG image y favicons
├─ assets/
│  ├─ logos/                  ← logos de clientes y empleadores
│  ├─ icons/                  ← favicon.svg, favicon-32/16.png, apple-touch-icon.png
│  └─ og/                     ← og-source.html + og-image.png (1200×630)
├─ dist/
│  ├─ Kevin_Cepeda_CV.tex     ← generado (editable para ajustes puntuales)
│  └─ Kevin_Cepeda_CV.pdf     ← generado
├─ index.html                 ← GENERADO (no editar a mano)
├─ robots.txt · sitemap.xml · site.webmanifest   ← GENERADOS
├─ css/ · js/
└─ .github/workflows/build.yml
```

> ⚠️ `index.html`, `robots.txt`, `sitemap.xml`, `site.webmanifest` y `dist/` son **artefactos generados**. Si los editas a mano, el siguiente build los sobrescribe.

## 🎨 Diseño

Identidad **dossier técnico + bento de clientes**, no el portafolio "terminal" genérico:

- **Bento asimétrico** con los logos de Banco Guayaquil, Integrity Solutions, Viamatica, Agrosoft Latam, Intecav/BVG, Banco Machala y ARCSA. Banco Guayaquil ocupa la tarjeta 2×2 y es el único bloque con color pleno; el resto de logos se muestra en color atenuado y se revela al hover.
- **Hero full-bleed:** banda verde papel de borde a borde y bento que llega al borde derecho en desktop; el texto sigue alineado a la retícula de 1200 px.
- **Paleta:** papel `#f3f4ef`, tinta `#101613`, verde pino `#0f4b3a` y el magenta de Banco Guayaquil solo dentro de su tarjeta.
- **Tipografía:** Newsreader (nombre y titulares), Instrument Sans (texto) e IBM Plex Mono únicamente para fechas y cifras.
- **Light-first**, sin toggle de tema: mejor para reclutadores, capturas y adjuntos.
- Secciones orientadas a clientes: **Cómo puedo ayudar** y una banda de contacto con email, WhatsApp, LinkedIn, GitHub y descarga del PDF.
- `prefers-reduced-motion`, foco visible y contraste AA.

Los logos se usan de forma nominativa para identificar clientes y empleadores; son marcas de sus respectivos propietarios (se indica en el pie).

## ✍️ Cómo actualizar el CV

1. Edita **solo** `data/cv.es.json`:
   - `person` → nombre, titular, tagline, contacto, SEO
   - `profile` → párrafo de perfil
   - `clients[]` → `name`, `logo`, `relationship`, `context`, `feature`, `tone`, `metrics` o `mark` (wordmark cuando no hay logo)
   - `services[]` → `title`, `description`
   - `availability` y `facts`
   - `experience[]` → `company`, `client`, `role`, `start`/`end` en formato `YYYY-MM`, `current`, `tech` (ids de `filters`), `bullets[]`
   - `education`, `skills`, `certifications`, `languages`
2. Regenera:

```bash
python scripts/build.py
```

3. Revisa `index.html` y `dist/Kevin_Cepeda_CV.pdf`, y haz commit de **ambos** junto con el JSON y el `.tex`.

### Probar el sitio en local

No abras `index.html` con doble clic: sirve el repo por HTTP para que el PDF se descargue con su nombre.

```bash
python -m http.server 8000
# http://localhost:8000/
```

Con `file://` algunos navegadores ignoran el atributo `download`; en ese caso el PDF se abre en el visor o en otra pestaña.

### Reglas de contenido

- **Fechas reales y verificables.** Deben coincidir con LinkedIn; si no, un background check lo detecta.
- **Un cliente por entrada.** Los proyectos de un mismo empleador van como entradas separadas con la misma `company` y se agrupan automáticamente en el PDF (con `company_role` para la progresión de rol).
- **Nada de tecnología sin respaldo** en algún bullet.

### Agregar un idioma

```bash
cp data/cv.es.json data/cv.en.json   # traduce los valores, ajusta meta.lang
python scripts/build.py --lang en
```

`build_site.py` emitirá `index.html` para ese idioma. Para publicar ambos, sirve `es` en la raíz y `en` en una subcarpeta (pendiente: selector de idioma en el header).

---

## 🧰 Requisitos

- **Python 3.10+** (solo librería estándar para el build).
- **Tectonic** (motor LaTeX portátil). No requiere permisos de administrador ni TeX Live:

```bash
python scripts/setup_tex.py
```

El script descarga una versión fijada (`0.17.0`) en `.tools/tectonic/`, verifica su SHA-256 y la deja lista. `.tools/` está en `.gitignore`.

- **Playwright** (opcional, solo para regenerar la tarjeta Open Graph y los favicons).

## 🖼️ Imágenes de marca y logos

`assets/og/og-source.html` es la fuente de la tarjeta Open Graph. Para regenerar los PNG:

```bash
pip install playwright && playwright install chromium
python scripts/gen_assets.py
```

Los PNG están versionados, así que **el CI no necesita Playwright**: solo se regeneran cuando cambias el diseño de la tarjeta.

Los logos de `assets/logos/` se obtuvieron de los sitios oficiales. Si agregas uno nuevo, guárdalo con fondo transparente y nómbralo en minúsculas (`empresa.svg` / `empresa.png`).

## 📄 CV en LaTeX

- Plantilla: `templates/cv.tex`.
- Contenido dinámico: bloques `%% CV:KEY` que `build_pdf.py` reemplaza desde el JSON.
- Salida: `dist/Kevin_Cepeda_CV.tex` y `dist/Kevin_Cepeda_CV.pdf`.
- Diseño ATS: una columna, texto seleccionable, fuentes Libertinus, sin tablas ni gráficos.
- Límite: **máximo 2 páginas** (lo verifica el CI con `pdfinfo`).

Para ajustar el estilo del PDF (márgenes, tamaños, colores), edita el preámbulo de `templates/cv.tex`. Para ajustar el contenido, edita el JSON.

---

## ✅ Verificación

```bash
python scripts/build.py --check   # falla si index.html está desincronizado o falta el PDF
```

En CI este comando corre antes del build: si alguien edita `index.html` a mano y olvida el JSON, el pipeline falla.

Comprobación local adicional del PDF:

```bash
pdfinfo dist/Kevin_Cepeda_CV.pdf | grep Pages   # debe ser <= 2
pdftotext dist/Kevin_Cepeda_CV.pdf - | head     # el texto debe ser legible por ATS
```

---

## 🚀 Despliegue

Cada push a `main` dispara `.github/workflows/build.yml`:

1. Instala `poppler-utils` y cachea Tectonic.
2. Ejecuta `python scripts/setup_tex.py`.
3. Corre `--check` y luego `build.py`.
4. Verifica que el PDF no exceda 2 páginas.
5. Publica `index.html`, `css/`, `js/`, `assets/` y `dist/` en GitHub Pages.

---

## ✉️ Contacto

- **Email:** [cepedayupanqui.kevin@gmail.com](mailto:cepedayupanqui.kevin@gmail.com)
- **LinkedIn:** [linkedin.com/in/kevincepeda27](https://www.linkedin.com/in/kevincepeda27/)
- **GitHub:** [github.com/Cyborgk27](https://github.com/Cyborgk27)
- **WhatsApp:** [+593 991 713 814](https://wa.me/593991713814)
