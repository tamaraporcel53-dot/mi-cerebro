# Catálogo PDF de Beauty Store (pedido de Juli y Ro, 2026-12-03): sin fotos, por marca, una fila por producto
# con Descripción · Público · Mayorista. Lee la planilla PUBLICADA (lo que ven las clientas en la página, no el CSV local).
# - Público = columna precio. Vacío = "Consultá".
# - Mayorista = columna "precio mayorista" si la cargaron; si no, precio x 0,8 (20 % desde 60 productos mezclados, igual que la página).
# - Profesional: todavía NO existe. Cuando lo definan: PROFESIONAL = 0.10 (10 % menos), o columna por producto.
# - Muestra mostrar=si y agotado (con "Sin stock"); mostrar=no no sale.
# Uso: python BeautyStore-catalogo.py  -> arma marca/catalogo-beautystore.html; el PDF se imprime con Edge.
#      python BeautyStore-catalogo.py muestra -> solo 4 marcas, 6 productos c/u, + cartel MUESTRA (marca/catalogo-beautystore-muestra.html), para pedir el OK del formato.
import csv, io, os, sys, urllib.request, datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vRGg8bmN39pGvyrJHCLkhjqzQ4-h-vqvfJqHucUmrj2Jc4YmuyU2JkA3BnEEW1oj-hDZMouIFaUG45o/pub?gid=0&single=true&output=csv'
MAYOR_DESC = 0.20
PROFESIONAL = 0.10  # dato de Rocío 2026-12-03: 10 % menos sobre el precio público. None = sale '—' y el PDF dice MUESTRA
SOLO_MUESTRA = len(sys.argv) > 1 and sys.argv[1] == 'muestra'
MUESTRA = PROFESIONAL is None
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']

txt = urllib.request.urlopen(URL + '&t=' + str(datetime.datetime.now().timestamp()), timeout=30).read().decode('utf-8')
filas = list(csv.DictReader(io.StringIO(txt)))
def col(r, k):
    for kk in r:
        if kk and kk.strip().lower() == k:
            return (r[kk] or '').strip()
    return ''
def num(s):
    s = s.replace('$', '').replace('.', '').replace(' ', '').replace(',', '.')
    try: return float(s) if s else None
    except ValueError: return None
def plata(n):
    return '$ ' + f'{round(n):,}'.replace(',', '.')
def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

marcas = {}
for r in filas:
    m = col(r, 'mostrar').lower()
    if not col(r, 'nombre') or not (m.startswith('si') or m.startswith('sí') or m.startswith('agotad')):
        continue
    cat = col(r, 'categoria')
    cat = cat.split(',')[-1].strip() if cat.lower().startswith('accesorios') else cat.split(',')[0].strip()
    marcas.setdefault(col(r, 'marca') or 'Otros', []).append((cat, col(r, 'nombre'), num(col(r, 'precio')), num(col(r, 'precio mayorista')), m.startswith('agotad')))


# Orden adentro de cada marca (pedido de Juli y Ro vía Tamy, 2026-12-04): por tamaño de mayor a menor y,
# en cada tamaño, shampoo -> acondicionador -> máscaras/tratamientos -> el resto. Los que no dicen tamaño van al final.
import re as _re
def tamano(nom):
    n = nom.lower().replace(',', '.')
    if _re.search(r'(?<![\d.])1\s*(litro|lt|l)(?![a-z])', n): return 1000
    m = _re.search(r'(\d+(?:\.\d+)?)\s*(ml|g|gr|grs|cc)(?![a-z])', n)
    return float(m.group(1)) if m else -1
TIPOS = ['shampoo', 'acondicionador', 'máscara', 'mascara', 'tratamiento']
def tipo(cat, nom):
    t = (nom + ' ' + cat).lower()
    for i, k in enumerate(TIPOS):
        if t.startswith(k) or cat.lower().startswith(k): return min(i, 2) if i < 2 else 2
    return 3
def orden_producto(x):
    cat, nom = x[0], x[1]
    return (-tamano(nom), tipo(cat, nom), cat.lower(), nom.lower())
# Tinturas: una fila por línea con la cantidad de tonos ("Tintura Colormaster 60 g · Tono 10/1" -> "Tintura Colormaster 60 g (93 tonos)")
def juntar_tonos(lista):
    out, grupos = [], {}
    for x in lista:
        if ' · ' in x[1] and x[1].lower().startswith('tintura'):
            base = x[1].split(' · ')[0]
            g = grupos.setdefault(base, [x[0], base, x[2], x[3], x[4], 0]); g[5] += 1
        else: out.append(x)
    for g in grupos.values():
        out.append((g[0], f'{g[1]} ({g[5]} tonos, mismo precio)', g[2], g[3], False))
    return out

