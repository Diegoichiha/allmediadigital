# All Digital Media: rediseño del sitio

Sitio estático bilingüe: portadas en `/` y `/es/`, y las páginas del sitio actual (las enlazadas desde su navegación) en las mismas direcciones.

- Textos de las portadas: `build.py`.
- Textos de las páginas internas: `content/*.json`.
- Estilos en `assets/styles.css`, interacciones en `assets/main.js`.
- Los `index.html` se generan; no editarlos a mano.

Generar:

```
python build.py
```

Los formularios usan Netlify Forms con los mismos nombres del sitio actual.

## Por solicitar o confirmar

- Teléfono real (el sitio actual muestra el de ejemplo (305) 555-1234; aquí se quitó).
- Enlace del portal de clientes, si existe ("Log in" muestra "próximamente").
- Versiones en español de casos y artículos, que hoy solo están en inglés.
- Se migraron todas las páginas del sitemap actual salvo `home-v2` (copia de la home) y las 3 propuestas privadas a clientes (`proposal/emma-sacks`, `es/propuesta-kling-cake`, `es/propuesta-hotel-b3-sibelius-cuatro-bistro`): son documentos de clientes, no deberían ser públicos.
- Blog: `blog.py` + `blog_posts.py` generan índice, artículos y relacionados (EN/ES). Los 4 artículos anteriores están en `content/posts/` (solo inglés). Los 3 artículos de Nano Banana 3 (9 dic 2026) están en EN y ES, con fuentes citadas; revisar cifras y precios en la página oficial de Google antes de promocionarlos.
- Sectores y equipos por especialidad: texto redactado para el rediseño, por validar. Con medios, equipo o testimonios reales se reemplazan en `build.py`.
