"""Arma productos.json a partir del OCR revisado, los grupos de fotos repetidas y las carpetas."""
import json, re, os
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(BASE, '..', '_scripts')
P = os.path.join(BASE, '..', 'sitio', 'assets', 'p')

raw = json.load(open(os.path.join(S, 'datos_raw.json')))
try:
    manual = json.load(open(os.path.join(S, 'manual.json')))
except FileNotFoundError:
    manual = {}
grupos = json.load(open('/tmp/grupos.json')) if os.path.exists('/tmp/grupos.json') else json.load(open(os.path.join(S, 'grupos.json')))
todos = json.load(open('/tmp/todos.json')) if os.path.exists('/tmp/todos.json') else json.load(open(os.path.join(S, 'todos.json')))
size = {x['rel'].split('/', 1)[1]: x['size'] for x in todos}

# categoria, sub (slug, nombre, prefijo de referencia)
MAPA = {
    'Joyeria Oro Laminado/Anillos': ('joyeria', 'anillos', 'Anillos', 'AN'),
    'Joyeria Oro Laminado/Aretes': ('joyeria', 'aretes', 'Aretes', 'AR'),
    'Joyeria Oro Laminado/Cadenas': ('joyeria', 'cadenas', 'Cadenas', 'CA'),
    'Joyeria Oro Laminado/Dije': ('joyeria', 'dijes', 'Dijes', 'DI'),
    'Joyeria Oro Laminado/Esclavas': ('joyeria', 'esclavas', 'Esclavas', 'ES'),
    'Joyeria Oro Laminado/Rosarios': ('joyeria', 'rosarios', 'Rosarios', 'RO'),
    'Joyeria Oro Laminado/Tobilleras': ('joyeria', 'tobilleras', 'Tobilleras', 'TO'),
    'Joyeria Oro Laminado Premium/Anillos Premium': ('premium', 'anillos-premium', 'Anillos', 'PAN'),
    'Joyeria Oro Laminado Premium/Cadenas Premium': ('premium', 'cadenas-premium', 'Cadenas', 'PCA'),
    'Joyeria Oro Laminado Premium/Dijes Premium': ('premium', 'dijes-premium', 'Dijes', 'PDI'),
    'Joyeria Oro Laminado Premium/Esclavas Premium': ('premium', 'esclavas-premium', 'Esclavas', 'PES'),
    'Accesorios/Gorras': ('accesorios', 'gorras', 'Gorras', 'GO'),
    'Accesorios/Gorras Premium': ('accesorios', 'gorras-premium', 'Gorras premium', 'GP'),
    'Accesorios/Bolsos': ('accesorios', 'bolsos', 'Bolsos', 'BO'),
    'Accesorios/Lentes': ('accesorios', 'lentes', 'Lentes', 'LE'),
    'Accesorios/Relojeria': ('accesorios', 'relojes', 'Relojes', 'RE'),
    'Perfumeria y Fragancias/Body Spray': ('perfumeria', 'body-spray', 'Body spray', 'BS'),
    'Perfumeria y Fragancias/Perfume': ('perfumeria', 'perfumes', 'Perfumes', 'PE'),
    'Ropa/Camisas Deportivas': ('ropa', 'camisas', 'Camisas deportivas', 'CM'),
    'Ropa/Shorts Deportivo': ('ropa', 'shorts', 'Shorts deportivos', 'SH'),
    'Ropa/Suetas': ('ropa', 'suetas', 'Suetas', 'SU'),
}
CATS = [
    ('joyeria', 'Joyería de oro laminado'),
    ('premium', 'Joyería premium'),
    ('accesorios', 'Gorras y accesorios'),
    ('ropa', 'Ropa deportiva'),
    ('perfumeria', 'Perfumería'),
]

ARREGLOS = [
    (r'\s*\(\d+\)', ''), (r'\(1\)', ''), (r'BalmainGorra Balmain', 'Balmain'),
    (r'Versacce', 'Versace'), (r'Phillipe', 'Philippe'), (r'Rapunzell', 'Rapunzel'),
    (r'Cleopatrea', 'Cleopatra'), (r'LLave', 'Llave'), (r'Piedreria', 'Pedrería'),
    (r'\bCorazon\b', 'Corazón'), (r'\bDolar\b', 'Dólar'), (r'\bLeon\b', 'León'),
    (r'\bJesus\b', 'Jesús'), (r'\bAvion\b', 'Avión'), (r'\bBuho\b', 'Búho'),
    (r'\bAguila\b', 'Águila'), (r'\bOracion\b', 'Oración'), (r'\bJazmin\b', 'Jazmín'),
    (r'\bDelfin\b', 'Delfín'), (r'\bMonaco\b', 'Mónaco'), (r'\bAngel\b', 'Ángel'),
    (r'\bAjustable\b', 'ajustable'), (r'AJUSTABLE', 'ajustable'), (r'\bNiña\b', 'Niña'),
    (r'\s+', ' '),
]


