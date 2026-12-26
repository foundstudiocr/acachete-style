import json, os, html, re, datetime
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, '..', 'sitio')
V = "2026122603"
DOM = "https://acachete-style.pages.dev"
NEG = "Acachete Style"
RAZON = "Importadora Acachete Style"
WA_NUM = "50686867580"
WA_TXT = "8686-7580"
IG = "https://www.instagram.com/acachete.style"
TT = "https://www.tiktok.com/@acachete.style"
ANIO = datetime.date.today().year

D = json.load(open(os.path.join(BASE, 'productos.json')))
PRODS = D['productos']
CATS = D['cats']
SUBS = D['subs']
CATN = dict(CATS)
e = html.escape


def col(n):
    return "₡" + f"{n:,}" if n else ""


def wa(msg):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUM}?text={quote(msg)}"


def write(rel, txt):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(txt)


ICON = {
    'menu': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/></svg>',
    'sol': '<svg class="i-sol" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 1 0 10 5 5 0 0 1 0-10Zm0-5h0a1 1 0 0 1 1 1v2a1 1 0 0 1-2 0V3a1 1 0 0 1 1-1Zm0 17a1 1 0 0 1 1 1v1a1 1 0 0 1-2 0v-1a1 1 0 0 1 1-1ZM3 11h2a1 1 0 0 1 0 2H3a1 1 0 0 1 0-2Zm16 0h2a1 1 0 0 1 0 2h-2a1 1 0 0 1 0-2ZM5.6 4.2l1.4 1.4a1 1 0 0 1-1.4 1.4L4.2 5.6a1 1 0 0 1 1.4-1.4Zm12.8 12.8 1.4 1.4a1 1 0 0 1-1.4 1.4l-1.4-1.4a1 1 0 0 1 1.4-1.4Zm1.4-12.8a1 1 0 0 1 0 1.4L18.4 7A1 1 0 0 1 17 5.6l1.4-1.4a1 1 0 0 1 1.4 0ZM7 17a1 1 0 0 1 0 1.4l-1.4 1.4a1 1 0 0 1-1.4-1.4L5.6 17A1 1 0 0 1 7 17Z"/></svg>',
    'luna': '<svg class="i-luna" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.7 14.6A8.5 8.5 0 0 1 9.4 3.3a.8.8 0 0 0-1-1A10 10 0 1 0 21.7 15.6a.8.8 0 0 0-1-1Z"/></svg>',
    'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.2.1-.1 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>',
    'ig': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10Zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4ZM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4ZM12 3.8c2.7 0 3 0 4 .1 2.7.1 4 1.4 4.1 4.1.1 1 .1 1.3.1 4s0 3-.1 4c-.1 2.7-1.4 4-4.1 4.1-1 .1-1.3.1-4 .1s-3 0-4-.1c-2.7-.1-4-1.4-4.1-4.1-.1-1-.1-1.3-.1-4s0-3 .1-4C4 5.3 5.3 4 8 3.9c1 0 1.3-.1 4-.1ZM12 2c-2.7 0-3.1 0-4.1.1C4.2 2.2 2.2 4.2 2.1 7.9 2 8.9 2 9.3 2 12s0 3.1.1 4.1c.1 3.7 2.1 5.7 5.8 5.8 1 .1 1.4.1 4.1.1s3.1 0 4.1-.1c3.7-.1 5.7-2.1 5.8-5.8.1-1 .1-1.4.1-4.1s0-3.1-.1-4.1c-.1-3.7-2.1-5.7-5.8-5.8C15.1 2 14.7 2 12 2Z"/></svg>',
    'tt': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 2h-3.3v13.4a2.9 2.9 0 1 1-2-2.8V9.2a6.2 6.2 0 1 0 5.3 6.2V8.6a7.8 7.8 0 0 0 4.4 1.4V6.7a4.5 4.5 0 0 1-4.4-4.7Z"/></svg>',
    'bolsa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 8V7a5 5 0 0 1 10 0v1h3l-1 13H5L4 8h3Zm2 0h6V7a3 3 0 0 0-6 0v1Zm-3 2 .8 9h10.4l.8-9H6Z"/></svg>',
    'buscar': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.5 3a7.5 7.5 0 0 1 6 12l4.7 4.7-1.4 1.4-4.7-4.7A7.5 7.5 0 1 1 10.5 3Zm0 2a5.5 5.5 0 1 0 0 11 5.5 5.5 0 0 0 0-11Z"/></svg>',
}