hoy = datetime.date.today()
fecha = f'{hoy.day} de {MESES[hoy.month-1]} de {hoy.year}'
bloques, total, sinprecio = [], 0, 0
orden = sorted(marcas, key=lambda x: x.lower())
if SOLO_MUESTRA:  # las 4 marcas con más productos, en orden alfabético
    orden = sorted(sorted(marcas, key=lambda x: -len(marcas[x]))[:4], key=lambda x: x.lower())
for marca in orden:
    filas_html = []
    lista = sorted(juntar_tonos(marcas[marca]), key=orden_producto)
    for cat, nom, p, pm, ago in (lista[:6] if SOLO_MUESTRA else lista):
        total += 1
        if p is None: sinprecio += 1
        pub = plata(p) if p else 'Consultá'
        may = plata(pm) if pm else (plata(p * (1 - MAYOR_DESC)) if p else 'Consultá')
        extra = ' <em>Sin stock</em>' if ago else ''
        pro = plata(p * (1 - PROFESIONAL)) if (p and PROFESIONAL) else ('Consultá' if PROFESIONAL else '—')
        filas_html.append(f'<tr><td>{esc(nom)}{extra}<small>{esc(cat)}</small></td><td>{pub}</td><td>{pro}</td><td>{may}</td></tr>')
    bloques.append(f'<section><h2>{esc(marca)}</h2><table><thead><tr><th>Descripción</th><th>Público</th><th>Profesional</th><th>Mayorista*</th></tr></thead><tbody>{"".join(filas_html)}</tbody></table></section>')

html = f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Catálogo Beauty Store</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400&family=Jost:wght@300;400;500&display=block" rel="stylesheet">
<style>
@page{{size:A4;margin:12mm 14mm 14mm}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font:300 10pt/1.3 Jost;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
header{{background:#111;color:#fff;padding:6mm 8mm;display:flex;align-items:center;gap:6mm;margin-bottom:5mm}}
header img{{width:22mm;height:22mm;border-radius:50%;object-fit:cover}}
header small{{font:400 8pt Jost;letter-spacing:.22em;text-transform:uppercase}}header h1{{font:italic 400 26pt/1.1 "Cormorant Garamond"}}
header .d{{margin-left:auto;text-align:right;font-size:9pt;line-height:1.5}}
.nota{{background:#f3f3f1;padding:3mm 5mm;font-size:9pt;margin-bottom:5mm}}
section{{margin-bottom:5mm}}
h2{{font:500 12.5pt Jost;letter-spacing:.06em;text-transform:uppercase;border-bottom:2px solid #111;padding-bottom:1mm;margin-bottom:1mm;break-after:avoid}}
table{{width:100%;border-collapse:collapse}}thead{{display:table-header-group}}
th{{text-align:left;font:500 8.5pt Jost;letter-spacing:.08em;text-transform:uppercase;color:#555;padding:1.2mm 2mm}}
td{{padding:1.4mm 2mm;border-bottom:1px solid #ddd;vertical-align:top}}tr{{break-inside:avoid}}
th:nth-child(n+2),td:nth-child(n+2){{text-align:right;white-space:nowrap;width:25mm}}.muestra{{background:#b00020;color:#fff;font:500 9pt Jost;letter-spacing:.15em;text-align:center;padding:1.5mm;margin-bottom:3mm}}td:nth-child(2){{font-weight:500}}
td small{{display:block;font-size:8pt;color:#777}}td em{{font-style:normal;font-size:8pt;background:#111;color:#fff;padding:.2mm 1.5mm;margin-left:1.5mm}}
footer{{margin-top:6mm;font-size:8.5pt;color:#555;border-top:1px solid #ccc;padding-top:2mm}}
</style><body>
{'<p class="muestra">MUESTRA · el precio profesional todavía falta definirlo</p>' if MUESTRA else ''}{'<p class="muestra">MUESTRA · algunas marcas de ejemplo · el catálogo final trae todos los productos</p>' if SOLO_MUESTRA else ''}
<header><img src="../beautystore/img/perfil.jpg" alt=""><div><small>Catálogo</small><h1>Beauty Store</h1><small>Juli &amp; Ro · Los Hornos, La Plata</small></div>
<div class="d">Precios al {fecha}<br>Pedidos: <b>beautystorelp.shop</b><br>WhatsApp <b>2396 57-7879</b></div></header>
<p class="nota"><b>Profesional:</b> 10 % menos que el precio público. <b>*Mayorista:</b> 20 % menos comprando 60 productos o más en total (se pueden mezclar). Precios sujetos a cambio: consultá antes de pagar.</p>
{"".join(bloques)}
<footer>Fotos, ficha de cada producto y pedido online en <b>beautystorelp.shop</b> · Precios al {fecha}.</footer>
</body></html>'''
with open('marca/catalogo-beautystore' + ('-muestra' if SOLO_MUESTRA else '') + '.html', 'w', encoding='utf-8') as fh:
    fh.write(html)
print(total, 'productos;', len(orden), 'marcas;', sinprecio, 'sin precio')
