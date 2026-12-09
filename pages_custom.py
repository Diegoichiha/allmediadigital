"""Páginas diseñadas a mano como infografías (AI Solutions EN/ES). Las usa build.py."""
import fx

ICONS = {
    "pin": '<path d="M12 21s-7-6.200-7-11a7 7 0 0 1 14 0c0 4.800-7 11-7 11Z"/><circle cx="12" cy="10" r="2.500"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "down": '<path d="M7 11V4h9l3 7v3a2 2 0 0 1-2 2h-5l1 4-3-2-3-4"/><path d="M3 11h4v6H3z"/>',
    "wrench": '<path d="M14.700 6.300a4 4 0 0 0-5.400 5.200L3 17.800 6.200 21l6.300-6.300a4 4 0 0 0 5.200-5.400l-2.700 2.700-2.800-.7-.7-2.800Z"/>',
    "phone": '<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "trend": '<path d="M3 17l6-6 4 4 8-9M15 6h6v6"/>',
    "loop": '<path d="M20 11a8 8 0 0 0-14-4M4 4v4h4M4 13a8 8 0 0 0 14 4M20 20v-4h-4"/>',
    "form": '<rect x="4" y="3" width="16" height="18" rx="2.500"/><path d="M8 8h8M8 12h8M8 16h5"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4Z"/>',
    "page": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>',
    "filter": '<path d="M3 5h18l-7 8v6l-4-2v-4Z"/>',
    "send": '<path d="M21 3 3 10.500l7 2.500 2.500 7Z"/><path d="m10 13 4-4"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12.500 3 3 5-6"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4M9 15l2 2 4-4"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "spark": '<path d="M12 3l1.800 5.200L19 10l-5.200 1.800L12 17l-1.800-5.200L5 10l5.200-1.800Z"/>',
    "tooth": '<path d="M7 4c-2.500 0-4 2-4 4.500 0 2 1 3 1.500 5S5 20 7 20c1.500 0 1.500-3 3-3h4c1.500 0 1.500 3 3 3 2 0 1.500-3.500 2.500-5.500S21 10.500 21 8.500C21 6 19.500 4 17 4c-2 0-3 1-5 1S9 4 7 4Z"/>',
    "scale": '<path d="M12 4v16M7 20h10M5 7h14M5 7l-2.500 6a2.600 2.600 0 0 0 5 0L5 7ZM19 7l-2.500 6a2.600 2.600 0 0 0 5 0L19 7Z"/>',
    "fork": '<path d="M7 3v8a2 2 0 0 0 2 2v8M11 3v8M5 3v5M16 3c-2 2-2.500 5-2 8h2v10"/>',
    "inbox": '<path d="M3 13l3-8h12l3 8v6H3Z"/><path d="M3 13h5l1 3h6l1-3h5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}


def ic(name, cls="inf-svg"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def hero(path, h1):
    return fx.hero_section(path, h1)


def intro(eyebrow, lead, actions, chips):
    return (f'<section class="inner dark intro-x inf-intro"><div class="wrap"><div class="inf-intro-top"><div><div class="eyebrow">{eyebrow}</div><p>{lead}</p></div>'
            f'<div class="g-actions">{actions}</div></div><div class="inf-chips">{chips}</div></div></section>')


def head(eyebrow, title, sub=""):
    s = f"<p>{sub}</p>" if sub else ""
    return f'<div class="inf-head"><div class="eyebrow">{eyebrow}</div><h2>{title}</h2>{s}</div>'


def sec(tone, body, cls=""):
    return f'<section class="inner {tone} inf {cls}"><div class="wrap">{body}</div></section>'


def en(audit):
    btn = f'<a class="btn btn-a" href="{audit}">Get your free audit <i>→</i></a>'
    cases = [("clock", "After-hours lead response"), ("filter", "Qualification and intake workflows"), ("send", "Follow-up by SMS and email"),
             ("cal", "Booking reminders and reactivation"), ("loop", "Internal automations that reduce manual work")]
    chips = "".join(f'<div class="inf-chip"><i>{ic(i)}</i><span>{t}</span></div>' for i, t in cases)
    h = hero("ai-solutions", "AI is part of the system, not the headline.") + intro("Managed AI solutions",
             "We use AI where it improves speed-to-lead, qualification, follow-up and consistency. You do not buy another tool to manage. You get a business system that works faster and cleaner.", btn, chips)
    flow = sec("light", head("Where AI helps most", "When a lead comes in, minutes matter.",
                              "Especially for legal, dental / med spa and high-ticket home services. AI closes the gap between inquiry and human follow-up without forcing your team to be online 24/7.") + f'''
<div class="inf-flow">
  <div class="inf-in"><small>Leads arrive from</small><span>{ic("form")}Forms</span><span>{ic("phone")}Calls</span><span>{ic("chat")}Chat</span><span>{ic("page")}Landing pages</span></div>
  <div class="inf-steps">
    <div class="inf-node"><i>{ic("inbox")}</i><em>01</em><h3>Capture</h3><p>Collect the right information on forms, calls, chat and landing pages so the lead enters the system correctly.</p></div>
    <div class="inf-node"><i>{ic("filter")}</i><em>02</em><h3>Qualify</h3><p>Filter urgency, service fit, geography and next-best action so your team spends time on the right opportunities.</p></div>
    <div class="inf-node"><i>{ic("send")}</i><em>03</em><h3>Follow up</h3><p>Keep leads warm with immediate replies, reminders and sequences that move them toward a booked appointment.</p></div>
    <div class="inf-node inf-goal"><i>{ic("cal")}</i><em>✓</em><h3>Booked</h3><p>A qualified client on your calendar, handed to your team with the full context.</p></div>
  </div>
</div>''')
    nots = sec("dark", f'''<div class="inf-split">
  <div>{head("What we do not do", "No AI theater.", "We do not lead with flashy demos that do not connect to your actual workflow. If the automation does not improve booked clients, team speed or reporting clarity, it is noise.").replace('class="inf-head"', 'class="inf-head left"')}</div>
  <ul class="inf-nots">
    <li>{ic("x")}<span>Not an AI-first rebrand</span></li>
    <li>{ic("x")}<span>Not generic bots with generic answers</span></li>
    <li>{ic("x")}<span>Not a dashboard we expect you to run alone</span></li>
    <li>{ic("x")}<span>Not disconnected from the rest of your marketing system</span></li>
  </ul></div>''')
    venn = sec("light", head("How it fits", "Expert-led, AI-amplified.", "Humans still own strategy, judgment, messaging and priorities. AI handles the repetitive speed layer that most service businesses struggle to maintain consistently.") + f'''
<div class="inf-venn">
  <div class="inf-circle a"><i>{ic("person")}</i><b>Humans own</b><span>Strategy · Judgment · Messaging · Priorities</span></div>
  <div class="inf-circle b"><i>{ic("spark")}</i><b>AI handles</b><span>Instant replies · Reminders · Follow-up · Consistency</span></div>
  <div class="inf-core"><b>One accountable system</b></div>
</div>
<div class="g-actions inf-cta-row"><a class="btn btn-a" href="/experience-marketing/">See the full system <i>→</i></a><a class="btn btn-o dark" href="{audit}">Talk through your workflow</a></div>''')
    return h + flow + nots + venn


def es(audit):
    btn = f'<a class="btn btn-a" href="{audit}">Descubre cómo la IA puede ayudar a tu negocio <i>→</i></a>'
    live = [("phone", "Agente de voz IA", "Atiende llamadas y agenda citas", "Activo 24/7"), ("target", "Generación de leads", "Califica y convierte visitantes", "8 leads hoy"),
            ("trend", "SEO programático", "Cientos de páginas posicionándose", "312 páginas"), ("loop", "Automatizaciones", "Seguimiento, reseñas y re-engagement", "47 enviados hoy")]
    chips = "".join(f'<div class="inf-chip"><i>{ic(i)}</i><span>{t}<small>{d}</small></span><u>{st}</u></div>' for i, t, d, st in live)
    h = hero("es/soluciones-ia", "IA que realmente conoce tu negocio.") + intro("Soluciones de IA",
             "No es un chatbot que configuras tú mismo. Soluciones de IA personalizadas — agentes de voz, automatizaciones, seguimiento — diseñadas según cómo opera tu negocio y gestionadas por nuestro equipo.", btn, chips)
    pain = sec("light", head("El punto de partida", "Sabes que la IA puede ayudar. Pero ¿por dónde empezar?") + f'''
<div class="inf-pain">
  <div class="inf-node"><i>{ic("clock")}</i><h3>No tienes tiempo para investigar</h3><p>Hay miles de herramientas de IA y tú diriges un negocio. No deberías convertirte en experto en tecnología para aprovecharla.</p></div>
  <div class="inf-node"><i>{ic("down")}</i><h3>Probaste un chatbot y a tus clientes no les gustó</h3><p>Los bots genéricos dan respuestas genéricas: no conocen tus servicios, horarios, precios ni cómo funciona tu negocio.</p></div>
  <div class="inf-node"><i>{ic("wrench")}</i><h3>Nadie en tu equipo puede configurarlo ni mantenerlo</h3><p>La mejor IA necesita a alguien que la construya, la conecte a tus sistemas y la gestione. Es un trabajo de tiempo completo.</p></div>
  <div class="inf-node inf-goal"><i>{ic("spark")}</i><h3>Aquí entramos nosotros</h3><p>Construimos, conectamos y gestionamos tu IA para que tú te enfoques en el negocio.</p></div>
</div>''')
    proc = sec("dark", head("Cómo trabajamos", "Conocemos tu negocio. Luego construimos la IA a su medida.") + f'''
<div class="inf-steps three">
  <div class="inf-node"><i>{ic("chat")}</i><em>01</em><h3>Aprender</h3><p>Dedicamos más tiempo a hacer preguntas que a vender soluciones. Cuando construimos algo, conocemos tus clientes, tu flujo de trabajo y tus desafíos.</p></div>
  <div class="inf-node"><i>{ic("wrench")}</i><em>02</em><h3>Construir</h3><p>Sin plantillas ni bots prefabricados. Tu IA se entrena con tus servicios, precios y tono de voz para que nadie note la diferencia con tu mejor empleado.</p></div>
  <div class="inf-node"><i>{ic("trend")}</i><em>03</em><h3>Gestionar</h3><p>Monitoreamos cada conversación, mejoramos las respuestas cada semana y nos encargamos de toda la tecnología. Solo entras a un panel si quieres.</p></div>
</div>''')
    stories = [
        ("tooth", "Consultorio dental", "+40%", "citas en el primer mes", "Los pacientes fuera de horario se iban con la competencia.",
         "Nadie contestaba el teléfono fuera de horario. Construimos un agente de voz que agenda citas 24/7, confirma detalles de seguro y envía recordatorios, sin involucrar a un solo empleado."),
        ("scale", "Firma de abogados", "14 h → 30 s", "tiempo de respuesta", "Después de las 5 pm todas las llamadas iban a buzón de voz.",
         "Para la mañana, la mitad de esos leads ya había llamado a otro abogado. Construimos un sistema de IA que califica leads, captura los detalles del caso y agenda consultas, incluso a medianoche."),
        ("fork", "Cadena de restaurantes", "6 × 2", "ubicaciones e idiomas, un solo sistema", "Seis ubicaciones, dos idiomas y una recepción sobrepasada.",
         "Necesitaban manejar reservaciones, consultas de catering y preguntas en inglés y español. Construimos un asistente multilingüe que funciona en su sitio web, en Instagram y en WhatsApp, conectado a un solo sistema."),
    ]
    tabs = "".join(f'<button type="button" role="tab" class="{"on" if i == 0 else ""}" data-tab="{i}">{ic(ico)}<span>{name}</span></button>' for i, (ico, name, *_) in enumerate(stories))
    panels = "".join(
        f'<div class="inf-panelcase{" on" if i == 0 else ""}" data-panel="{i}"><div class="inf-metric"><b>{m}</b><span>{ml}</span></div><div class="inf-case"><h3>{ti}</h3><p>{tx}</p></div></div>'
        for i, (_, _, m, ml, ti, tx) in enumerate(stories))
    cases = sec("light", head("Casos", "Cada negocio es diferente. Y cada solución también.") + f'<div class="inf-tabs"><div class="inf-tablist" role="tablist">{tabs}</div><div class="inf-tabbody">{panels}</div></div>')
    addon = sec("dark", f'''<div class="inf-split">
  <div>{head("Nuestro enfoque", "Esto no es un complemento. Así es como trabajamos.", "Cada proyecto de marketing experiencial incluye IA personalizada donde tiene sentido: agentes de voz, chatbots, automatizaciones, seguimiento. No vendemos IA como producto; la integramos en tu sistema porque hace que todo funcione mejor.").replace('class="inf-head"', 'class="inf-head left"')}</div>
  <ul class="inf-nots yes"><li>{ic("check")}<span>Construida por nosotros</span></li><li>{ic("check")}<span>Gestionada por nosotros</span></li><li>{ic("check")}<span>Sin herramientas extra que aprender</span></li></ul></div>''')
    cta = sec("dark", f'''<div class="center">{head("Siguiente paso", "La IA es poderosa cuando alguien la construye bien y la gestiona por ti.", "Analizaremos todo el recorrido de tu cliente y te mostraremos dónde la IA personalizada puede ahorrarte tiempo, reducir costos y hacer que tus clientes regresen. Gratis y sin llamada.")}<a class="btn btn-a" href="{audit}">Obtén tu auditoría gratis <i>→</i></a><p class="inf-fine">Toma 60 segundos · Entregada en 48 horas · Te quedas con todo</p></div>''', "inf-cta")
    return h + pain + proc + cases + addon + cta


def contact(es):
    T = (lambda en, sp: sp if es else en)
    audit = T("/free-audit/", "/es/auditoria-gratis/")
    if es:
        rows = [("mail", "Correo", '<a href="mailto:contact@alldigitalmedia.com">contact@alldigitalmedia.com</a>'),
                ("pin", "Ubicación", "Miami, FL"), ("clock", "Tiempo de respuesta", "Menos de 2 horas")]
    else:
        rows = [("target", "Best fit", "Appointment-driven, high-LTV service businesses"),
                ("scale", "Priority verticals", "Legal, dental / med spa, high-ticket home services"),
                ("spark", "Best next step", f'<a href="{audit}">Request a free audit</a> if you want a diagnosis before a conversation')]
    info = "".join(f'<li><i>{ic(i)}</i><div><small>{k}</small><span>{v}</span></div></li>' for i, k, v in rows)

    def field(name, label, ph, kind="text", req=True, wide=False):
        r = " required" if req else ""
        ctl = (f'<textarea id="f-{name}" name="{name}" placeholder="{ph}" rows="4"{r}></textarea>' if kind == "area"
               else f'<input id="f-{name}" type="{kind}" name="{name}" placeholder="{ph}"{r}>')
        return f'<div class="ct-field{" wide" if wide else ""}"><label for="f-{name}">{label}</label>{ctl}</div>'

    fields = (field("name", T("Your name", "Nombre"), T("Jane Smith", "Tu nombre"))
              + field("business", T("Business name", "Negocio"), T("Your business", "Nombre del negocio"), req=not es)
              + field("email", T("Email", "Correo"), T("you@business.com", "tu@negocio.com"), "email")
              + field("phone", T("Phone number", "Teléfono"), "(555) 000-0000", "tel", req=not es)
              + field("message", T("Where are leads or revenue leaking?", "¿Cómo podemos ayudarte?"),
                      T("What kind of business do you run, and where do you think leads or revenue are leaking?", "Cuéntanos sobre tu negocio y lo que estás buscando..."),
                      "area", req=not es, wide=True))
    name = T("contact", "contact-es")
    lang = '<input type="hidden" name="lang" value="es">' if es else ""
    form = f'''<div class="ct-panel"><h3>{T("Contact ADM", "Envíanos un mensaje")}</h3>
<p>{T("Share the business, the bottleneck, and what you need help fixing.", f'O salta el formulario y <a href="{audit}">obtén tu auditoría gratis</a>.')}</p>
<form action="/thank-you/" id="contact-form" method="POST" name="{name}" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="{name}">{lang}<p class="hp-wrap"><label>{T("Don't fill this out:", "No llenes esto:")} <input name="bot-field" class="hp" tabindex="-1" autocomplete="off"></label></p>
<div class="ct-fields">{fields}</div>
<button type="submit" class="btn btn-a">{T("Send message", "Enviar mensaje")} <i>→</i></button>
<small>{T("We will reply like operators, not sales robots.", "Sin spam. Sin llamadas automáticas. Respondemos personalmente.")}</small></form></div>'''
    title = T("Start with context.", "Solo una conversación real.")
    lead = T("The fastest way to see if we are a fit is to show us where leads are leaking, where follow-up breaks, or what is making growth feel heavier than it should.",
             "Ya sea que estés listo para empezar o solo tengas curiosidad, nos encantaría escucharte. Sin presión y sin presentaciones corporativas.")
    h = hero(T("contact", "es/contacto"), T("Tell us about your business.", "Hablemos de tu negocio."))
    main = sec("light", f'<div class="ct-grid"><div class="ct-copy"><div class="eyebrow">{T("Contact", "Contacto")}</div><h2>{title}</h2><p>{lead}</p><ul class="ct-info">{info}</ul></div>{form}</div>', "ct")
    if es:
        paths = [("form", "Auditoría de experiencia gratis", "Descubre lo que tus clientes realmente experimentan, desde la primera búsqueda hasta el seguimiento. Entregada en 48 horas.", audit, "Pedir auditoría"),
                 ("chat", "¿Tienes una pregunta rápida?", "¿No estás seguro de si somos los indicados? Envía un mensaje y te daremos una respuesta honesta, sin pitch de ventas.", "#contact-form", "Escribir mensaje"),
                 ("loop", "Consulta de alianzas", "¿Agencia, referido o socio de integración? Nos encantaría explorar cómo trabajar juntos.", "mailto:contact@alldigitalmedia.com", "Enviar correo")]
        links = "".join(f'<a class="ct-path" href="{u}"><i>{ic(i)}</i><h3>{t}</h3><span>{d}</span><b>{c} <em>→</em></b></a>' for i, t, d, u, c in paths)
        tail = sec("dark", head("Otras formas de empezar", "Elige el camino que te sirva.") + f'<div class="ct-paths">{links}</div>', "ct")
    else:
        tail = sec("dark", f'''<div class="ct-band"><div>{head("Not ready to talk yet?", "Get the diagnosis first.", "Request a free audit if you want a diagnosis before a conversation.").replace('class="inf-head"', 'class="inf-head left"')}</div><a class="btn btn-a" href="{audit}">Request a free audit <i>→</i></a></div>''', "ct")
    return h + main + tail


def pages():
    return [
        {"path": "contact", "raw": contact(False), "ld": [], "title": "Contact | All Digital Media",
         "desc": "Tell ADM about your business. We help appointment-driven, high-LTV service businesses diagnose leaks and build one connected growth system."},
        {"path": "es/contacto", "raw": contact(True), "ld": [], "title": "Contacto — All Digital Media",
         "desc": "Ponte en contacto con All Digital Media. Comienza con una auditoría de experiencia gratis o escríbenos directamente."},
        {"path": "ai-solutions", "raw": en("/free-audit/"), "ld": [], "title": "AI Solutions | All Digital Media",
         "desc": "Managed AI solutions for service businesses: lead capture, qualification, follow-up and booking support built into one accountable growth system."},
        {"path": "es/soluciones-ia", "raw": es("/es/auditoria-gratis/"), "ld": [], "title": "Soluciones de IA | All Digital Media",
         "desc": "Soluciones de IA personalizadas para tu negocio: agentes de voz, automatizaciones y seguimiento, diseñadas y gestionadas por nuestro equipo."},
    ]