NAV = [("/catalogo/", "Catálogo"), ("/#mayoreo", "Mayoreo"), ("/#envios", "Envíos"), ("/#visita", "Visítanos")]
LEGALES = [("privacidad", "Política de privacidad"), ("terminos", "Términos y condiciones"),
           ("tratamiento-de-datos", "Tratamiento de datos"), ("cookies", "Política de cookies"),
           ("copyright-e-imagenes", "Copyright e imágenes"), ("uso-de-ia", "Uso de IA")]

LD = {
    "@context": "https://schema.org", "@type": "JewelryStore", "name": NEG, "legalName": RAZON,
    "url": DOM + "/", "image": DOM + "/assets/logo.png", "logo": DOM + "/assets/logo.png",
    "telephone": "+506 8686 7580", "priceRange": "₡₡",
    "address": {"@type": "PostalAddress", "addressLocality": "Alajuelita", "addressRegion": "San José", "addressCountry": "CR"},
    "areaServed": {"@type": "Country", "name": "Costa Rica"},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                   "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                   "opens": "09:00", "closes": "18:00"}],
    "sameAs": [IG, TT],
}


def head(title, desc, path, extra=""):
    return f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{DOM}{path}">
<meta name="theme-color" content="#111111">\n<meta name="color-scheme" content="light dark">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_CR">
<meta property="og:site_name" content="{NEG}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{DOM}{path}">
<meta property="og:image" content="{DOM}/assets/og.jpg">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/f/barlow-condensed-latin-800-italic.woff2" as="font" type="font/woff2" crossorigin>
<script src="/tema.js?v={V}"></script>\n<link rel="stylesheet" href="/styles.css?v={V}">
{extra}</head>
"""


def header(activo=""):
    links = "".join(f'<li><a href="{h}"{" aria-current=page" if h == activo else ""}>{t}</a></li>' for h, t in NAV)
    cats = "".join(f'<li><a href="/catalogo/#{c}">{e(n)}</a></li>' for c, n in CATS)
    return f"""<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="barra">
  <div class="barra-in">
    <div class="barra-izq">
      <button class="ico" type="button" data-abrir-menu aria-label="Abrir menú" aria-controls="menu" aria-expanded="false">{ICON['menu']}</button>
      <button class="ico" type="button" data-abrir-busca aria-label="Buscar en el catálogo" aria-controls="busca" aria-expanded="false">{ICON['buscar']}</button>
    </div>
    <a class="marca" href="/" aria-label="{NEG}, inicio"><img src="/assets/logo.webp" width="44" height="44" alt=""><span class="marca-t"><span>Acachete<b>Style</b></span><small>Importadora · Costa Rica</small></span></a>
    <div class="barra-der">
      <button class="tema" type="button" data-tema-btn aria-label="Cambiar a modo oscuro"><span class="tema-ico" aria-hidden="true">{ICON['sol']}{ICON['luna']}</span><span class="tema-t" data-tema-t>Oscuro</span></button>
      <button class="ico carrito" type="button" data-abrir-lista aria-label="Ver mi pedido">{ICON['bolsa']}<b class="cuenta" data-cuenta hidden>0</b></button>
    </div>
  </div>
  <form class="busca" id="busca" action="/catalogo/" method="get" role="search" hidden>
    <label class="vh" for="busca-q">Buscar en el catálogo</label>
    <input id="busca-q" name="q" type="search" placeholder="Busca anillos, cadenas, gorras, una marca o un código…" autocomplete="off" maxlength="60">
    <button type="submit" class="busca-ir">Buscar</button>
  </form>
