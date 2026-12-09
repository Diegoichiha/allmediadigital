"""Mejoras de diseño para las páginas internas: clasifica las cuadrículas de tarjetas y arma el encabezado con fotografía."""
import html
import re
from html.parser import HTMLParser

VOID = {"img", "input", "br", "hr", "source", "meta", "link", "path", "circle", "rect", "line", "polyline", "col", "area", "base", "embed", "param", "track", "wbr"}

U = "https://images.unsplash.com/photo-{}?w=1800&h=1000&fit=crop&q=70&auto=format"
HERO = {
    "blog": "1499750310107-5fef28a66643", "es/blog": "1499750310107-5fef28a66643", "default": "1497366216548-37526070297c", "thank-you": "1522071820081-009f0129c71c",
    "es/manago-ai": "1553877522-43269d4ea984", "es/markethink-ecommerce": "1552664730-d307ca884978", "es/salesmanago": "1517048676732-d65bc937f952",
    "ai-solutions": "1677442136019-21780ecad995", "es/soluciones-ia": "1677442136019-21780ecad995",
    "experience-marketing": "1552664730-d307ca884978", "es/marketing-experiencial": "1552664730-d307ca884978",
    "our-work": "1558655146-d09347e92766", "es/nuestro-trabajo": "1558655146-d09347e92766",
    "free-audit": "1519389950473-47ba0277781c", "es/auditoria-gratis": "1519389950473-47ba0277781c",
    "contact": "1521791136064-7986c2920216", "es/contacto": "1521791136064-7986c2920216",
    "pricing": "1454165804606-c3d57bc86b40", "growth-partners": "1517048676732-d65bc937f952",
    "industries/legal": "1589829545856-d10d557cf95f", "industries/medical": "1576091160399-112ba8d25d1d",
    "marketing-for-personal-injury-lawyers": "1505664194779-8beaceb93744", "services/law-firm-marketing": "1450101499163-c8848c66ca85",
    "marketing-for-interior-designers": "1618221195710-dd6b41faaea6", "la-interior-designers-branding": "1586023492125-27b2c045efd7",
    "es/automatizacion-de-mercadeo": "1553877522-43269d4ea984",
}


class Node:
    def __init__(s, tag, attrs=None):
        s.tag, s.attrs, s.kids = tag, attrs or {}, []

    def cls(s):
        return s.attrs.get("class", "")

    def els(s):
        return [k for k in s.kids if isinstance(k, Node)]

    def text(s):
        return "".join(k if isinstance(k, str) else k.text() for k in s.kids)


class Tree(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.root = Node("root")
        s.stack = [s.root]

    def handle_starttag(s, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs})
        s.stack[-1].kids.append(n)
        if tag not in VOID:
            s.stack.append(n)

    def handle_startendtag(s, tag, attrs):
        s.stack[-1].kids.append(Node(tag, {k: (v if v is not None else "") for k, v in attrs}))

    def handle_endtag(s, tag):
        for i in range(len(s.stack) - 1, 0, -1):
            if s.stack[i].tag == tag:
                del s.stack[i:]
                break

    def handle_data(s, data):
        s.stack[-1].kids.append(data)


def render(n):
    if isinstance(n, str):
        return html.escape(n, quote=False)
    a = "".join(f' {k}="{html.escape(str(v), quote=True)}"' if v != "" else f" {k}" for k, v in n.attrs.items())
    if n.tag in VOID:
        return f"<{n.tag}{a}>"
    return f"<{n.tag}{a}>" + "".join(render(k) for k in n.kids) + f"</{n.tag}>"


def has(n, tag):
    return any(k.tag == tag or has(k, tag) for k in n.els())


def addcls(n, *names):
    n.attrs["class"] = (n.cls() + " " + " ".join(names)).strip()


def classify(grid):
    cards = [c for c in grid.els() if "g-card" in c.cls().split()]
    if len(cards) < 2:
        return
    texts = [" ".join(c.text().split()) for c in cards]
    if all(has(c, "img") for c in cards):
        addcls(grid, "g-media", *(["g-few"] if len(cards) <= 3 else []))
        return
    if all(re.match(r"^[<>+\-–$≈~]?\s?\d", t) and len(t) < 90 for t in texts):
        addcls(grid, "g-stats")
        return
    if any(re.search(r"price|pricing|tier", " ".join(x.cls() for x in [c, *walk(c)])) or re.search(r"\$[\d,]+\s*/?\s*(mo|month|mes)", t) for c, t in zip(cards, texts)):
        addcls(grid, "g-price")
        for c in cards:
            if re.search(r"featured|popular|recommended|highlight|default", c.cls()) or re.search(r"badge", " ".join(x.cls() for x in walk(c))):
                addcls(c, "g-hot")
        return
    avg = sum(len(t) for t in texts) / len(texts)
    if avg <= 48:
        addcls(grid, "g-list")
    else:
        addcls(grid, "g-cols", *(["g-many"] if len(cards) >= 5 else []))


def walk(n):
    for k in n.els():
        yield k
        yield from walk(k)


def visit(n, in_form=False):
    in_form = in_form or n.tag == "form"
    if "g-card" in n.cls().split() and (("g-grid" in n.cls().split()) or any("g-grid" in x.cls().split() for x in walk(n))):
        n.attrs["class"] = " ".join(c for c in n.cls().split() if c != "g-card")
    if "g-grid" in n.cls().split() and not in_form:
        classify(n)
    for k in n.els():
        visit(k, in_form)


def grids(section_html):
    t = Tree()
    t.feed(section_html)
    visit(t.root)
    return "".join(render(k) for k in t.root.kids)


def mark_title(section_html):
    """Resalta las dos últimas palabras del primer h1 (solo si es texto simple)."""
    def sub(m):
        words = m[2].split(" ")
        if len(words) < 4 or "<" in m[2]:
            return m[0]
        return f'{m[1]}{" ".join(words[:-2])} <mark class="g-hl">{" ".join(words[-2:])}</mark>{m[3]}'
    return re.sub(r"(<h1\b[^>]*>)([^<]*)(</h1>)", sub, section_html, count=1)


def hero_style(path):
    ph = HERO.get(path)
    return f' style="--hero:url({U.format(ph)})"' if ph else ""


def hero_section(path, h1):
    """Encabezado único de todas las internas: foto + solo el h1."""
    return f'<section class="inner dark page-hero-x"{hero_style(path)}><div class="wrap">{mark_title(f"<h1>{h1}</h1>")}</div></section>'
