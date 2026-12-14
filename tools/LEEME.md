# Cómo se genera la web

Desde el 14-dic-2026 la web sale de un solo generador, `tools/site.py`. Los `index.html` publicados **se generan**: no se editan a mano. El sistema anterior (`src/template.html`, `tools/build.py`, `tools/prerender.js` y `js/`) ya no existe.

```bash
python3 tools/site.py                    # páginas, sitemaps y robots.txt (usa las fotos ya generadas en img/r/)
python3 tools/site.py --fotos CARPETA    # además regenera img/r/ desde las exportaciones fNNN.jpg (unos 5 min)
python3 tools/enlaces.py                 # comprueba que no hay enlaces ni recursos internos rotos
```

Solo necesita Python 3 y, para `--fotos`, Pillow con AVIF (Pillow 11.3 o posterior). No hay JavaScript de terceros, cookies, `localStorage` ni estadística: el único script de cada página abre y cierra el menú y envía el formulario del área de clientes.

## Qué hay en cada sitio

| Archivo | Qué es |
| --- | --- |
| `tools/site.py` | Generador: rutas, plantillas HTML, JSON-LD, sitemaps, robots y guardia. Las fotos de cada serie están en `SERIES`; los recortes y el JPG que se declara, en `FOTOS`. |
| `tools/site.css` | Estilos (base: la maqueta aprobada). Se incrustan en cada página. |
| `tools/textos/lineas.json` | Textos de las 8 líneas, ES y EU (de `6-textos-lineas.md`). |
| `tools/textos/paginas.py` | Portadas ES/EU/EN, contacto, preguntas frecuentes, sobre mí, menú y pie. |
| `tools/textos/legal.json` | Aviso legal, privacidad y cookies ES, EU y EN (de `7-legal.md`). |
| `tools/textos/guia.json` | Guía de Gipuzkoa (texto publicado). |
| `tools/textos/seo.json` | Title, H1 y meta description de cada URL (5-seo §3). El H1 de cada línea tiene que coincidir con el de `lineas.json`. |
| `tools/textos/alts.json` | Texto alternativo ES y EU de cada foto (3-fotos §1). |
| `fonts/` | Bodoni Moda, Jost e IBM Plex Mono, alojadas en la web (subconjuntos latinos, licencia OFL). |
| `img/r/` | Fotos del diseño nuevo: AVIF y WebP a 360–1200 px y el JPG que se declara cuando la foto no estaba publicada antes. |
| `img/*.jpg`, `img/m/` | Fotos de la web anterior. Se quedan porque siguen indexadas; algunas se reutilizan como URL declarada. |

## Páginas (32)

- Portadas: `/` (euskera), `/es/`, `/en/`.
- Líneas (ES / EU): book-retrato / erretratua, parejas / bikoteak, familia / familia, deporte / kirola, naturaleza / natura, embarazo / haurdunaldia, marcas / markak, eventos / ekitaldiak.
- Guía de Gipuzkoa: `/es/sesion-de-fotos-gipuzkoa/`, `/argazki-saioa-gipuzkoa/`.
- Nuevas: `/es/sobre-mi/` `/nori-buruz/`, `/es/contacto/` `/harremanetan/` (con el área de clientes), `/es/preguntas-frecuentes/` `/galderak/`, `/es/aviso-legal/` `/lege-oharra/`, `/es/privacidad/` `/pribatutasuna/` (cookies en `#cookies` / `#cookieak`) y `/en/legal/`.

## Tareas habituales

- **Cambiar un texto:** edita el archivo de `tools/textos/` y vuelve a generar.
- **Foto nueva:** exporta `fNNN.jpg` a 2000 px, añádela a `FOTOS` (y su alt a `alts.json`), ponla en `SERIES` y genera con `--fotos`.
- **Opinión nueva:** campo `opinion` de la línea en `lineas.json`. Las opiniones van literales en castellano en todas las versiones.
- **Guardia:** `site.py` se para sin escribir nada si alguna página lleva precios, «Reservar», WhatsApp, un teléfono, bodas o preboda, `localStorage`/`sessionStorage`/cookies, Google Fonts, Cloudflare, marcas de borrador, o «Euskadi», «País Vasco» o «Basque Country» fuera del JSON-LD. También se para si en la raíz hay una carpeta con punto (salvo `.git`) que esté en el repo o fuera de `.gitignore`: con `.nojekyll`, Pages la publicaría. Las 21 URL antiguas tienen que seguir existiendo.
- **Search Console:** después de publicar, reenviar `sitemap.xml` y `sitemap-imagenes.xml`.