</header>
<div class="menu-lat" id="menu" hidden>
  <div class="menu-fondo" data-cerrar-menu></div>
  <nav class="menu-panel" aria-label="Principal">
    <header><span class="marca-t"><span>Acachete<b>Style</b></span></span><button type="button" class="x" data-cerrar-menu aria-label="Cerrar menú">×</button></header>
    <ul class="menu-links">{links}</ul>
    <h2>Catálogo</h2>
    <ul class="menu-cats">{cats}</ul>
    <a class="btn btn-wa" href="{wa('Hola, vengo del sitio web de Acachete Style.')}" rel="noopener" target="_blank">{ICON['wa']} WhatsApp {WA_TXT}</a>
  </nav>
</div>
<main id="contenido">
"""


def footer():
    cats = "".join(f'<li><a href="/catalogo/#{c}">{e(n)}</a></li>' for c, n in CATS)
    leg = "".join(f'<li><a href="/{f}">{t}</a></li>' for f, t in LEGALES)
    return f"""</main>
<footer class="pie">
  <div class="pie-in">
    <div class="pie-marca">
      <img src="/assets/logo.webp" width="88" height="88" alt="Logo de {NEG}" loading="lazy">
      <p>Importadora de joyería de oro laminado, gorras y ropa. Venta al por mayor y al detalle desde Alajuelita, San José, con envíos a todo Costa Rica.</p>
      <p class="redes"><a href="{IG}" rel="noopener" target="_blank" aria-label="Instagram">{ICON['ig']}</a><a href="{TT}" rel="noopener" target="_blank" aria-label="TikTok">{ICON['tt']}</a><a href="{wa('Hola, vengo del sitio web de Acachete Style.')}" rel="noopener" target="_blank" aria-label="WhatsApp">{ICON['wa']}</a></p>
    </div>
    <div><h2>Catálogo</h2><ul>{cats}</ul></div>
    <div><h2>Ayuda</h2><ul><li><a href="/#comprar">Cómo comprar</a></li><li><a href="/#mayoreo">Precio mayorista</a></li><li><a href="/#emprendedores">Emprendedores</a></li><li><a href="/#envios">Envíos y entregas</a></li><li><a href="/#garantia">Garantía</a></li></ul></div>
    <div><h2>Contacto</h2><ul><li><a href="{wa('Hola, vengo del sitio web de Acachete Style.')}" rel="noopener" target="_blank">WhatsApp {WA_TXT}</a></li><li>Lunes a sábado, 9:00 a. m. a 6:00 p. m.</li><li>Domingo cerrado</li><li>Alajuelita, San José · tienda con cita previa</li></ul></div>
    <div><h2>Legal</h2><ul>{leg}</ul></div>
  </div>
  <div class="pie-fin">
    <p>© {ANIO} {RAZON}. Pagos por SINPE Móvil y transferencia.</p>
    <p class="credito">Tecnología desarrollada por <a href="https://foundstudiocr.com" rel="noopener">Found Studio</a></p>
  </div>
</footer>
{lista_html()}
<script src="/main.js?v={V}" defer></script>
</body>
</html>
"""


def lista_html():
    return f"""<div class="lista" id="lista" hidden>
  <div class="lista-fondo" data-cerrar-lista></div>
  <section class="lista-panel" role="dialog" aria-modal="true" aria-labelledby="lista-t">
    <header><h2 id="lista-t">Tu pedido</h2><button type="button" class="x" data-cerrar-lista aria-label="Cerrar">×</button></header>
    <p class="lista-vacia" data-vacia>Todavía no has agregado productos. Busca en el <a href="/catalogo/">catálogo</a> y toca «Agregar».</p>
    <ol class="lista-items" data-items></ol>
    <div class="lista-pie" data-pie hidden>
      <div class="modo-sel modo-lista" role="group" aria-label="Tipo de precio del pedido"><button type="button" data-modo-btn="det" aria-pressed="true">Al detalle</button><button type="button" data-modo-btn="may" aria-pressed="false">Al por mayor</button></div>
      <p class="modo" data-modo></p>
      <p class="total"><span>Total estimado</span><b data-total></b></p>
      <label class="campo">Tu nombre <input type="text" data-nombre autocomplete="name" maxlength="60"></label>
      <label class="campo">Entrega <select data-entrega>
        <option>Correos de Costa Rica (₡3,000, prepago)</option>
        <option>Mensajería privada (zonas seleccionadas, pago contra entrega)</option>
        <option>Encomienda (zonas seleccionadas, ₡2,000, prepago)</option>
        <option>Uber (prepago, según la app)</option>
        <option>Entrega en el Parque Central de San José (gratis)</option>
        <option>Retiro en la tienda con cita previa</option>
      </select></label>
      <a class="btn btn-wa" data-enviar href="https://wa.me/{WA_NUM}" rel="noopener" target="_blank">{ICON['wa']} Enviar pedido por WhatsApp</a>
      <p class="nota">El pedido se confirma por WhatsApp: ahí te confirmamos existencias, el total y el envío. Este sitio no cobra ni guarda tus datos (<a href="/tratamiento-de-datos">cómo funciona</a>).</p>
      <button type="button" class="vaciar" data-vaciar>Vaciar pedido</button>
    </div>
  </section>
