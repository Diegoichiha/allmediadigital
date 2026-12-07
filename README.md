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
- No se migraron las páginas sin enlace en la navegación (propuestas, landings, precios, `home-v2`).
- Sectores, equipos por especialidad e informe de auditoría: texto redactado para el rediseño, por validar. Con medios, equipo o testimonios reales se reemplazan en `build.py`.
