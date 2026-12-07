# All Digital Media: rediseño del home

Sitio estático bilingüe (inglés en `/`, español en `/es/`).

- Los textos se editan en `build.py`; `index.html` y `es/index.html` se generan.
- Estilos en `assets/styles.css`, interacciones en `assets/main.js`.

Generar:

```
python build.py
```

## Pendiente

- Hosting: el formulario usa Netlify Forms y no envía en otro servidor.
- "Log in" muestra un aviso de "próximamente"; falta la URL del portal, si existe.
- Las páginas internas enlazan a alldigitalmedia.com (solo se rediseñó el home).
- Validar los textos en español.