</div>
<dialog class="visor" id="visor"><img alt="" data-visor-img width="1100" height="1467"><button type="button" class="x" data-cerrar-visor aria-label="Cerrar">×</button></dialog>
"""


def card(p):
    det = []
    if p['medida']:
        det.append(e(p['medida']))
    if p['tallas']:
        det.append("Talla" + ("s " if len(p['tallas']) > 1 else " ") + " · ".join(e(t) for t in p['tallas']))
    nota = ''
    if p['sub'] == 'cadenas':
        nota = '<p class="p-nota">Detalle incluye dije · mayorista sin dije</p>'
    sel = ''
    if len(p['tallas']) > 1:
        ops = "".join(f'<option>{e(t)}</option>' for t in p['tallas'])
        sel = f'<label class="p-talla"><span class="vh">Talla</span><select data-talla><option value="">Talla</option>{ops}</select></label>'
    tall = ",".join(p['tallas'])
    nombre_alt = f"{p['nombre']}" + (f", {p['medida']}" if p['medida'] else "")
    busca = f"{p['ref']} {p['nombre']} {p['subn']} {p['medida'] or ''} {' '.join('talla ' + t for t in p['tallas'])}".lower()
    return f"""<article class="p" id="{p['ref']}" data-c="{p['cat']}" data-s="{p['sub']}" data-q="{e(busca)}" data-ref="{p['ref']}" data-n="{e(p['nombre'] + (' ' + p['medida'] if p['medida'] else ''))}" data-may="{p['may']}" data-det="{p['det']}" data-t="{e(tall)}">
