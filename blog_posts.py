"""Artículos nuevos del blog (EN y ES). Fuente de los datos: anuncio oficial de Google del 8 de diciembre de 2026 y la prensa que lo cubrió."""

IMG = "https://images.unsplash.com/photo-{}?w=1600&h=900&fit=crop&q=75&auto=format"

SRC = {
    "g": ("https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/", "Google: Nano Banana 3 brings precise creative control to your images"),
    "ga": ("https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/", "Google: Introducing Nano Banana 3 and a fresh new image experience in Gemini"),
    "9": ("https://9to5google.com/2026/12/08/nano-banana-3-launch/", "9to5Google: Google rolling out Nano Banana 3"),
    "aa": ("https://www.androidauthority.com/google-gemini-nano-banana-3-3743990/", "Android Authority: Google launches Nano Banana 3"),
    "sa": ("https://siliconangle.com/2026/12/08/googles-nano-banana-3-launches-with-more-precise-editing-tools/", "SiliconANGLE: Nano Banana 3 launches with more precise editing tools"),
}


def sources(keys, es):
    head = "Fuentes" if es else "Sources"
    note = ("Consultadas el 9 de diciembre de 2026. Los detalles de disponibilidad y precios pueden cambiar: confirma siempre en la página oficial de Google."
            if es else "Checked on December 9, 2026. Availability and pricing details can change: always confirm on Google's official pages.")
    items = "".join(f'<li><a href="{SRC[k][0]}" target="_blank" rel="noopener">{SRC[k][1]}</a></li>' for k in keys)
    return f'<h2 id="sources">{head}</h2><ul class="bl-sources">{items}</ul><p class="bl-note">{note}</p>'


