# -*- coding: utf-8 -*-
"""Genera el sitio: portadas (EN/ES) y páginas internas desde content/*.json.  Uso: python build.py"""
import hashlib
import blog
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://alldigitalmedia.com"

ICONS = {
    "ai": '<rect x="6" y="6" width="12" height="12" rx="3"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4M10 12h4"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 6 6M7.5 12l2-2.5 2 1.5 2.5-3"/>',
    "ads": '<path d="M3 10v4l13 5V5L3 10ZM6 15v5h3v-4M19 9a4 4 0 0 1 0 6"/>',
    "content": '<path d="M4 20l4-1L20 7l-3-3L5 16l-1 4ZM14 7l3 3M12 20h9"/>',
    "star": '<path d="m12 3 2.7 5.8 6.3.8-4.6 4.3 1.2 6.2L12 17l-5.6 3.100 1.2-6.2L3 9.600l6.3-.8L12 3Z"/>',
    "phone": '<path d="M5 3h4l2 5-3 2a13 13 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
    "flow": '<rect x="3" y="3" width="7" height="6" rx="1.5"/><rect x="14" y="15" width="7" height="6" rx="1.5"/><path d="M10 6h5a2.500 2.500 0 0 1 2.5 2.5V15"/>',
    "web": '<rect x="2" y="4" width="20" height="16" rx="2.5"/><path d="M2 9h20M6 13h7M6 16h4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.500"/><path d="m4 7 8 6 8-6"/>',
    "chart": '<path d="M4 20V4M4 20h17M8 16v-4M12 16V8M16 16v-6M20 16V6"/>',
}