<button class="p-foto" type="button" data-g="/assets/p/{p['id']}-g.webp" aria-label="Ampliar foto de {e(nombre_alt)}"><img src="/assets/p/{p['id']}.webp" width="600" height="800" loading="lazy" decoding="async" alt="{e(nombre_alt)}, {e(p['subn'].lower())} de {NEG}"></button>
<div class="p-info"><p class="p-ref">{p['ref']}</p><h3>{e(p['nombre'])}</h3>{'<p class="p-det">' + ' · '.join(det) + '</p>' if det else ''}
<dl class="p-precios"><div><dt>Detalle</dt><dd>{col(p['det'])}</dd></div><div><dt>Mayorista</dt><dd>{col(p['may'])}</dd></div></dl>{nota}
<div class="p-acc">{sel}<div class="cant p-cant"><button type="button" data-menos aria-label="Una menos">−</button><input type="number" inputmode="numeric" min="1" max="999" value="1" data-q aria-label="Cantidad de {e(p['nombre'])}"><button type="button" data-mas aria-label="Una más">+</button></div><button class="agregar" type="button" data-agregar>Agregar</button></div></div>
</article>"""


def foto_recorte(pid, nombre, y0=.36, y1=.96):
    src = os.path.join(OUT, 'assets', 'p', pid + '-g.webp')
    dst = os.path.join(OUT, 'assets', 'h', nombre + '.webp')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = Image.open(src).convert('RGB')
    w, h = im.size
    c = im.crop((0, int(h * y0), w, int(h * y1)))
    c.save(dst, quality=80)
    return f"/assets/h/{nombre}.webp", c.size


def portada_cat(cat):
    pref = {'joyeria': 'cadenas', 'premium': 'cadenas-premium', 'accesorios': 'gorras', 'ropa': 'camisas', 'perfumeria': 'body-spray'}
    ps = [p for p in PRODS if p['sub'] == pref[cat]] or [p for p in PRODS if p['cat'] == cat]
    if not ps:
        return None
    p = ps[min(len(ps) - 1, 3)]
    y0 = {'accesorios': .30, 'premium': .30, 'joyeria': .30, 'ropa': .24, 'perfumeria': .33}[cat]
    y1 = .95 if cat != 'premium' else .9
    if p['sub'] in ('dijes', 'dijes-premium'):
        y0, y1 = .05, .66
    return foto_recorte(p['id'], 'cat-' + cat, y0, y1)


def pagina_inicio():
    cuenta = {c: sum(1 for p in PRODS if p['cat'] == c) for c, _ in CATS}
    tiles = []
    for c, n in CATS:
        if not cuenta[c]:
            continue
        r = portada_cat(c)
        img = f'<img src="{r[0]}" width="{r[1][0]}" height="{r[1][1]}" loading="lazy" alt="">' if r else ''
        tiles.append(f'<a class="cat" href="/catalogo/#{c}">{img}<span class="cat-t">{e(n)}</span><span class="cat-n">{cuenta[c]} productos</span></a>')
    sub_ej = {}
    for p in PRODS:
        sub_ej.setdefault(p['sub'], p)
    total = len(PRODS)
    hero = [p for p in PRODS if p['sub'] == 'cadenas'][:1] + [p for p in PRODS if p['sub'] == 'gorras'][5:6] + [p for p in PRODS if p['sub'] == 'anillos'][10:11]
    fotos = []
    for i, p in enumerate(hero):
        y0 = .30
        src, sz = foto_recorte(p['id'], f'hero-{i}', y0, .97)
        fotos.append(f'<img src="{src}" width="{sz[0]}" height="{sz[1]}" alt="{e(p["nombre"])} de {NEG}"{"" if i == 0 else " loading=lazy"}>')
    ld = json.dumps(LD, ensure_ascii=False)
    faq = [
        ("¿Puedo comprar una sola pieza?", "Sí. Al detalle puedes llevar una sola pieza al precio de detalle que ves en cada producto."),
        ("¿Desde cuántas unidades aplica el precio mayorista?", "La primera compra al por mayor es desde 12 unidades, y puedes combinar productos como prefieras. Después, la compra mínima es de 3 unidades, manteniendo al menos una compra al mes."),
        ("¿Hacen envíos a todo el país?", "Sí. Enviamos por Correos de Costa Rica a todo el país (₡3,000, prepago). También hay mensajería privada, encomiendas y Uber en algunas zonas, y entrega gratis en el Parque Central de San José."),
        ("¿Cómo pago?", "Por SINPE Móvil o transferencia. En las entregas por mensajería privada se paga contra entrega."),
        ("¿Puedo visitar la tienda?", "Sí, en Alajuelita, San José, con cita previa. Escríbenos por WhatsApp para coordinar. Hay parqueo para cualquier tipo de vehículo."),
        ("¿La joyería tiene garantía?", "Sí: 15 días hábiles por defectos de fabricación. La pérdida de color no tiene garantía, y no hay devoluciones ni cambios."),
    ]
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    t = head("Acachete Style | Joyería de oro laminado y gorras al por mayor en Costa Rica",
             f"Importadora en Alajuelita, San José: joyería de oro laminado, gorras, relojes y ropa deportiva al por mayor (desde 12 unidades) y al detalle. Catálogo con precios y envíos a todo Costa Rica.",
             "/", f'<script type="application/ld+json">{ld}</script>\n<script type="application/ld+json">{faq_ld}</script>\n')
    t += header()
    t += f"""<section class="hero">
  <div class="hero-txt">
    <p class="sobre">Importadora · Alajuelita, San José</p>
    <h1>Joyería, gorras y ropa <em>al por mayor</em> y al detalle</h1>
    <p class="lead">Oro laminado, gorras, relojes, lentes y camisas deportivas. Revisa el catálogo con los precios de detalle y de mayorista, arma tu pedido y envíalo por WhatsApp. Enviamos a todo Costa Rica.</p>
    <div class="acciones"><a class="btn" href="/catalogo/">Ver catálogo ({total} productos)</a><a class="btn btn-sec" href="{wa('Hola, vengo del sitio web de Acachete Style y quiero hacer una consulta.')}" rel="noopener" target="_blank">{ICON['wa']} Escribir por WhatsApp</a></div>
  </div>
  <div class="hero-fotos">{''.join(fotos)}</div>
