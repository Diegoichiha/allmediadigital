"""Blog: índice, artículos y relacionados (EN/ES). Lo usa build.py."""
import fx
import html
import json
import re
from pathlib import Path

from blog_posts import POSTS as NEW, sources

ROOT = Path(__file__).parent
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
MONTHS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
CAT_ES = {"strategy": "Estrategia", "ai solutions": "Soluciones de IA", "marketing": "Marketing"}
TEAM = ("All Digital Media team", "Equipo de All Digital Media")


def fdate(iso, es):
    y, m, d = (int(x) for x in iso[:10].split("-"))
    return f"{d} de {MONTHS_ES[m - 1]} de {y}" if es else f"{MONTHS_EN[m - 1]} {d}, {y}"


def minutes(body):
    return max(2, round(len(re.sub(r"<[^>]+>", " ", body).split()) / 200))


def load_all():
    """Devuelve los artículos ordenados del más nuevo al más antiguo."""
    posts = []
    for p in NEW:
        posts.append({
            "slug": p["slug"], "slug_es": p["slug_es"], "cat": p["cat"], "date": p["date"], "cover": p["cover"], "tags": p["tags"],
            "en": {**p["en"], "mins": minutes(p["en"]["body"])}, "es": {**p["es"], "mins": minutes(p["es"]["body"])},
            "src": p["src"], "author": None,
        })
    for f in sorted((ROOT / "content" / "posts").glob("blog__*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        sec = {s["cls"].split()[0]: s["html"] for s in d["sections"]}
        slug = d["path"].split("/")[-1]
        ld = json.loads(d["ld"][0])
        cat = re.search(r'post-category">([^<]+)', sec["post-hero"])[1].strip()
        body = re.search(r"<article[^>]*>(.*)</article>", sec["post-content"], re.S)[1]
        title = html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", sec["post-hero"], re.S)[1].strip())
        tags = re.findall(r'post-tag">([^<]+)', sec["post-tags"])
        cover = re.search(r'<img src="([^"]+)"', sec["post-cover"])[1].replace("&amp;", "&")
        cover = cover.replace("w=1200&h=630", "w=1600&h=900")
        posts.append({
            "slug": slug, "slug_es": slug, "cat": (cat, CAT_ES.get(cat.lower(), cat)), "date": ld["datePublished"][:10], "cover": cover,
            "tags": (tags, tags), "en": {"title": title, "desc": d["desc"], "body": body, "mins": minutes(body)}, "es": None,
            "src": [], "author": "Santiago Sosa",
        })
    posts.sort(key=lambda p: p["date"], reverse=True)
    # las notas nuevas del mismo día mantienen el orden en que se escribieron
    return posts


def key(cat):
    return re.sub(r"[^a-z]+", "-", html.unescape(cat).lower()).strip("-")


def url(p, es):
    return f"/es/blog/{p['slug_es']}/" if es and p["es"] else f"/blog/{p['slug']}/"


def card(p, es, cls="bl-card"):
    v = p["es"] if es and p["es"] else p["en"]
    note = f'<span class="bl-lang">EN</span>' if es and not p["es"] else ""
    cat = p["cat"][1 if es else 0]
    mins = f'{v["mins"]} min'
    return (f'<a class="{cls}" href="{url(p, es)}" data-cat="{key(p["cat"][0])}"><span class="bl-img"><img src="{p["cover"].replace("w=1600&h=900", "w=800&h=500")}" alt="" loading="lazy" decoding="async">{note}</span>'
            f'<span class="bl-body"><span class="bl-meta"><b>{cat}</b><i>{fdate(p["date"], es)}</i><i>{mins}</i></span>'
            f'<span class="bl-t">{v["title"]}</span><span class="bl-go">{"Leer artículo" if es and p["es"] else ("Leer artículo (en inglés)" if es else "Read article")} <em>→</em></span></span></a>')


def index_main(posts, es):
    T = (lambda en, sp: sp if es else en)
    first, rest = posts[0], posts[1:]
    v = first["es"] if es and first["es"] else first["en"]
    cats = []
    for p in rest:
        k = (key(p["cat"][0]), p["cat"][1 if es else 0])
        if k not in cats:
            cats.append(k)
    chips = f'<button type="button" class="on" data-f="all">{T("All", "Todos")}</button>' + "".join(f'<button type="button" data-f="{k}">{n}</button>' for k, n in cats)
    feat = (f'<a class="bl-feature" href="{url(first, es)}"><img src="{first["cover"]}" alt="" decoding="async"><span class="bl-fin">'
            f'<span class="bl-meta"><b>{T("Latest", "Lo último")}</b><i>{first["cat"][1 if es else 0]}</i><i>{fdate(first["date"], es)}</i><i>{v["mins"]} min</i></span>'
            f'<span class="bl-ft">{v["title"]}</span><span class="bl-fd">{v["desc"]}</span><span class="bl-go">{T("Read article", "Leer artículo")} <em>→</em></span></span></a>')
    grid = "".join(card(p, es) for p in rest)
    audit = "/es/auditoria-gratis/" if es else "/free-audit/"
    return f'''{fx.hero_section("es/blog" if es else "blog", T("The Experience Marketing Blog", "El blog de marketing experiencial"))}
<section class="inner light intro-x"><div class="wrap"><div class="eyebrow">{T("Insights &amp; strategy", "Ideas y estrategia")}</div><p>{T("Practical strategies for service businesses that want to grow smarter, not louder. Now with news on the AI tools that change how marketing gets made.", "Estrategias prácticas para negocios de servicio que quieren crecer de forma inteligente, no ruidosa. Ahora también con noticias de las herramientas de IA que cambian la forma de hacer marketing.")}</p></div></section>
<section class="bl-list light"><div class="wrap">
{feat}
<div class="bl-filters" role="group" aria-label="{T("Filter by topic", "Filtrar por tema")}">{chips}</div>
<div class="bl-grid">{grid}</div>
</div></section>
{news(es)}
<section class="bl-cta dark"><div class="wrap center"><h2>{T("Ready to see what your customers actually experience?", "¿Listo para ver lo que tus clientes realmente experimentan?")}</h2><p>{T("Get a free audit of your entire customer journey, delivered in 48 hours.", "Recibe una auditoría gratis de todo el recorrido de tu cliente, entregada en 48 horas.")}</p><a class="btn btn-a" href="{audit}">{T("Get my free audit", "Quiero mi auditoría gratis")} <i>→</i></a></div></section>'''


def news(es):
    T = (lambda en, sp: sp if es else en)
    return f'''<section class="bl-news light alt"><div class="wrap"><div class="bl-newsbox">
<div><div class="eyebrow">{T("Newsletter", "Boletín")}</div><h2>{T("One useful idea a week.", "Una idea útil por semana.")}</h2><p>{T("What is working right now in marketing and AI for service businesses. No theory, no fluff.", "Lo que está funcionando ahora en marketing e IA para negocios de servicios. Sin teoría y sin relleno.")}</p></div>
<form method="POST" name="{T("newsletter", "newsletter-es")}" data-netlify="true" netlify-honeypot="bot-field" action="/thank-you/"><input type="hidden" name="form-name" value="{T("newsletter", "newsletter-es")}"><p class="hp-wrap"><label>Don't fill this out: <input name="bot-field" class="hp" tabindex="-1" autocomplete="off"></label></p>
<div class="bl-input"><input type="email" name="email" required placeholder="{T("your@email.com", "tu@correo.com")}" aria-label="{T("Email", "Correo")}"><button type="submit">{T("Subscribe", "Suscribirme")}</button></div><small>{T("We respect your inbox. Unsubscribe anytime.", "Respetamos tu bandeja. Cancela cuando quieras.")}</small></form>
</div></div></section>'''


def post_main(p, posts, es):
    T = (lambda en, sp: sp if es else en)
    v = p["es"] if es and p["es"] else p["en"]
    cat = p["cat"][1 if es else 0]
    blog = "/es/blog/" if es else "/blog/"
    if p["author"]:
        who = (f'<img src="/images/santi-sosa-founder.webp" alt="{p["author"]}"><span><b>{p["author"]}</b><i>{T("Founder, All Digital Media", "Fundador, All Digital Media")}</i></span>')
        box = (f'<img src="/images/santi-sosa-founder.webp" alt="{p["author"]}"><div><b>{p["author"]}</b><p>{T("Founder of All Digital Media. 20 years building marketing systems for service businesses.", "Fundador de All Digital Media. 20 años construyendo sistemas de marketing para negocios de servicios.")}</p></div>')
    else:
        name = TEAM[1 if es else 0]
        who = f'<i class="bl-av">ADM</i><span><b>{name}</b><i>{T("Marketing and AI", "Marketing e IA")}</i></span>'
        box = f'<i class="bl-av">ADM</i><div><b>{name}</b><p>{T("We build marketing systems for service businesses and test new AI tools on real briefs before recommending them.", "Construimos sistemas de marketing para negocios de servicios y probamos las herramientas de IA nuevas con briefs reales antes de recomendarlas.")}</p></div>'
    body = v["body"]
    if p["src"]:
        body += sources(p["src"], es)
    tags = "".join(f"<span>{t}</span>" for t in p["tags"][1 if es else 0])
    related = [x for x in posts if x["slug"] != p["slug"]]
    related.sort(key=lambda x: (x["cat"][0] != p["cat"][0], 0))
    rel = "".join(card(x, es) for x in related[:3])
    audit = "/es/auditoria-gratis/" if es else "/free-audit/"
    return f'''<div class="bl-progress" aria-hidden="true"></div>
<section class="inner dark page-hero-x" style="--hero:url({p["cover"]})"><div class="wrap">{fx.mark_title("<h1>" + v["title"] + "</h1>")}</div></section>
<section class="inner light intro-x bl-pintro"><div class="wrap">
<nav class="bl-crumb" aria-label="breadcrumb"><a href="{blog}">Blog</a><span>/</span><a href="{blog}">{cat}</a></nav>
<div class="bl-meta"><b>{cat}</b><i>{fdate(p["date"], es)}</i><i>{v["mins"]} min {T("read", "de lectura")}</i></div>
<p class="bl-lede">{v["desc"]}</p>
<div class="bl-author">{who}</div>
</div></section>
<section class="bl-article light"><div class="wrap bl-grid2">
<aside class="bl-toc"><b>{T("On this page", "En esta página")}</b><nav aria-label="{T("Table of contents", "Contenido")}"></nav>
<div class="bl-share"><b>{T("Share", "Compartir")}</b><button type="button" data-copy>{T("Copy link", "Copiar enlace")}</button><a data-li href="#" target="_blank" rel="noopener">LinkedIn</a><a data-x href="#" target="_blank" rel="noopener">X</a></div></aside>
<article class="bl-prose">{body}<div class="bl-tags">{tags}</div><div class="bl-authorbox">{box}</div></article>
</div></section>
{news(es)}
<section class="bl-more light"><div class="wrap"><div class="bl-mh"><h2>{T("Keep reading", "Sigue leyendo")}</h2><a href="{blog}">{T("All articles", "Todos los artículos")} →</a></div><div class="bl-grid three">{rel}</div></div></section>
<section class="bl-cta dark"><div class="wrap center"><h2>{T("See what your customers actually experience.", "Mira lo que tus clientes realmente experimentan.")}</h2><p>{T("Free. No call required. Delivered in 48 hours.", "Gratis. Sin llamada obligatoria. Entregada en 48 horas.")}</p><a class="btn btn-a" href="{audit}">{T("Get my free audit", "Quiero mi auditoría gratis")} <i>→</i></a></div></section>'''


def ld_post(p, es):
    v = p["es"] if es and p["es"] else p["en"]
    path = f"es/blog/{p['slug_es']}" if es and p["es"] else f"blog/{p['slug']}"
    return json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": html.unescape(v["title"]), "description": v["desc"],
                       "author": {"@type": "Person" if p["author"] else "Organization", "name": p["author"] or "All Digital Media"},
                       "publisher": {"@type": "Organization", "name": "All Digital Media"}, "datePublished": p["date"], "dateModified": p["date"],
                       "image": p["cover"], "inLanguage": "es" if es and p["es"] else "en", "mainEntityOfPage": f"https://alldigitalmedia.com/{path}/"}, ensure_ascii=False)


def pages(PAIRS):
    """Lista de dicts d (con 'raw') para inner(); actualiza PAIRS con las parejas EN/ES."""
    posts = load_all()
    out = []
    for es in (False, True):
        out.append({"path": "es/blog" if es else "blog", "raw": index_main(posts, es), "ld": [],
                    "title": "Blog | All Digital Media" if not es else "Blog de marketing e IA | All Digital Media",
                    "desc": "Practical marketing and AI strategies for service businesses." if not es else "Estrategias prácticas de marketing e IA para negocios de servicios."})
    for p in posts:
        for es in (False, True):
            if es and not p["es"]:
                continue
            v = p["es"] if es else p["en"]
            path = f"es/blog/{p['slug_es']}" if es else f"blog/{p['slug']}"
            if p["es"]:
                PAIRS[path] = f"blog/{p['slug']}" if es else f"es/blog/{p['slug_es']}"
            out.append({"path": path, "raw": post_main(p, posts, es), "ld": [ld_post(p, es)],
                        "title": html.unescape(v["title"]) + " | All Digital Media", "desc": v["desc"]})
    return out