def ver(name):
    return hashlib.md5((ROOT / "assets" / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:8]


def svg(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


def page(lang):
    es = lang == "es"
    t = lambda en, sp: sp if es else en
    base = "/es/" if es else "/"
    a = "/assets/"
    other_en, other_es = "/", "/es/"
    audit = "#audit"

    # ---------- hero ----------
    words = t("Learn how to grow your *business*", "Aprende cómo hacer crecer tu *negocio*").split()
    h1 = " ".join(
        f'<span class="w"><span style="--i:{i}">' + (f"<em>{w.strip('*')}</em>" if w.startswith("*") else w) + "</span></span>"
        for i, w in enumerate(words))

    slides = [
        ("slides/santi.webp", t("Founder-led", "Liderado por su fundador"), "Santi Sosa", t("Founder of All Digital Media", "Fundador de All Digital Media")),
        ("https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=800&h=1200&fit=crop&q=75&auto=format", t("Applied AI", "IA aplicada"), t("AI that answers, qualifies and follows up", "IA que responde, califica y da seguimiento"), ""),
        ("slides/villazzo.webp", t("Our work", "Nuestro trabajo"), "Villazzo", t("Luxury villa rentals in Miami", "Alquiler de villas de lujo en Miami")),
        ("https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=800&h=1200&fit=crop&q=75&auto=format", t("Get found", "Que te encuentren"), t("Search and local SEO that brings demand", "Búsqueda y SEO local que traen demanda"), ""),
        ("slides/living.webp", t("Our work", "Nuestro trabajo"), "Living &amp; Inspire", t("Content and visual identity", "Contenido e identidad visual")),
        ("https://images.unsplash.com/photo-1552664730-d307ca884978?w=800&h=1200&fit=crop&q=75&auto=format", t("Paid media", "Pauta digital"), t("Campaigns built on buying intent", "Campañas basadas en intención de compra"), ""),
        ("slides/margarita.webp", t("Our work", "Nuestro trabajo"), "Margarita Bravo", t("Luxury interior design studio", "Estudio de diseño de interiores de lujo")),
    ]
    slide_html = ""
    for src, tag, title, sub in slides:
        url = src if src.startswith("http") else a + src
        media = f'<img src="{url}" alt="" draggable="false" decoding="async">'
        extra = f"<span>{sub}</span>" if sub else ""
        slide_html += f'<figure class="slide">{media}<figcaption><small>{tag}</small><b>{title}</b>{extra}</figcaption></figure>'

    # ---------- secciones del referente (las marcadas como ejemplo se ajustan con contenido real) ----------
    # secciones del referente
    sectors = [t("Luxury hospitality", "Hotelería de lujo"), t("Interior design", "Diseño de interiores"), t("Accounting firms", "Firmas contables"),
               t("Lifestyle media", "Medios de estilo de vida"), t("Legal", "Abogados"), t("Health &amp; dental", "Salud y odontología")]
    sector_icons = [
        # hotel (campana de recepción)
        '<path d="M3 18h18M5 18a7 7 0 0 1 14 0M12 11V8M9.5 8h5M3 21h18"/>',
        # interiores (sillón)
        '<path d="M5 11V8a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v3M3 13a2 2 0 0 1 4 0v2h10v-2a2 2 0 0 1 4 0v5H3v-5ZM6 18v2M18 18v2"/>',
        # contabilidad (calculadora)
        '<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8 7h8M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/>',
        # medios (revista abierta)
        '<path d="M12 6c-2-1.600-5-2-9-1.500v14c4-.500 7-.100 9 1.500 2-1.600 5-2 9-1.500v-14c-4-.500-7-.100-9 1.500ZM12 6v14M6 9h3M6 12h3M15 9h3M15 12h3"/>',
        # abogados (balanza)
        '<path d="M12 4v16M7 20h10M5 7h14M5 7l-2.500 6a2.600 2.600 0 0 0 5 0L5 7ZM19 7l-2.500 6a2.600 2.600 0 0 0 5 0L19 7Z"/>',
        # salud (corazón con pulso)
        '<path d="M12 20s-8-4.600-8-10.500A4.500 4.500 0 0 1 12 7a4.500 4.500 0 0 1 8 2.500C20 15.400 12 20 12 20ZM6 12h3l1.500-2.500 3 5L15 12h3"/>',
    ]
    press = "".join(
        f'<li style="--i:{i}"><i aria-hidden="true"><svg viewBox="0 0 24 24">{icon.replace("/>", " pathLength=\'1\'/>")}</svg></i><span>{name}</span></li>'
        for i, (name, icon) in enumerate(zip(sectors, sector_icons)))

    U = "https://images.unsplash.com/photo-{}?w=600&h=750&fit=crop&q=75&auto=format"
    team = [
        (a + "slides/santi.webp", "Santi Sosa", t("Founder · Growth strategy", "Fundador · Estrategia de crecimiento")),
        (U.format("1460925895917-afdab827c52f"), t("SEO team", "Equipo de SEO"), t("Search and local SEO", "Búsqueda y SEO local")),
        (U.format("1552664730-d307ca884978"), t("Media team", "Equipo de pauta"), t("Paid media and content", "Pauta y contenido")),
        (U.format("1553877522-43269d4ea984"), t("AI team", "Equipo de IA"), t("AI and automation", "IA y automatización")),
    ]
    team_html = "".join(f'<figure class="rv"><img src="{src}" alt="" loading="lazy"><figcaption><b>{n}</b><span>{r}</span></figcaption></figure>' for src, n, r in team)

    quotes = [
        (t("They mapped our entire customer journey and found gaps we didn't even know existed. Three weeks later, we had a system running that we didn't have to think about.", "Mapearon todo el recorrido de nuestro cliente y encontraron brechas que ni sabíamos que existían. Tres semanas después, teníamos un sistema funcionando en el que no teníamos que pensar."), "Margarita Bravo", t("Founder & Principal Designer", "Fundadora y diseñadora principal")),
        (t("We were spending a fortune on ads with mediocre results. ADM rebuilt our entire funnel and the numbers speak for themselves: more bookings, lower cost, better clients.", "Gastábamos una fortuna en pauta con resultados mediocres. ADM reconstruyó todo nuestro embudo y las cifras hablan solas: más reservas, menor costo y mejores clientes."), "Ricardo Alvarez", t("Director of Marketing, Villazzo", "Director de marketing, Villazzo")),
        (t("They understood our voice immediately. The new brand identity and content system didn't just look better, it finally felt like us. And the numbers followed.", "Entendieron nuestra voz de inmediato. La nueva identidad y el sistema de contenido no solo se veían mejor: por fin se sentían nuestros. Y las cifras acompañaron."), "Elena Vasquez", t("Editor-in-Chief, Living & Inspire", "Editora en jefe, Living & Inspire")),
        (t("I was skeptical about AI handling our initial client communications. But it sounds exactly like us, answers tax questions accurately, and books consultations while I sleep.", "Dudaba de que la IA atendiera el primer contacto con clientes. Pero suena igual a nosotros, responde con precisión las preguntas de impuestos y agenda consultas mientras duermo."), "David Walker", t("CPA, Founder, Walker Accounting", "Contador, fundador de Walker Accounting")),
        (t("They understood my vision immediately. I needed a digital home that reflected my career and my teaching, as personal as my one-on-one sessions. They delivered exactly that.", "Entendieron mi visión de inmediato. Necesitaba una casa digital que reflejara mi carrera y mi enseñanza, tan personal como mis sesiones individuales. Eso me entregaron."), "Dimiter Marinov", t("Actor & Acting Coach", "Actor y coach de actuación")),
    ]
    quotes.append((t("They didn't just build a website, they captured the feeling of walking into one of my spaces. For the first time, my online presence matches what I actually do.", "No solo hicieron un sitio web: capturaron lo que se siente entrar a uno de mis espacios. Por primera vez mi presencia en línea está a la altura de lo que hago."), "Margarita Bravo", t("On her studio's new website", "Sobre el nuevo sitio de su estudio")))
    results = [
        ("Villazzo", "+165%", t("direct booking inquiries in the first 6 months, with return on ad spend going from 1.8x to 4.2x.", "en consultas de reserva directa en los primeros 6 meses, y el retorno de la pauta pasó de 1.8x a 4.2x.")),
        ("Walker Accounting", "12 → 38", t("new client inquiries per month within the first quarter, with first response under 2 minutes.", "consultas de clientes nuevos al mes en el primer trimestre, con primera respuesta en menos de 2 minutos.")),
        ("Margarita Bravo", "3x", t("qualified inquiries within 90 days of launch, from about 8 to 24 per month.", "más consultas calificadas a 90 días del lanzamiento: de unas 8 a 24 al mes.")),
        ("Living &amp; Inspire", "+180%", t("organic traffic within 6 months, with newsletter subscribers up 2.5x.", "de tráfico orgánico en 6 meses, y 2.5 veces más suscriptores al boletín.")),
        ("Dimiter Marinov", "+320%", t("online class enrollment within the first 3 months, with students from more than 12 countries.", "en inscripciones a clases en línea en los primeros 3 meses, con estudiantes de más de 12 países.")),
    ]
    role = t("Case result", "Resultado del caso")
    # resultados completos publicados en cada caso (tarjetas largas)
    stories = [
        ("Villazzo", t("Over the first 6 months:\nDirect booking inquiries increased 165%, thanks to better landing pages, simpler forms and stronger calls to action.\nReturn on ad spend hit 4.2x, from 1.8x before.\nCost per acquisition dropped 40%.\nAverage booking value increased 22%.\nGoogle reviews went from 3.8 to 4.7 stars.", "En los primeros 6 meses:\nLas consultas de reserva directa subieron 165%, con mejores páginas de aterrizaje, formularios simples y llamados a la acción claros.\nEl retorno de la pauta llegó a 4.2x, desde 1.8x.\nEl costo por adquisición bajó 40%.\nEl valor promedio de reserva subió 22%.\nLas reseñas en Google pasaron de 3.8 a 4.7 estrellas.")),
        ("Walker Accounting", t("Within the first quarter:\nNew client inquiries tripled, from about 12 to 38 per month.\nResponse time dropped from 24 hours to under 2 minutes.\nWebsite conversion rate increased 85%.\nGoogle reviews went from 12 to 47.\n40% of new clients now come from inquiries made outside business hours.", "En el primer trimestre:\nLas consultas de clientes nuevos se triplicaron, de unas 12 a 38 al mes.\nEl tiempo de respuesta bajó de 24 horas a menos de 2 minutos.\nLa conversión del sitio subió 85%.\nLas reseñas en Google pasaron de 12 a 47.\n40% de los clientes nuevos llegan ahora fuera del horario de oficina.")),
        ("Margarita Bravo", t("Within 90 days of launch:\nWebsite traffic increased 240%.\nQualified inquiries tripled, with higher average project values.\nResponse time dropped from 2 days to under 2 minutes.\nSocial media engagement went up 310%.\nFor the first time in her career, Margarita had to start a waitlist.", "A 90 días del lanzamiento:\nEl tráfico del sitio subió 240%.\nLas consultas calificadas se triplicaron, con proyectos de mayor valor.\nEl tiempo de respuesta bajó de 2 días a menos de 2 minutos.\nLa interacción en redes subió 310%.\nPor primera vez en su carrera, Margarita tuvo que abrir lista de espera.")),
        ("Living &amp; Inspire", t("Within 6 months:\nOrganic traffic grew 180%.\nEngagement rate increased 95%.\nNewsletter subscribers grew 2.5x.\nSocial following doubled.\nAd revenue increased 60%.", "En 6 meses:\nEl tráfico orgánico creció 180%.\nLa interacción subió 95%.\nLos suscriptores del boletín se multiplicaron por 2.5.\nLos seguidores en redes se duplicaron.\nLos ingresos por publicidad subieron 60%.")),
        ("Dimiter Marinov", t("From local word of mouth to a global operation:\nOnline class enrollment up 320% in the first 3 months.\n5x more mentoring inquiries through the website.\nStudents from more than 12 countries.\nAutomated systems handle inquiries 24/7.", "Del voz a voz local a una operación global:\nInscripciones a clases en línea +320% en los primeros 3 meses.\n5 veces más consultas de mentoría desde el sitio.\nEstudiantes de más de 12 países.\nLas consultas se atienden automáticamente 24/7.")),
    ]
    # foto del proyecto de cada cliente como avatar
    faces = {"Margarita Bravo": "margarita-bravo.jpg", "Ricardo Alvarez": "villazzo-1.jpg", "Villazzo": "villazzo-2.jpg",
             "Elena Vasquez": "living-inspire-1.jpg", "Living &amp; Inspire": "living-inspire-detail.jpg",
             "David Walker": "walker-accounting.jpg", "Walker Accounting": "walker-accounting-detail.jpg", "Dimiter Marinov": "dimiter-marinov.webp"}


    def card(text, name, job, photo=""):
        face = f'<img src="{base.replace("es/", "")}portfolio/{faces[name]}" alt="" loading="lazy">'
        top = (f'<img class="cover" src="https://images.unsplash.com/photo-{photo}?w=600&h=880&fit=crop&crop=faces&q=72&auto=format" alt="" loading="lazy">' if photo else "")
        return (f'<article class="say">{top}<div class="who">{face}<div><b>{name}</b><span>{job}</span></div></div>'
                f'<p>{text}</p><button type="button" class="more" hidden>{t("Read more", "Leer más")}</button></article>')


    q = [card(f"“{text}”", name, job) for text, name, job in quotes]
    people = ["1556761175-5973dc0f32e7", "1521737604893-d14cc237f11d", "1542744173-8e7e53415bb0", "1600880292203-757bb62b4baf", "1522071820081-009f0129c71c"]
    r = [card(f'<strong class="stat">{figure}</strong>{text}', name, role, ph) for (name, figure, text), ph in zip(results, people)]
    long = [card(text, name, t("The full story", "El caso completo")) for name, text in stories]
    cards = [q[0], r[0], long[1], q[1], long[0], q[3], r[2], long[2], q[2], r[1], q[4], long[3], r[3], q[5], long[4], r[4]]
    quote_html = "".join(cards)

    tools = [("Google", "google", "#4285f4"), ("Meta", "meta", "#2b8cff"), ("Shopify", "shopify", "#95bf47"), ("Instagram", "instagram", "#ff4f8b"),
             ("Semrush", "semrush", "#ff642d"), ("Stripe", "stripe", "#8b85ff"), ("LinkedIn", "linkedin", "#3b9be8"), ("YouTube", "youtube", "#ff3b3b"),
             ("Anthropic", "anthropic", "#d9a27e"), ("OpenAI", "openai", "#4fd1a5"), ("Figma", "figma", "#ff7262"), ("Netlify", "netlify", "#32e6e2")]
    icon = "https://cdn.jsdelivr.net/npm/simple-icons@11.14.0/icons/{}.svg"
    tool_list = "".join(f'<li style="--c:{c};--logo:url({icon.format(slug)})"><i aria-hidden="true"></i><span>{name}</span></li>' for name, slug, c in tools)

    # ---------- system demo ----------
    stages = [
        (t("Get found", "Que te encuentren"), t("Search, local SEO, paid campaigns and content that put you in front of people who are already looking.", "Búsqueda, SEO local, pauta y contenido que te ponen frente a quienes ya te están buscando.")),
        (t("Build trust", "Genera confianza"), t("Website, messaging, reviews and positioning that make choosing you easy.", "Sitio web, mensajes, reseñas y posicionamiento para que elegirte sea fácil.")),
        (t("Convert intent", "Convierte la intención"), t("Pages, forms, calls to action and a booking flow without friction.", "Páginas, formularios, llamados a la acción y una reserva sin fricción.")),
        (t("Follow up & close", "Da seguimiento y cierra"), t("Automations and lead handling that stop opportunities from slipping away.", "Automatizaciones y manejo de prospectos para que no se escape ninguna oportunidad.")),
        (t("Retain & refer", "Retén y refiere"), t("Turn client wins into repeat business, reviews and referrals.", "Convierte cada cliente satisfecho en recompra, reseñas y referidos.")),
    ]
    shot = "https://images.unsplash.com/photo-{}?w=1400&h=800&fit=crop&q=75&auto=format"
    stage_photos = ["1551836022-d5d88e9218df", "1600880292089-90a7e086ee0c", "1556742049-0cfed4f6a45d",
                    "1522071820081-009f0129c71c", "1600880292203-757bb62b4baf"]
    stage_html = "".join(
        f'<div class="stage"><div class="photo"><img src="{shot.format(ph)}" alt="" loading="lazy" decoding="async"></div>'
        f'<div class="info"><span class="num">{i}</span><h3>{h}</h3><p>{p}</p></div></div>'
        for i, ((h, p), ph) in enumerate(zip(stages, stage_photos), 1))
    track_html = "".join(f'<button type="button" aria-label="{h}">{h}</button>' for h, _ in stages)

    # ---------- topics ----------
    topics = [
        ("g1", "ai", t("AI", "IA"), t("AI agents for your business", "Agentes de IA para tu negocio"), t("Where they help, where they don't, and how to start.", "Dónde ayudan, dónde no y cómo empezar.")),
        ("g2", "search", "SEO", t("Local SEO that gets you chosen", "SEO local para que te elijan"), t("Show up on the map when intent is high.", "Aparece en el mapa cuando hay intención de compra.")),
        ("g3", "ads", t("Ads", "Pauta"), t("Paid campaigns without waste", "Campañas pagas sin desperdicio"), t("Test with purpose and read what matters.", "Prueba con propósito y mira lo que importa.")),
        ("g4", "star", t("Trust", "Confianza"), t("Reviews that drive revenue", "Reseñas que generan ingresos"), t("Turn happy clients into visible proof.", "Convierte clientes felices en prueba visible.")),
        ("g5", "phone", t("AI", "IA"), t("Voice agents for missed calls", "Agentes de voz para llamadas perdidas"), t("Answer after hours and book the appointment.", "Responde fuera de horario y agenda la cita.")),
        ("g2", "content", t("Content", "Contenido"), t("Content that builds authority", "Contenido que construye autoridad"), t("Earn trust before the first call.", "Gana confianza antes de la primera llamada.")),
        ("g4", "web", "Web", t("Websites that convert", "Sitios web que convierten"), t("Clear offer, fast pages, easy booking.", "Oferta clara, páginas rápidas y reserva fácil.")),
        ("g1", "flow", t("Automation", "Automatización"), t("Follow-up on autopilot", "Seguimiento en piloto automático"), t("SMS and email sequences that feel personal.", "Secuencias de SMS y correo que se sienten personales.")),
        ("g5", "mail", t("Retention", "Retención"), t("Bring clients back", "Haz que tus clientes vuelvan"), t("Reminders, reactivation and referrals.", "Recordatorios, reactivación y referidos.")),
        ("g3", "chart", t("Data", "Datos"), t("Measure what moves revenue", "Mide lo que mueve ingresos"), t("Clear attribution instead of vanity metrics.", "Atribución clara en lugar de métricas de vanidad.")),
    ]
    topic_html = "".join(
        f'<li class="card"><div class="top"><span class="tag">{tag}</span><div class="art {g}">{svg(ic)}</div></div><div class="txt"><b>{h}</b><span>{p}</span></div></li>'
        for g, ic, tag, h, p in topics)

    # ---------- work ----------
    cases = [
        ("villazzo-1.jpg", "Villazzo", t("Luxury villa rentals in Miami with beautiful properties and an inconsistent digital presence. We brought brand consistency to every channel and built targeted campaigns.", "Alquiler de villas de lujo en Miami: propiedades hermosas y una presencia digital inconsistente. Unificamos la marca en todos los canales y creamos campañas segmentadas."), [t("Web design", "Diseño web"), t("Paid search", "Pauta en buscadores"), "Branding"]),
        ("margarita-bravo.jpg", "Margarita Bravo", t("A luxury interior design studio whose online presence wasn't telling the story of its work. We rebuilt every digital touchpoint to match it.", "Un estudio de diseño de interiores de lujo cuya presencia en línea no contaba la historia de su trabajo. Reconstruimos cada punto de contacto digital."), [t("Web design", "Diseño web"), t("Social media", "Redes sociales"), t("Brand strategy", "Estrategia de marca")]),
        ("living-inspire-1.jpg", "Living &amp; Inspire", t("A boutique lifestyle publication with a loyal audience and no growth engine. We designed a content strategy and a brand identity that captured its editorial voice.", "Una publicación de estilo de vida con audiencia fiel y sin motor de crecimiento. Diseñamos una estrategia de contenido y una identidad que reflejan su voz editorial."), [t("Web design", "Diseño web"), "Branding", t("Content", "Contenido")]),
    ]
    case_html = "".join(
        f'<article class="case"><div class="pic"><img src="{a}{img}" alt="{name}" loading="lazy"></div><div class="body"><h3>{name}</h3><p>{txt}</p><div class="chips">{"".join(f"<i>{c}</i>" for c in chips)}</div><a class="btn btn-o dark" href="{SITE}/our-work">{t("See the work", "Ver el trabajo")} <i>→</i></a></div></article>'
        for img, name, txt, chips in cases)

    # ---------- why ----------
    why = [
        (t("Master practical marketing &amp; AI", "Domina el marketing y la IA en la práctica"), t("Tactics and frameworks you can apply this week. We test new tools constantly, keep what performs and ignore the hype.", "Tácticas y marcos que puedes aplicar esta semana. Probamos herramientas nuevas todo el tiempo, nos quedamos con lo que funciona e ignoramos la moda."), "#topics", t("Explore topics", "Explorar temas")),
        (t("See exactly what is moving revenue", "Mira exactamente qué mueve tus ingresos"), t("Priorities, execution and core metrics in one dashboard, without waiting for static monthly reports.", "Prioridades, ejecución y métricas clave en un solo tablero, sin esperar informes mensuales estáticos."), "#system", t("See the system", "Ver el sistema")),
        (t("One team. Everything connected.", "Un equipo. Todo conectado."), t("Search, website, ads, automations and follow-up working as one system, so you stop coordinating and start closing.", "Búsqueda, sitio web, pauta, automatizaciones y seguimiento como un solo sistema, para que dejes de coordinar y empieces a cerrar."), "#work", t("See our work", "Ver trabajos")),
    ]
    lessons = [t("Where your leads leak", "Dónde se fugan tus prospectos"), t("Anatomy of a clear offer", "Anatomía de una oferta clara"), t("Follow-up in minutes", "Seguimiento en minutos"), t("Reviews on autopilot", "Reseñas en automático")]
    dash = f"{a}full-service-marketing-agency-dashboard.webp"
    visuals = [
        f'''<div class="visual v1 rv"><div class="nodes"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M30 22 C70 18 80 30 70 47 S30 62 42 80" vector-effect="non-scaling-stroke"/></svg><b>{t("Found","Visible")}</b><b>{t("Trust","Confía")}</b><b>{t("Book","Reserva")}</b></div>
<div><img src="{a}santi-sosa.webp" alt="Santi Sosa" loading="lazy"></div><div><img src="{a}margarita-bravo.jpg" alt="" loading="lazy"></div>
<div class="list"><h4>{t("Growth basics","Bases de crecimiento")}</h4>{"".join(f'<div style="--i:{i}">{x}</div>' for i, x in enumerate(lessons))}</div></div>''',
        f'<div class="visual v2 rv"><div class="device"><img src="{dash}" alt="{t("Business dashboard with visibility into shipped work and performance", "Tablero del negocio con el trabajo entregado y el desempeño")}" loading="lazy"></div></div>',
        f'''<div class="visual v3 rv"><div class="orbit o1"><span style="--x:50%;--y:0%">SEO</span><span style="--x:93%;--y:75%">{t("AI","IA")}</span><span style="--x:7%;--y:75%">Web</span></div>
<div class="orbit o2"><span style="--x:15%;--y:15%">{t("Ads","Pauta")}</span><span style="--x:85%;--y:15%">{t("Reviews","Reseñas")}</span><span style="--x:98%;--y:62%">{t("Calls","Llamadas")}</span><span style="--x:50%;--y:100%">{t("Booking","Reservas")}</span><span style="--x:2%;--y:62%">Email</span></div><div class="hub"><img src="{a}adm-logo.png" alt=""></div></div>''',
    ]
    why_html = ""
    for i, (h, p, href, cta) in enumerate(why):
        steps = "".join(f'<a href="#why{j + 1}" class="{"on" if j == i else ""}">{j + 1}</a>' for j in range(3))
        why_html += f'<div class="feature wrap" id="why{i + 1}"><div class="copy rv"><div class="steps">{steps}</div><div class="eyebrow">{t("Why All Digital Media", "Por qué All Digital Media")}</div><h3>{h}</h3><p>{p}</p><a class="btn btn-o dark" href="{href}">{cta} <i>→</i></a></div>{visuals[i]}</div>'

    # ---------- blog ----------
    icons = {"ai-creative": '<path d="M12 3l1.800 5.200L19 10l-5.200 1.800L12 17l-1.800-5.200L5 10l5.200-1.800ZM19 16l.8 2.200L22 19l-2.200.8L19 22l-.8-2.200L16 19l2.200-.8Z"/>',
             "strategy": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
             "ai-solutions": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8.5 21h7"/>',
             "marketing": '<path d="M12 3l2.700 5.600 6.100.800-4.500 4.200 1.100 6-5.400-3-5.400 3 1.100-6-4.500-4.200 6.100-.800Z"/>'}
    latest = blog.load_all()[:4]
    post_html = ""
    for i, p in enumerate(latest, 1):
        v = p["es"] if es and p["es"] else p["en"]
        cat = p["cat"][1 if es else 0]
        read = t("Read article", "Leer artículo") if p["es"] or not es else "Leer artículo (en inglés)"
        cover = p["cover"].replace("w=1600&h=900", "w=640&h=760")
        post_html += (f'<li><span class="node" aria-hidden="true"><svg viewBox="0 0 24 24">{icons.get(blog.key(p["cat"][0]), icons["marketing"])}</svg></span>'
                      f'<a class="post" href="{SITE}{blog.url(p, es)}"><img src="{cover}" alt="" loading="lazy" decoding="async">'
                      f'<em aria-hidden="true">{i:02d}</em><small>{cat}</small><b>{v["title"]}</b><p>{v["desc"]}</p><span>{read}</span></a></li>')

    old = [t("3 to 5 vendors that don't talk", "De 3 a 5 proveedores que no se hablan"), t("A different invoice from each", "Una factura distinta de cada uno"), t("No shared strategy", "Sin estrategia compartida"), t("Static monthly reports", "Informes mensuales estáticos"), t("AI tools you have to run alone", "Herramientas de IA que operas por tu cuenta"), t("Leads that slip through", "Prospectos que se escapan")]
    new = [t("One accountable team", "Un solo equipo responsable"), t("One connected system", "Un sistema conectado"), t("Weekly improvements", "Mejoras semanales"), t("Live visibility of the work", "Visibilidad del trabajo en vivo"), t("Expert-led, AI-amplified", "Dirigido por expertos, potenciado por IA"), t("Follow-up from inquiry to booking", "Seguimiento desde la consulta hasta la reserva")]

    faqs = [
        (t("What is All Digital Media?", "¿Qué es All Digital Media?"), t("One team that builds and manages the growth system behind your business, from visibility to booking.", "Un equipo que construye y gestiona el sistema de crecimiento de tu negocio, desde la visibilidad hasta la reserva.")),
        (t("Who is it for?", "¿Para quién es?"), t("Service businesses that rely on leads, consultations, bookings or appointments, where one new client is worth real money.", "Negocios de servicios que dependen de prospectos, consultas, reservas o citas, donde un cliente nuevo vale mucho.")),
        (t("What does the free audit include?", "¿Qué incluye la auditoría gratuita?"), t("A review of your Google presence, a mystery call, a website experience audit, your reviews, the biggest leaks ranked and a fix roadmap. Delivered in 48 hours.", "Revisión de tu presencia en Google, una llamada incógnita, auditoría de tu sitio web, tus reseñas, las principales fugas ordenadas y una ruta de corrección. Se entrega en 48 horas.")),
        (t("Do I need to buy new AI tools?", "¿Tengo que comprar herramientas de IA?"), t("No. We use AI where it improves speed, qualification, follow-up and consistency. You don't get another tool to manage.", "No. Usamos IA donde mejora la velocidad, la calificación, el seguimiento y la consistencia. No recibes otra herramienta que administrar.")),
        (t("How do we start?", "¿Cómo empezamos?"), t("A 15-minute discovery, then the 48-hour audit. If you move forward, we build and operate the system with you.", "Una sesión de descubrimiento de 15 minutos y luego la auditoría de 48 horas. Si decides avanzar, construimos y operamos el sistema contigo.")),
        (t("Do I have to sign a contract to get the audit?", "¿Debo firmar un contrato para recibir la auditoría?"), t("No. No credit card, no contract and no forced sales call. The audit is yours to keep.", "No. Sin tarjeta, sin contrato y sin llamada de ventas obligatoria. La auditoría es tuya.")),
    ]
    faq_html = "".join(f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{r}</p></details>" for i, (q, r) in enumerate(faqs))

    title = t("All Digital Media | Learn how to grow your business with marketing &amp; AI", "All Digital Media | Aprende a hacer crecer tu negocio con marketing e IA")
    desc = t("Marketing strategies, AI and one connected system to turn visibility into booked clients.", "Estrategias de marketing, IA y un sistema conectado para convertir visibilidad en clientes que reservan.")
    if es:
        groups = [
            ("Servicios", [("/es/marketing-experiencial", "Marketing experiencial", "Todo el recorrido de tu cliente"),
                           ("/es/soluciones-ia", "Soluciones de IA", "Captación y seguimiento automáticos"),
                           ("/es/automatizacion-de-mercadeo", "Automatización de mercadeo", "CRM, correo y mensajes conectados"),
                           ("/es/manago-ai", "ManagO AI", "Marketing moderno con IA"),
                           ("/es/markethink-ecommerce", "Markethink ecommerce", "Agentes de IA para tu tienda"),
                           ("/es/salesmanago", "SALESmanago", "Plataforma de automatización")]),
        ]
        links = [("/es/nuestro-trabajo", "Trabajos"), ("/es/blog", "Blog"), ("/es/contacto", "Contacto")]
    else:
        groups = [
            ("Services", [("/experience-marketing", "Experience marketing", "The whole customer journey"),
                          ("/ai-solutions", "AI solutions", "Lead capture and follow-up on autopilot"),
                          ("/growth-partners", "Growth Partners", "We invest in your growth"),
                          ("/services/law-firm-marketing", "Law firm marketing", "A system that drives cases"),
                          ("/pricing", "Pricing", "Simple managed plans")]),
            ("Industries", [("/industries/legal", "Legal", "Marketing for law firms"),
                            ("/industries/medical", "Medical", "Marketing for practices"),
                            ("/marketing-for-personal-injury-lawyers", "Personal injury lawyers", "More qualified cases"),
                            ("/marketing-for-interior-designers", "Interior designers", "Premium positioning"),
                            ("/la-interior-designers-branding", "LA interior designers", "Branding that raises minimums")]),
        ]
        links = [("/our-work", "Our work"), ("/blog", "Blog"), ("/contact", "Contact")]
    nav_html = "".join(
        f'<div class="dd"><button type="button" class="dd-btn" aria-expanded="false">{name}<i aria-hidden="true"></i></button><div class="dd-menu">'
        + "".join(f'<a href="{SITE}{h}"><b>{x}</b><small>{d}</small></a>' for h, x, d in items) + "</div></div>" for name, items in groups)
    nav_html += "".join(f'<a href="{SITE}{h}">{x}</a>' for h, x in links)
    free = t("Free audit", "Auditoría gratis")
    login = t("Log in", "Ingresar")

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#060b16">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="es" href="{SITE}/es/">
<link rel="icon" href="{a}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a}styles.css?v={ver("styles.css")}">
<script>document.documentElement.className='js'</script>
</head>
<body>
<div class="promo">{t("This month's free audit slots close in", "Los cupos de auditoría gratis de este mes cierran en")} <span class="countdown" aria-live="off"></span><a href="{audit}">{t("Request it →", "Pídela →")}</a><button type="button" aria-label="{t("Close", "Cerrar")}">×</button></div>
<header>
  <div class="wrap bar">
    <a class="logo" href="{base}" aria-label="All Digital Media"><img src="{a}adm-logo.png" alt="All Digital Media" width="97" height="48"></a>
    <nav class="main" aria-label="{t("Main", "Principal")}">{nav_html}<button type="button" class="login">{login}</button></nav>
    <div class="tools">
      <div class="lang"><a href="{other_en}" hreflang="en"{"" if es else ' aria-current="page"'}>EN</a><a href="{other_es}" hreflang="es"{' aria-current="page"' if es else ""}>ES</a></div>
      <a class="btn btn-a" href="{audit}">{free} <i>→</i></a>
      <button type="button" class="burger" aria-label="{t("Menu", "Menú")}" aria-expanded="false"><span></span><span></span></button>
    </div>
  </div>
</header>

<main>
<section class="hero" id="top">
  <div class="hero-grid">
    <div class="hero-copy">
      <h1>{h1}</h1>
      <div class="fade">
        <p>{t("Marketing strategies, AI and one connected system to turn visibility into booked clients. Built for business owners who want to grow smarter, not louder.", "Estrategias de marketing, IA y un sistema conectado para convertir visibilidad en clientes que reservan. Para dueños de negocio que quieren crecer con inteligencia, no con ruido.")}</p>
        <ul class="pills"><li>{t("Marketing strategy", "Estrategia de marketing")}</li><li>{t("Applied AI", "IA aplicada")}</li><li>{t("Real cases", "Casos reales")}</li></ul>
        <div class="cta-col"><a class="btn btn-a" href="{audit}">{t("Get your free audit", "Pide tu auditoría gratis")} <i>→</i></a><a class="btn btn-o" href="#system">{t("See how it works", "Mira cómo funciona")}</a></div>
      </div>
    </div>
    <div class="flow fade" tabindex="0" aria-roledescription="carousel" aria-label="{t("Highlights", "Destacados")}">{slide_html}</div>
  </div>
</section>

<section class="band" aria-label="{t("Tools we work with", "Herramientas con las que trabajamos")}">
  <div class="wrap band-box rv">
    <div class="eyebrow">{t("Tools we work with", "Herramientas con las que trabajamos")}</div>
    <div class="marquee"><ul>{tool_list}</ul><ul aria-hidden="true">{tool_list}</ul></div>
    <q>{t("Not another freelancer stack. Not another black-box agency.", "No más freelancers sueltos. No más agencias caja negra.")}</q>
  </div>
</section>

<section class="press">
  <div class="wrap center rv"><div class="eyebrow">{t("Industries we grow", "Sectores que hacemos crecer")}</div><ul>{press}</ul></div>
</section>

<section class="demo" id="system">
  <div class="wrap center rv"><div class="eyebrow">{t("The system", "El sistema")}</div><h2>{t("Learn the path from attention to revenue", "El camino de la atención al ingreso")}</h2></div>
  <div class="wrap"><div class="player rv"><div class="screen">{stage_html}</div><div class="controls"><button type="button" class="play" aria-label="{t("Play or pause", "Reproducir o pausar")}">❚❚</button><div class="tracks">{track_html}</div></div></div></div>
  <p class="center" style="margin-top:34px"><a class="btn btn-o" href="{audit}">{t("Find your leaks", "Encuentra tus fugas")} <i>→</i></a></p>
</section>

<section class="topics" id="topics">
  <div class="wrap center rv"><div class="eyebrow">{t("Topics", "Temas")}</div><h2>{t("What you'll learn", "Qué vas a aprender")}</h2></div>
  <div class="rail rv"><ul>{topic_html}</ul></div>
</section>

<section class="team" id="team">
  <div class="wrap center rv"><div class="eyebrow">{t("Your mentors", "Tus mentores")}</div><h2>{t("Learn from the people who run the system", "Aprende de quienes operan el sistema")}</h2></div>
  <div class="wrap team-grid">{team_html}</div>
</section>

<section class="voices light" id="voices">
  <div class="wrap center rv"><div class="eyebrow">{t("Testimonials", "Testimonios")}</div><h2>{t("What our clients say", "Lo que dicen nuestros clientes")}</h2></div>
  <div class="wrap">
    <div class="wall-box"><div class="wall">{quote_html}</div>
    <div class="wall-more"><button type="button" id="wall-more">{t("Load more", "Ver más")}</button></div></div>
  </div>
</section>

<section class="work light" id="work">
  <div class="wrap center rv"><div class="eyebrow">{t("Our work", "Nuestro trabajo")}</div><h2>{t("Real businesses, real projects", "Negocios reales, proyectos reales")}</h2></div>
  <div class="work-track">{case_html}</div>
  <div class="arrows"><button type="button" data-prev aria-label="{t("Previous", "Anterior")}">←</button><button type="button" data-next aria-label="{t("Next", "Siguiente")}">→</button></div>
</section>

<section class="why light" aria-label="{t("Why All Digital Media", "Por qué All Digital Media")}">{why_html}</section>

<section class="blog light" id="insights">
  <div class="wrap"><div class="center rv"><div class="eyebrow">{t("Insights &amp; strategy", "Ideas y estrategia")}</div><h2>{t("Start learning today", "Empieza a aprender hoy")}</h2></div><ol class="timeline">{post_html}</ol>
  <p class="center" style="margin-top:20px"><a class="btn btn-o dark" href="{SITE}/blog">{t("All articles", "Todos los artículos")} <i>→</i></a></p></div>
</section>

<section class="cutover" id="audit">
  <div class="wrap audit rv">
    <div><div class="eyebrow">{t("Free 48-hour audit", "Auditoría gratis en 48 horas")}</div><h2>{t("See your business through your customer's eyes", "Mira tu negocio con los ojos de tu cliente")}</h2><p>{t("We search for you, call you, visit your site and read your reviews, just like a real customer. No credit card, no contract.", "Te buscamos, te llamamos, visitamos tu sitio y leemos tus reseñas, como un cliente real. Sin tarjeta y sin contrato.")}</p></div>
    <form class="lead" name="{t("homepage-audit", "homepage-audit-es")}" action="/thank-you/" method="POST" data-netlify="true" netlify-honeypot="bot-field"
      data-sending="{t("Sending…", "Enviando…")}" data-ok="{t("Received. We will send your audit within 48 hours.", "Recibido. Te enviaremos tu auditoría en 48 horas.")}" data-fail="{t("This form is not connected yet. Please use the Contact page.", "Este formulario aún no está conectado. Usa la página de contacto.")}">
      <input type="hidden" name="form-name" value="{t("homepage-audit", "homepage-audit-es")}"><input class="hp" name="bot-field" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label>{t("Your name", "Tu nombre")}<input name="name" required autocomplete="name"></label>
      <label>Email<input type="email" name="email" required autocomplete="email"></label>
      <label>{t("Website", "Sitio web")}<input name="website" autocomplete="url"></label>
      <button class="btn btn-a" type="submit">{t("Get my free audit", "Quiero mi auditoría")} <i>→</i></button>
      <div class="status" role="status"></div>
    </form>
  </div>
</section>

<section class="compare">
  <div class="wrap"><h2 class="center rv">{t("Scattered marketing wasn't built for the AI era", "El marketing disperso no sirve en la era de la IA")}</h2>
    <div class="vs">
      <div class="old rv"><h3>{t("The vendor stack", "Proveedores sueltos")}</h3><ul>{"".join(f"<li>{x}</li>" for x in old)}</ul></div>
      <div class="new rv"><h3>All Digital Media</h3><ul>{"".join(f"<li>{x}</li>" for x in new)}</ul><a class="btn btn-a" href="{audit}">{free} <i>→</i></a></div>
    </div>
  </div>
</section>

<section class="guarantee">
  <div class="wrap guar rv">
    <div class="seal" aria-hidden="true"><b>48</b><span>{t("hours", "horas")}</span></div>
    <div><div class="eyebrow">{t("Our commitment", "Nuestro compromiso")}</div><h2>{t("No risk to get started", "Empiezas sin riesgo")}</h2><p>{t("Your audit is delivered in 48 hours. No credit card, no contract and no forced sales call, and it is yours to keep.", "Recibes tu auditoría en 48 horas. Sin tarjeta, sin contrato y sin llamada de ventas obligatoria, y es tuya.")}</p></div>
  </div>
</section>

<section class="wrap founder">
  <img class="rv" src="{a}santi-sosa.webp" alt="Santi Sosa, {t("founder of All Digital Media", "fundador de All Digital Media")}" loading="lazy">
  <div class="rv"><div class="eyebrow">{t("Our mission", "Nuestra misión")}</div>
    <blockquote>“{t("Not another freelancer stack. Not another black-box agency. One team that runs the whole system behind your growth.", "Ni más freelancers sueltos ni otra agencia caja negra. Un equipo que opera todo el sistema detrás de tu crecimiento.")}”</blockquote>
    <p><a href="https://www.linkedin.com/in/santiagososa/" target="_blank" rel="noopener">Santi Sosa</a> · {t("Founder, All Digital Media", "Fundador, All Digital Media")}</p>
  </div>
</section>

<section class="faq light">
  <div class="wrap"><h2 class="rv">{t("Frequently asked questions", "Preguntas frecuentes")}</h2><div class="rv">{faq_html}</div></div>
</section>

<section class="cutover">
  <div class="wrap audit rv"><div><h2>{t("Book a 15-minute discovery call", "Agenda una llamada de 15 minutos")}</h2></div>
  <div><p style="margin:0 0 22px">{t("Show us your goals and bottlenecks. We will identify where growth is being held back.", "Cuéntanos tus metas y cuellos de botella. Identificaremos qué está frenando tu crecimiento.")}</p><a class="btn btn-a" href="{SITE}/contact">{t("Talk to us", "Hablemos")} <i>→</i></a></div></div>
</section>
</main>

<footer>
  <div class="wrap">
    <div class="foot">
      <div><img src="{a}adm-logo.png" alt="All Digital Media" loading="lazy"></div>
      <nav><h4>{t("Explore", "Explora")}</h4><a href="{SITE}{"/es/marketing-experiencial" if es else "/experience-marketing"}">{t("Experience marketing", "Marketing experiencial")}</a><a href="{SITE}{"/es/soluciones-ia" if es else "/ai-solutions"}">{t("AI solutions", "Soluciones de IA")}</a><a href="{base}#system">{t("How it works", "Cómo funciona")}</a><a href="{base}#topics">{t("What you'll learn", "Qué aprenderás")}</a></nav>
      <nav><h4>{t("Company", "Empresa")}</h4><a href="{SITE}{"/es/nuestro-trabajo" if es else "/our-work"}">{t("Our work", "Trabajos")}</a><a href="{SITE}{"/es/blog" if es else "/blog"}">Blog</a>{"" if es else f'<a href="{SITE}/pricing">Pricing</a><a href="{SITE}/growth-partners">Growth Partners</a>'}<a href="{SITE}{"/es/contacto" if es else "/contact"}">{t("Contact", "Contacto")}</a></nav>
      <div><h4>{t("Still have questions?", "¿Tienes preguntas?")}</h4><p style="margin-bottom:18px">{t("We build and manage the growth system behind your business.", "Construimos y gestionamos el sistema de crecimiento de tu negocio.")}</p><a class="btn btn-a" href="{SITE}/contact">{t("Contact us", "Escríbenos")}</a></div>
    </div>
    <div class="legal"><span>© 2026 All Digital Media. {t("All rights reserved.", "Todos los derechos reservados.")}</span></div>
  </div>
</footer>

<dialog id="login" aria-labelledby="login-t"><button type="button" class="x" data-close aria-label="{t("Close", "Cerrar")}">×</button><h3 id="login-t">{t("Client portal", "Portal de clientes")}</h3><p>{t("Online access is coming soon. If you are a client, contact your team.", "El acceso en línea estará disponible pronto. Si eres cliente, escribe a tu equipo.")}</p><a class="btn btn-a" href="{SITE}/contact">{t("Contact us", "Escríbenos")}</a></dialog>
<dialog id="offer" aria-labelledby="offer-t"><button type="button" class="x" data-close aria-label="{t("Close", "Cerrar")}">×</button><div class="eyebrow">{t("Free", "Gratis")}</div><h3 id="offer-t">{t("Where are you losing clients?", "¿Dónde estás perdiendo clientes?")}</h3><p>{t("Get a free audit of your whole customer journey, delivered in 48 hours.", "Recibe en 48 horas una auditoría gratuita de todo el recorrido de tu cliente.")}</p><a class="btn btn-a" href="{audit}" data-close>{t("Get my audit", "Quiero mi auditoría")} <i>→</i></a></dialog>
<script src="{a}main.js?v={ver("main.js")}" defer></script>
</body>
</html>
'''


# ---------- páginas internas ----------
PAIRS = {"free-audit": "es/auditoria-gratis", "contact": "es/contacto", "our-work": "es/nuestro-trabajo", "blog": "es/blog",
         "ai-solutions": "es/soluciones-ia", "experience-marketing": "es/marketing-experiencial"}
PAIRS.update({v: k for k, v in list(PAIRS.items())})
DARK = re.compile(r"hero|cta|problem|dark|final|newsletter|testimonial|strip|ty-page|demo")


def localize(doc):
    """Convierte los enlaces al dominio en enlaces propios con barra final."""
    return re.sub(r'(<a\b[^>]*?href=")%s(/[^"#?]*?)/?(["#?])' % re.escape(SITE), lambda m: m[1] + m[2].rstrip("/") + "/" + m[3], doc)


def home(lang):
    return localize(page(lang))


def scope(classes):
    return " ".join(c if c.startswith("g-") or c in ("hp", "rv") else "x-" + c for c in classes.split())


def inner(d):
    path = d["path"]
    es = path == "es" or path.startswith("es/")
    lang = "es" if es else "en"
    doc = home(lang)
    body, light = [], 0
    for i, s in enumerate(d.get("sections", [])):
        cls = s["cls"]
        first = i == 0 or (i == 1 and cls == "hero")
        if cls in ("skip-link", "masthead", "header", "sticky-mobile-cta"):
            continue
        if "post-content" in cls:
            tone = "light prose"
        elif first or DARK.search(cls):
            tone = "dark"
        else:
            light += 1
            tone = "light" + (" alt" if light % 2 == 0 else "")
        head = " page-hero-x" if not body else ""
        content = re.sub(r'class="([^"]*)"', lambda m: f'class="{scope(m[1])}"', s["html"])
        body.append(f'<section class="inner {tone}{head} {scope(cls)}"><div class="wrap rv">{content}</div></section>')
    main = '<main class="inner-main">\n' + (d["raw"] if d.get("raw") else "\n".join(body)) + "\n</main>"
    doc = re.sub(r"<main>.*</main>", lambda m: main, doc, flags=re.S)
    doc = re.sub(r'<div class="promo">.*?</div>\n', "", doc)
    doc = re.sub(r'<dialog id="offer".*?</dialog>\n', "", doc)
    doc = doc.replace('href="#audit"', f'href="{"/es/auditoria-gratis/" if es else "/free-audit/"}"')
    for anchor in ("system", "topics", "work", "insights"):
        doc = doc.replace(f'href="#{anchor}"', f'href="{"/es/" if es else "/"}#{anchor}"')
    title, desc = html.escape(d["title"]), html.escape(d["desc"])
    doc = re.sub(r"<title>.*?</title>", lambda m: f"<title>{title}</title>", doc)
    doc = re.sub(r'<meta name="description" content=".*?">', lambda m: f'<meta name="description" content="{desc}">', doc)
    pair = PAIRS.get(path)
    en_path, es_path = (pair, path) if es else (path, pair)
    alts = f'<link rel="canonical" href="{SITE}/{path}/">'
    if pair:
        alts += f'\n<link rel="alternate" hreflang="en" href="{SITE}/{en_path}/">\n<link rel="alternate" hreflang="es" href="{SITE}/{es_path}/">'
        doc = doc.replace('<a href="/" hreflang="en"', f'<a href="/{en_path}/" hreflang="en"').replace('<a href="/es/" hreflang="es"', f'<a href="/{es_path}/" hreflang="es"')
    alts += "".join(f'\n<script type="application/ld+json">{x}</script>' for x in d["ld"])
    doc = re.sub(r'<link rel="alternate" hreflang="en".*?\n<link rel="alternate" hreflang="es".*?>', lambda m: alts, doc)
    # esos casos no existen en español: se enlaza la versión en inglés
    doc = re.sub(r'href="/es/nuestro-trabajo/([\w-]+)/"', r'href="/our-work/\1/"', doc)
    if path == "thank-you":
        doc = doc.replace("<head>", '<head>\n<meta name="robots" content="noindex">')
    return doc


def write(rel, doc):
    f = ROOT / rel / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    # rutas relativas: así funciona en el dominio, en GitHub Pages (subcarpeta) y en local
    up = "../" * len([x for x in rel.split("/") if x]) or "./"
    doc = re.sub(r'(?<![\w-])(href|src|action)="/(?!/)', lambda m: f'{m[1]}="{up}', doc)
    f.write_text(doc, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write("", home("en"))
    write("es", home("es"))
    paths = ["", "es/"]
    for f in sorted((ROOT / "content").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        write(d["path"], inner(d))
        if d["path"] != "thank-you":
            paths.append(d["path"] + "/")
    for d in blog.pages(PAIRS):
        write(d["path"], inner(d))
        paths.append(d["path"] + "/")
    urls = "".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in paths)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print("OK", len(paths), "páginas")