</section>

<section class="franja" aria-label="Datos rápidos">
  <p><b>Mayoreo</b> desde 12 unidades surtidas</p>
  <p><b>Envíos</b> a todo el país por Correos</p>
  <p><b>Lun a sáb</b> 9:00 a. m. a 6:00 p. m.</p>
</section>

<section class="sec" id="categorias">
  <div class="sec-cab"><h2>Qué encuentras</h2><a class="mas" href="/catalogo/">Todo el catálogo →</a></div>
  <div class="cats">{''.join(tiles)}</div>
</section>

<section class="sec sec-negra" id="comprar">
  <h2>Cómo hacer tu pedido</h2>
  <ol class="pasos">
    <li><b>Elige</b> en el catálogo. Cada producto tiene su código, el precio al detalle y el precio mayorista.</li>
    <li><b>Agrega</b> lo que quieres llevar, con la talla o la medida. El pedido se va sumando solo.</li>
    <li><b>Envíalo</b> por WhatsApp. Te confirmamos existencias, total y envío, y pagas por SINPE Móvil o transferencia.</li>
  </ol>
</section>

<section class="sec dos" id="mayoreo">
  <div>
    <h2>Precio mayorista</h2>
    <p>Si compras <b>12 unidades o más</b>, se te cobra el precio mayorista de cada producto. Las 12 unidades pueden ser surtidas: anillos, cadenas, gorras o lo que prefieras.</p>
    <p>Para compras grandes manejamos precio de <b>gran mayor</b>. Escríbenos con la cantidad y te cotizamos.</p>
    <p class="aviso">En las cadenas, el precio al detalle incluye el dije y el precio mayorista no.</p>
  </div>
  <div id="emprendedores" class="caja">
    <h3>Para emprendedores</h3>
    <ul class="marcas">
      <li>Primera compra mínima de 12 unidades.</li>
      <li>Después, compra mínima de 3 unidades, con al menos una compra al mes para mantener el beneficio.</li>
      <li>Envío gratis por Correos de Costa Rica en compras de joyería desde ₡50,000.</li>
      <li>Regalía en compras de joyería desde ₡70,000.</li>
      <li>La joyería incluye su propio empaque.</li>
      <li>Grupo de emprendedores con ideas de contenido y apoyo para vender.</li>
      <li>Catálogo adicional sin precios, listo para compartir con tus clientes.</li>
    </ul>
    <a class="btn" href="{wa('Hola, quiero información para emprendedores de Acachete Style.')}" rel="noopener" target="_blank">{ICON['wa']} Quiero emprender</a>
  </div>
</section>

<section class="sec" id="envios">
  <h2>Envíos y entregas</h2>
  <div class="tabla-env" role="table" aria-label="Formas de entrega">
    <div role="row" class="th"><span role="columnheader">Forma</span><span role="columnheader">Cobertura</span><span role="columnheader">Costo</span><span role="columnheader">Pago</span></div>
    <div role="row"><span role="cell"><b>Correos de Costa Rica</b></span><span role="cell">Todo el país</span><span role="cell">₡3,000</span><span role="cell">Prepago</span></div>
    <div role="row"><span role="cell"><b>Mensajería privada</b></span><span role="cell">Zonas seleccionadas</span><span role="cell">Costo adicional</span><span role="cell">Contra entrega</span></div>
    <div role="row"><span role="cell"><b>Encomienda</b></span><span role="cell">Zonas seleccionadas</span><span role="cell">₡2,000</span><span role="cell">Prepago</span></div>
    <div role="row"><span role="cell"><b>Uber</b></span><span role="cell">Según la app</span><span role="cell">Precio de la app</span><span role="cell">Prepago</span></div>
    <div role="row"><span role="cell"><b>Entrega personal</b></span><span role="cell">Parque Central de San José</span><span role="cell">Gratis</span><span role="cell">Se coordina</span></div>
  </div>
  <p class="nota">Pregúntanos por WhatsApp si tu zona tiene mensajería privada o encomienda.</p>
