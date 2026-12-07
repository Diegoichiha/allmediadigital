# All Digital Media: rediseño del sitio

Sitio estático bilingüe: portadas en `/` y `/es/`, y las páginas internas del sitio actual en las mismas direcciones.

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
- Testimonios de la página de branding para diseñadores de interiores (se quitaron hasta confirmarlos).
- Enlace del portal de clientes, si existe ("Log in" muestra "próximamente").
- Versiones en español de casos, artículos, precios, industrias y demás páginas que hoy solo están en inglés.
- No se migraron: las propuestas para clientes (Hotel B3, Kling Cake, Emma Sacks) ni el borrador `home-v2`.