def limpiar(n):
    for a, b in ARREGLOS:
        n = re.sub(a, b, n)
    return n.strip()


def dh(p):
    im = Image.open(p).convert('L').resize((17, 16))
    a = list(im.getdata())
    return sum(1 << i for i in range(256) if a[(i // 16) * 17 + i % 16] > a[(i // 16) * 17 + i % 16 + 1])


def talla_de(rel):
    m = re.search(r'/Talla ([^/]+)/', rel)
    if not m:
        return None
    t = m.group(1).replace('#', '').strip()
    return 'Ajustable' if t.lower().startswith('ajust') else t


ORDEN_T = ['XS', 'S', 'M', 'L', 'XL', 'XXL', '2XL', '3XL']


def orden_talla(t):
    if t in ORDEN_T:
        return (1, ORDEN_T.index(t), '')
    if t.isdigit():
        return (0, int(t), '')
    return (2, 0, t)


prods = []
for k, v in raw.items():
    if '1.1' in k:
        continue
    partes = k.split('/')
    clave = '/'.join(partes[:2])
    if clave not in MAPA:
        continue
    cat, sub, subn, pre = MAPA[clave]
    rels = grupos.get(str(size.get(k)), ['x/' + k])
    tallas = sorted({t for t in (talla_de('/' + r.split('/', 1)[1]) for r in rels) if t}, key=orden_talla)
    if k in manual:
        may, det = manual[k]; ok = True
    else:
        may, det = v.get('may2'), v.get('det2'); ok = False
    nombre = limpiar(os.path.splitext(partes[-1])[0])
    if sub == 'cadenas' and not nombre.lower().startswith('cadena'): nombre = 'Cadena ' + nombre
    medida = None
    mm = re.search(r'(\d+(?:\.\d+)?)\s*mm', nombre, re.I)
    cm = re.search(r'(\d+)\s*cm', nombre, re.I)
    if mm or cm:
        medida = ' · '.join(x for x in [mm and mm.group(1) + ' mm', cm and cm.group(1) + ' cm'] if x)
        if 'ajustable' in nombre:
            medida += ' + 5 cm ajustable'
        nombre = re.sub(r'\s*\d+(?:\.\d+)?\s*mm.*$', '', nombre).strip()
    prods.append(dict(k=k, id=v['id'], cat=cat, sub=sub, subn=subn, pre=pre, nombre=nombre,
                      medida=medida, tallas=tallas, may=may, det=det, ok=ok,
                      dh=dh(os.path.join(P, v['id'] + '.webp'))))

# unir la misma foto repetida en varias tallas
prods.sort(key=lambda p: p['k'])
final = []
for p in prods:
    dup = None
    if p['tallas']:
        for q in final:
            if q['sub'] == p['sub'] and q['may'] == p['may'] and q['det'] == p['det'] and bin(q['dh'] ^ p['dh']).count('1') <= 4:
                dup = q; break
    if dup:
        dup['tallas'] = sorted(set(dup['tallas']) | set(p['tallas']), key=orden_talla)
        dup['ok'] = dup['ok'] and p['ok']
    else:
        final.append(p)

# orden y referencias
orden_cat = {c: i for i, (c, _) in enumerate(CATS)}
orden_sub = {v[1]: i for i, v in enumerate(MAPA.values())}
final.sort(key=lambda p: (orden_cat[p['cat']], orden_sub[p['sub']], p['nombre'], p['medida'] or '', p['k']))
cont = {}
for p in final:
    cont[p['pre']] = cont.get(p['pre'], 0) + 1
    p['ref'] = f"{p['pre']}-{cont[p['pre']]:03d}"
    del p['dh']

json.dump(dict(cats=CATS, subs=[(v[0], v[1], v[2]) for v in MAPA.values()], productos=final),
          open(os.path.join(BASE, 'productos.json'), 'w'), ensure_ascii=False, indent=1)
print(len(final), 'productos;', sum(1 for p in final if not p['ok']), 'sin revisar')