</section>

<section class="sec dos" id="garantia">
  <div>
    <h2>Garantía</h2>
    <ol class="nums">
      <li><b>15 días hábiles</b> de garantía por defectos de fabricación.</li>
      <li>La <b>pérdida de color</b> no tiene garantía.</li>
      <li><b>No hay devoluciones ni cambios.</b> Revisa bien talla y medida antes de pedir; si tienes duda, pregúntanos.</li>
    </ol>
  </div>
  <div id="visita" class="caja caja-roja">
    <h2>Visita la tienda</h2>
    <p>Estamos en <b>Alajuelita, San José</b>, en una zona de fácil acceso. Atendemos <b>con cita previa</b> para darte asesoría personalizada, y hay parqueo para cualquier tipo de vehículo.</p>
    <p class="horario"><span>Lunes a sábado</span><b>9:00 a. m. a 6:00 p. m.</b><span>Domingo</span><b>Cerrado</b></p>
    <a class="btn btn-blanco" href="{wa('Hola, quiero agendar una cita para visitar la tienda de Acachete Style.')}" rel="noopener" target="_blank">{ICON['wa']} Agendar cita</a>
  </div>
</section>

<section class="sec" id="preguntas">
  <h2>Preguntas frecuentes</h2>
  <div class="faq">{faq_html}</div>
</section>
"""
    t += footer()
    write('index.html', t)


def pagina_catalogo():
    tabs = '<button type="button" class="tab" data-cat="" aria-pressed="true">Todo</button>' + "".join(
        f'<button type="button" class="tab" data-cat="{c}" aria-pressed="false">{e(n)}</button>' for c, n in CATS if any(p['cat'] == c for p in PRODS))
    chips = "".join(f'<button type="button" class="chip" data-sub="{s}" data-de="{c}" aria-pressed="false" hidden>{e(n)}</button>'
                    for c, s, n in SUBS if any(p['sub'] == s for p in PRODS))
    orden_t = ['XS', 'S', 'M', 'L', 'XL', 'XXL']
    ts = sorted({t for p in PRODS for t in p['tallas']}, key=lambda t: (t not in orden_t and not t.isdigit(), orden_t.index(t) if t in orden_t else (int(t) if t.isdigit() else 0), t))
    tallas_ops = "".join(f'<option>{e(t)}</option>' for t in ts)
    secs = []
    for c, n in CATS:
        ps = [p for p in PRODS if p['cat'] == c]
        if not ps:
            continue
        secs.append(f'<section class="grupo" id="{c}" data-grupo="{c}"><h2>{e(n)} <span>{len(ps)}</span></h2><div class="grilla">' + "".join(card(p) for p in ps) + '</div></section>')
    t = head("Catálogo con precios | Acachete Style, joyería y gorras al por mayor",
             f"Catálogo de {NEG}: {len(PRODS)} productos con precio al detalle y mayorista. Anillos, cadenas, aretes, dijes y esclavas de oro laminado, gorras, relojes, lentes y ropa deportiva. Pedidos por WhatsApp.",
             "/catalogo/")
    t += header("/catalogo/")
    t += f"""<div class="cat-cab">
  <h1>Catálogo</h1>
  <p>Precio al detalle por pieza y precio mayorista desde 12 unidades surtidas. Toca una foto para verla grande.</p>