POSTS = [
    {
        "slug": "nano-banana-3-what-changes-for-marketing", "slug_es": "nano-banana-3-que-cambia-para-marketing",
        "cat": ("AI &amp; creative", "IA y creatividad"),
        "date": "2026-12-09",
        "cover": IMG.format("1677442136019-21780ecad995"),
        "tags": (["Nano Banana 3", "Google Gemini", "AI images", "Creative"], ["Nano Banana 3", "Google Gemini", "Imágenes con IA", "Creatividad"]),
        "en": {
            "title": "Nano Banana 3 is here: what changes for marketing teams",
            "desc": "Google launched Nano Banana 3 on December 8, 2026. Here is what is new, where you can use it and what it means for marketing teams.",
            "body": """
<p>On December 8, 2026, Google launched <strong>Nano Banana 3</strong>, the new version of its image model, and described it as its most precise image model so far. The headline is not prettier pictures. It is <em>control</em>: being able to change one thing in an image without the rest of it moving.</p>
<h2 id="what-launched">What Google launched</h2>
<p>According to Google's announcement, the model is rolling out in the Gemini app, Google Search and Gemini Notebook, and developers can reach it through the Gemini API and Google AI Studio. It also appears in Google Flow, Google Antigravity and Google's productivity apps, and Google says it is coming to tools such as Adobe, Figma and ComfyUI.</p>
<p>The Gemini app also gets a redesigned image experience: a gallery, templates, and an editor with restyle, select, resize and erase tools.</p>
<h2 id="features-that-matter">The features that matter for marketing</h2>
<ul>
<li><strong>Select and edit one object.</strong> Tap, doodle or describe what you want to change, and the rest of the image stays as it was. Think of rewriting the headline on a poster or recoloring a jacket.</li>
<li><strong>Layers.</strong> A flat image can be split into background, objects and text, with the hidden areas behind each piece filled in.</li>
<li><strong>Exact colors and fonts.</strong> You can ask for a specific hex color or name a font for text inside the image.</li>
<li><strong>Transparent backgrounds.</strong> The model can generate images with a transparent background, ready to drop into a layout.</li>
<li><strong>Layered SVG.</strong> Editable vector output is offered through the Gemini API and Flow.</li>
<li><strong>Crisp text and translation.</strong> It can render clean text or translate the copy inside an existing visual.</li>
<li><strong>Consistency.</strong> Characters, products and style are meant to stay recognizable across scenes, and in the Gemini app you can save a custom style and call it with an @mention.</li>
<li><strong>Resolution.</strong> Google describes native 1K and 2K output with upscaling to 4K and 8K.</li>
</ul>
<h2 id="why-it-matters">Why it matters for a marketing team</h2>
<p>Most of the cost of visual marketing is not the first image. It is the variations: another size, another language, another season, another offer. A model that can change one element and leave the rest alone moves that work from "start over" to "edit".</p>
<p>It also changes who can do the work. Resizing to 16:9, 4:3, 1:1, 3:4 and 9:16 now sits inside the Gemini app editor, which is useful for small teams that do not have a designer on call.</p>
<h2 id="check-first">What to check before you rely on it</h2>
<ul>
<li><strong>Access and limits vary by plan.</strong> Google says all Gemini users aged 18 and over can use it, with limits that depend on the subscription. The Gemini API path requires the paid tier.</li>
<li><strong>Pricing.</strong> Google's announcement does not list API pricing. One outlet reports the same price as the previous model, so check Google's pricing page before you plan a budget.</li>
<li><strong>Provenance.</strong> Every generated or edited image carries an invisible SynthID watermark and C2PA Content Credentials.</li>
<li><strong>Human review.</strong> Prices, legal lines and names inside an image still need a person to read them before anything is published.</li>
</ul>
<h2 id="our-take">Our take</h2>
<p>We have not yet run Nano Banana 3 on client work, so we are not going to promise results. What we will do is test it on real creative briefs, measure how many rounds of edits it saves, and keep a person in charge of every final file. If you want to know where a tool like this could save time in your own marketing, that is exactly what a free audit looks at.</p>
""",
        },
        "es": {
            "title": "Llegó Nano Banana 3: qué cambia para los equipos de marketing",
            "desc": "Google lanzó Nano Banana 3 el 8 de diciembre de 2026. Qué trae de nuevo, dónde usarlo y qué significa para tu equipo de marketing.",
            "body": """
<p>El 8 de diciembre de 2026 Google lanzó <strong>Nano Banana 3</strong>, la nueva versión de su modelo de imágenes, y lo presentó como el más preciso hasta ahora. La noticia no son imágenes más bonitas, sino el <em>control</em>: poder cambiar una sola cosa en una imagen sin que el resto se mueva.</p>
<h2 id="que-lanzo">Qué lanzó Google</h2>
<p>Según el anuncio de Google, el modelo se está desplegando en la app de Gemini, en Google Search y en Gemini Notebook, y los desarrolladores pueden usarlo con la API de Gemini y Google AI Studio. También llega a Google Flow, Google Antigravity y las aplicaciones de productividad de Google, y la empresa dice que vendrá a herramientas como Adobe, Figma y ComfyUI.</p>
<p>La app de Gemini estrena además una experiencia de imágenes rediseñada: galería, plantillas y un editor con herramientas para restilizar, seleccionar, cambiar el tamaño y borrar.</p>
<h2 id="funciones-que-importan">Las funciones que importan para marketing</h2>
<ul>
<li><strong>Seleccionar y editar un objeto.</strong> Tocas, dibujas o describes lo que quieres cambiar y el resto de la imagen queda igual. Por ejemplo, reescribir el titular de un afiche o cambiarle el color a una chaqueta.</li>
<li><strong>Capas.</strong> Una imagen plana se puede separar en fondo, objetos y texto, rellenando las zonas que quedaban ocultas detrás de cada pieza.</li>
<li><strong>Colores y tipografías exactos.</strong> Puedes pedir un color hexadecimal concreto o nombrar la fuente del texto dentro de la imagen.</li>
<li><strong>Fondos transparentes.</strong> El modelo puede generar imágenes con fondo transparente, listas para ponerlas en un diseño.</li>
<li><strong>SVG por capas.</strong> La salida vectorial editable está disponible con la API de Gemini y en Flow.</li>
<li><strong>Texto nítido y traducción.</strong> Puede escribir texto limpio o traducir el texto de una imagen ya hecha.</li>
<li><strong>Consistencia.</strong> Los personajes, productos y el estilo deben mantenerse reconocibles entre escenas, y en la app de Gemini puedes guardar un estilo propio y llamarlo con una @mención.</li>
<li><strong>Resolución.</strong> Google habla de salida nativa en 1K y 2K, con ampliación a 4K y 8K.</li>
</ul>
<h2 id="por-que-importa">Por qué le importa a un equipo de marketing</h2>
<p>La mayor parte del costo del marketing visual no está en la primera imagen, sino en las variaciones: otro tamaño, otro idioma, otra temporada, otra oferta. Un modelo que cambia un elemento y deja el resto intacto convierte ese trabajo de "empezar de nuevo" en "editar".</p>
<p>También cambia quién puede hacerlo. Cambiar a 16:9, 4:3, 1:1, 3:4 y 9:16 ya está dentro del editor de la app de Gemini, lo que ayuda a equipos pequeños sin un diseñador disponible.</p>
<h2 id="revisar-primero">Qué revisar antes de depender de él</h2>
<ul>
<li><strong>El acceso y los límites dependen del plan.</strong> Google dice que todos los usuarios de Gemini mayores de 18 años pueden usarlo, con límites según la suscripción. El acceso por API exige el nivel de pago.</li>
<li><strong>Precio.</strong> El anuncio de Google no publica precios de la API. Un medio reporta que cuesta lo mismo que el modelo anterior, así que revisa la página de precios de Google antes de armar un presupuesto.</li>
<li><strong>Procedencia.</strong> Cada imagen generada o editada lleva una marca de agua invisible SynthID y credenciales de contenido C2PA.</li>
<li><strong>Revisión humana.</strong> Los precios, las líneas legales y los nombres dentro de una imagen todavía necesitan que una persona los lea antes de publicar.</li>
</ul>
<h2 id="nuestra-opinion">Nuestra opinión</h2>
<p>Todavía no hemos usado Nano Banana 3 en trabajos de clientes, así que no vamos a prometer resultados. Lo que haremos es probarlo con briefs creativos reales, medir cuántas rondas de ajustes ahorra y dejar siempre a una persona a cargo de cada archivo final. Si quieres saber dónde una herramienta así podría ahorrarte tiempo en tu propio marketing, eso es justo lo que revisa una auditoría gratis.</p>
""",
        },
        "src": ["g", "ga", "9", "aa", "sa"],
    },
    {
        "slug": "nano-banana-3-layers-workflow-for-ad-creative", "slug_es": "nano-banana-3-flujo-por-capas-para-anuncios",
        "cat": ("AI &amp; creative", "IA y creatividad"),
        "date": "2026-12-09",
        "cover": IMG.format("1558655146-d09347e92766"),
        "tags": (["Nano Banana 3", "Ad creative", "Workflow", "Design"], ["Nano Banana 3", "Piezas publicitarias", "Flujo de trabajo", "Diseño"]),
        "en": {
            "title": "From one image to twenty ads: a layers-first workflow with Nano Banana 3",
            "desc": "How to use object selection, layers, exact colors and transparent backgrounds to turn one approved image into many ad variations.",
            "body": """
<p>A single approved image is rarely enough. A campaign needs it in several sizes, in two languages, with a different offer for each audience. Nano Banana 3 is built around exactly that kind of change, so here is a workflow we plan to test, step by step.</p>
<p class="bl-note">A note on honesty: this is a method based on what Google says the model can do. We are still running our own tests, so treat the time savings as something to measure, not a promise.</p>
<h2 id="step-1-lock-the-hero">1. Lock one hero image</h2>
<p>Start with a single image the client has already approved. Everything else is a variation of it, which keeps the campaign recognizable and keeps the approval process short.</p>
<h2 id="step-2-save-the-style">2. Save the style</h2>
<p>In the Gemini app you can save a custom style and call it later with an @mention, and you can build a consistent look from several reference images. Save the brand's look once, so every variation starts from the same place.</p>
<h2 id="step-3-split-into-layers">3. Split it into layers</h2>
<p>Ask the model to separate the image into background, objects and text. Because the hidden areas behind each piece are filled in, you can move or replace a layer without leaving holes.</p>
<h2 id="step-4-change-one-thing">4. Change one thing at a time</h2>
<p>Select a single object and edit only that: swap the product color with an exact hex code, change the headline, restyle the text by naming a font. When the rest of the image does not move, comparing versions is easy, and so is explaining a change to a client.</p>
<h2 id="step-5-localize">5. Localize the text</h2>
<p>Google shows the model translating the copy inside an existing visual. For a bilingual audience, this turns an English ad into a Spanish one without rebuilding the layout. Have a native speaker read it before it goes live: AI-translated copy still needs a human eye.</p>
<h2 id="step-6-export">6. Export for the placement</h2>
<p>Use transparent backgrounds when the cut-out will sit over a brand color or photo. Resize for 16:9, 4:3, 1:1, 3:4 and 9:16 in the Gemini app editor. If you need an editable vector, layered SVG is available through the Gemini API and Flow.</p>
<h2 id="checklist">Before you publish</h2>
<ul>
<li>Read every word, price and date inside the image.</li>
<li>Check that logos and product details match the real thing.</li>
<li>Keep the original files and a note of what was changed.</li>
<li>Remember that generated and edited images carry a SynthID watermark and C2PA Content Credentials.</li>
</ul>
<p>If your team produces more variations than it can review, the bottleneck is usually the process, not the tool. That is something we look at in an audit.</p>
""",
        },
        "es": {
            "title": "De una imagen a veinte anuncios: flujo de trabajo por capas con Nano Banana 3",
            "desc": "Cómo usar la selección de objetos, las capas, los colores exactos y los fondos transparentes para convertir una imagen aprobada en muchas variaciones.",
            "body": """
<p>Una sola imagen aprobada casi nunca alcanza. Una campaña la necesita en varios tamaños, en dos idiomas y con una oferta distinta para cada público. Nano Banana 3 está pensado justo para ese tipo de cambios, así que este es el flujo de trabajo que planeamos probar, paso a paso.</p>
<p class="bl-note">Una nota de honestidad: este es un método basado en lo que Google dice que el modelo puede hacer. Todavía estamos haciendo nuestras propias pruebas, así que el ahorro de tiempo es algo por medir, no una promesa.</p>
<h2 id="paso-1-imagen-base">1. Fija una imagen base</h2>
<p>Parte de una sola imagen que el cliente ya aprobó. Todo lo demás es una variación de ella, lo que mantiene la campaña reconocible y acorta la aprobación.</p>
<h2 id="paso-2-guardar-estilo">2. Guarda el estilo</h2>
<p>En la app de Gemini puedes guardar un estilo propio y llamarlo después con una @mención, y puedes construir un look coherente a partir de varias imágenes de referencia. Guarda el estilo de la marca una vez para que cada variación parta del mismo punto.</p>
<h2 id="paso-3-separar-capas">3. Sepárala en capas</h2>
<p>Pide al modelo que separe la imagen en fondo, objetos y texto. Como rellena las zonas ocultas detrás de cada pieza, puedes mover o reemplazar una capa sin dejar huecos.</p>
<h2 id="paso-4-cambiar-una-cosa">4. Cambia una cosa a la vez</h2>
<p>Selecciona un solo objeto y edita solo eso: cambia el color del producto con un código hexadecimal exacto, cambia el titular o restiliza el texto nombrando una fuente. Cuando el resto de la imagen no se mueve, comparar versiones es fácil, y explicarle un cambio al cliente también.</p>
<h2 id="paso-5-localizar">5. Localiza el texto</h2>
<p>Google muestra al modelo traduciendo el texto dentro de una imagen ya hecha. Para una audiencia bilingüe, así un anuncio en inglés pasa a español sin rehacer el diseño. Pide a un hablante nativo que lo lea antes de publicar: el texto traducido con IA todavía necesita ojos humanos.</p>
<h2 id="paso-6-exportar">6. Exporta para cada ubicación</h2>
<p>Usa fondos transparentes cuando el recorte vaya sobre un color de marca o una foto. Cambia a 16:9, 4:3, 1:1, 3:4 y 9:16 en el editor de la app de Gemini. Si necesitas un vector editable, el SVG por capas está disponible con la API de Gemini y en Flow.</p>
<h2 id="lista-final">Antes de publicar</h2>
<ul>
<li>Lee cada palabra, precio y fecha dentro de la imagen.</li>
<li>Comprueba que los logos y los detalles del producto coincidan con lo real.</li>
<li>Guarda los archivos originales y una nota de lo que se cambió.</li>
<li>Recuerda que las imágenes generadas y editadas llevan marca de agua SynthID y credenciales de contenido C2PA.</li>
</ul>
<p>Si tu equipo produce más variaciones de las que puede revisar, el cuello de botella suele ser el proceso y no la herramienta. Es algo que miramos en una auditoría.</p>
""",
        },
        "src": ["g", "ga", "9", "aa"],
    },
    {
        "slug": "nano-banana-3-for-service-businesses", "slug_es": "nano-banana-3-para-negocios-de-servicios",
        "cat": ("AI &amp; creative", "IA y creatividad"),
        "date": "2026-12-09",
        "cover": IMG.format("1626785774573-4b799315345d"),
        "tags": (["Nano Banana 3", "Service businesses", "AI images", "Responsible AI"], ["Nano Banana 3", "Negocios de servicios", "Imágenes con IA", "IA responsable"]),
        "en": {
            "title": "Nano Banana 3 for service businesses: five uses to test, three things to avoid",
            "desc": "Practical ideas for a service business to try with Nano Banana 3, and the mistakes that can cost you trust.",
            "body": """
<p>Service businesses sell trust: a dentist, a law firm, a design studio, a hotel. Their images are not decoration, they are evidence. That is why a model that edits images precisely is interesting for them, and also why it needs rules.</p>
<h2 id="five-uses">Five uses worth testing</h2>
<h3 id="use-1">1. Offer graphics in two languages</h3>
<p>Take the graphic you already use for a promotion and ask for the text to be translated, keeping the layout. A bilingual audience gets a message in the language they read best.</p>
<h3 id="use-2">2. Seasonal versions of one photo</h3>
<p>Select one element, such as the decoration or the color of a flower arrangement, and change only that, instead of commissioning a new shoot for every season.</p>
<h3 id="use-3">3. Cut-outs for flyers and websites</h3>
<p>Transparent backgrounds let you place a product, a logo mark or an object over any color without redrawing it.</p>
<h3 id="use-4">4. The same visual in every format</h3>
<p>One idea, five shapes: 16:9 for a banner, 1:1 for a feed post, 9:16 for stories. The Gemini app editor includes these resize options.</p>
<h3 id="use-5">5. A consistent look across the year</h3>
<p>Save the brand's style and call it with an @mention, so the newsletter, the social posts and the flyer feel like they come from the same place.</p>
<h2 id="three-avoid">Three things to avoid</h2>
<h3 id="avoid-1">Do not invent results</h3>
<p>An AI image can show a "before and after" or a happy client that never existed. For a clinic, a law firm or an accountant, that is a fast way to lose trust, and in some professions it can break advertising rules. Use real results and real people, with their permission.</p>
<h3 id="avoid-2">Do not publish without reading</h3>
<p>Text inside images is better than it was, but prices, phone numbers, addresses and legal lines still need a human to check them.</p>
<h3 id="avoid-3">Do not hide that you use AI</h3>
<p>Every image generated or edited with the model carries an invisible SynthID watermark and C2PA Content Credentials, so the origin can be checked. Being open about it is the better policy.</p>
<h2 id="where-to-start">Where to start</h2>
<p>Pick one repetitive task, for example resizing and translating the same promotion, and time it for two weeks with and without the tool. If it saves hours, expand. If it does not, you have lost nothing.</p>
<p>And if you are not sure which of your marketing tasks are worth automating, our free audit looks at the whole customer journey and shows where the time and the clients are going.</p>
""",
        },
        "es": {
            "title": "Nano Banana 3 para negocios de servicios: cinco usos para probar y tres cosas que evitar",
            "desc": "Ideas prácticas para que un negocio de servicios pruebe Nano Banana 3, y los errores que pueden costarte la confianza.",
            "body": """
<p>Los negocios de servicios venden confianza: un odontólogo, una firma de abogados, un estudio de diseño, un hotel. Sus imágenes no son decoración, son evidencia. Por eso un modelo que edita imágenes con precisión les interesa, y por eso también necesita reglas.</p>
<h2 id="cinco-usos">Cinco usos que vale la pena probar</h2>
<h3 id="uso-1">1. Piezas de oferta en dos idiomas</h3>
<p>Toma la pieza que ya usas para una promoción y pide que se traduzca el texto manteniendo el diseño. Una audiencia bilingüe recibe el mensaje en el idioma que lee mejor.</p>
<h3 id="uso-2">2. Versiones de temporada de una misma foto</h3>
<p>Selecciona un elemento, como la decoración o el color de un arreglo de flores, y cambia solo eso, en lugar de encargar una sesión nueva para cada temporada.</p>
<h3 id="uso-3">3. Recortes para volantes y sitio web</h3>
<p>Los fondos transparentes permiten poner un producto, un logo u otro objeto sobre cualquier color sin volver a dibujarlo.</p>
<h3 id="uso-4">4. El mismo visual en todos los formatos</h3>
<p>Una idea, cinco formas: 16:9 para un banner, 1:1 para una publicación, 9:16 para historias. El editor de la app de Gemini incluye estas opciones de tamaño.</p>
<h3 id="uso-5">5. Un look coherente durante todo el año</h3>
<p>Guarda el estilo de la marca y llámalo con una @mención, para que el boletín, las publicaciones y el volante se sientan del mismo lugar.</p>
<h2 id="tres-evitar">Tres cosas que evitar</h2>
<h3 id="evitar-1">No inventes resultados</h3>
<p>Una imagen hecha con IA puede mostrar un "antes y después" o a un cliente feliz que nunca existió. Para una clínica, una firma de abogados o un contador, esa es una manera rápida de perder la confianza y, en algunas profesiones, de infringir las reglas de publicidad. Usa resultados y personas reales, con su permiso.</p>
<h3 id="evitar-2">No publiques sin leer</h3>
<p>El texto dentro de las imágenes es mejor que antes, pero los precios, teléfonos, direcciones y líneas legales todavía necesitan que una persona los revise.</p>
<h3 id="evitar-3">No ocultes que usas IA</h3>
<p>Cada imagen generada o editada con el modelo lleva una marca de agua invisible SynthID y credenciales de contenido C2PA, así que su origen se puede comprobar. Ser transparente es la mejor política.</p>
<h2 id="por-donde-empezar">Por dónde empezar</h2>
<p>Elige una tarea repetitiva, por ejemplo cambiar el tamaño y traducir la misma promoción, y mide el tiempo durante dos semanas con y sin la herramienta. Si ahorra horas, amplía. Si no, no has perdido nada.</p>
<p>Y si no estás seguro de cuáles tareas de tu marketing vale la pena automatizar, nuestra auditoría gratis mira todo el recorrido de tu cliente y muestra a dónde se van el tiempo y los clientes.</p>
""",
        },
        "src": ["g", "ga", "aa"],
    },
]