</div>
<div class="filtros" id="filtros">
  <div class="filtros-in">
    <label class="buscar">{ICON['buscar']}<span class="vh">Buscar</span><input type="search" placeholder="Buscar: cubana, Nike, talla 9, AN-012…" data-buscar autocomplete="off"></label>
    <div class="tabs" role="group" aria-label="Categorías">{tabs}</div>
    <div class="chips" role="group" aria-label="Tipo de producto">{chips}</div>
    <div class="fila-op">
      <div class="modo-sel" role="group" aria-label="Tipo de precio"><button type="button" data-modo-btn="det" aria-pressed="true">Al detalle</button><button type="button" data-modo-btn="may" aria-pressed="false">Al por mayor</button></div>
      <label class="op">Talla <select data-filtro-talla><option value="">Todas</option>{tallas_ops}</select></label>
      <label class="op">Ordenar <select data-orden><option value="">Recomendado</option><option value="asc">Precio: menor a mayor</option><option value="desc">Precio: mayor a menor</option><option value="az">Nombre A–Z</option></select></label>
    </div>
  </div>
</div>
<p class="resultado" data-resultado aria-live="polite"></p>
{''.join(secs)}
<p class="sin" data-sin hidden><span data-sin-otros hidden>En esta categoría no hay resultados. <button type="button" class="link" data-buscar-todo>Buscar en todo el catálogo</button>.<br></span>No encontramos productos con esa búsqueda. Prueba con otra palabra o <a href="{wa('Hola, busco un producto que no encontré en el catálogo.')}" rel="noopener" target="_blank">pregúntanos por WhatsApp</a>.</p>
"""
    t += footer()
    write('catalogo/index.html', t)


def legales():
    from legal import LEGAL
    for f, titulo in LEGALES:
        t = head(f"{titulo} | {NEG}", f"{titulo} del sitio web de {NEG}.", "/" + f)
        t += header()
        t += f'<article class="legal"><h1>{titulo}</h1>{LEGAL[f]}<p class="nota">Última actualización: diciembre de 2026.</p></article>'
        t += footer()
        write(f + '.html', t)
    t = head(f"Página no encontrada | {NEG}", "La página que buscas no existe.", "/404")
    t += header() + f'<article class="legal"><h1>Esta página no existe</h1><p>Puede que el enlace esté mal escrito o que el producto ya no esté en el catálogo.</p><p><a class="btn" href="/catalogo/">Ir al catálogo</a></p></article>' + footer()
    write('404.html', t)


def og():
    lg = Image.open(os.path.join(OUT, 'assets', 'logo.png')).convert('RGBA').resize((420, 420))
    im = Image.new('RGB', (1200, 630), (17, 17, 17))
    ps = [p for p in PRODS if p['sub'] in ('cadenas', 'gorras', 'anillos')]
    xs = [600, 800, 1000]
    for i, p in enumerate([ps[0], [x for x in ps if x['sub'] == 'gorras'][3], [x for x in ps if x['sub'] == 'anillos'][4]]):
        f = Image.open(os.path.join(OUT, 'assets', 'p', p['id'] + '-g.webp')).convert('RGB')
        w, h = f.size
        f = f.crop((0, int(h * .35), w, h)).resize((200, int(200 * (h * .65) / w)))
        im.paste(f.crop((0, 0, 200, 630)), (xs[i], 0))
    im.paste(lg, (100, 105), lg)
    im.save(os.path.join(OUT, 'assets', 'og.jpg'), quality=85)


def extras():
    urls = ['/', '/catalogo/'] + ['/' + f for f, _ in LEGALES]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{DOM}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write('robots.txt', f"User-agent: *\nAllow: /\n\nSitemap: {DOM}/sitemap.xml\n")
    csp = ("default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; script-src 'self' https://static.cloudflareinsights.com; "
           "connect-src 'self' https://cloudflareinsights.com; frame-ancestors 'none'; base-uri 'self'; object-src 'none'; form-action 'none'")
    write('_headers', f"""/*
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: geolocation=(), microphone=(), camera=(), payment=()
  Content-Security-Policy: {csp}

/assets/*
  Cache-Control: public, max-age=31536000, immutable
""")


pagina_inicio()
pagina_catalogo()
legales()
og()
extras()
print('ok', len(PRODS), 'productos')
