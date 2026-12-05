# Libro "Un versículo para cada día 2027" (pedido particular vía Tamy, 2026-12-05). Uso personal de la clienta, no se vende.
# Reina-Valera 1960, textos copiados de BibleGateway (versión RVR1960) y guardados en versiculos.json.
# A5, 2 días por página, decorado con rosas, mariposas y corazones dibujados en SVG (sin créditos).
# Uso: python armar.py [muestra]  -> libro.html (o muestra.html); el PDF se imprime con Edge.
import json, sys, datetime, os, random
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MUESTRA = len(sys.argv) > 1 and sys.argv[1] == 'muestra'
DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
ROSA, ROSA2, ROSA3, LILA, VERDE, VERDE2, DORADO = '#f4a7b9', '#e8879f', '#fcd5de', '#c9b3e6', '#a8c99b', '#8db57f', '#d9b26f'

def rosa(x, y, r, c1=ROSA, c2=ROSA2, c3=ROSA3):
    # rosa vista de frente: pétalos externos + espiral central
    p = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c3}"/>']
    for i in range(6):
        a = i * 60
        p.append(f'<ellipse cx="{x}" cy="{y - r*0.55}" rx="{r*0.55}" ry="{r*0.5}" fill="{c1}" opacity=".85" transform="rotate({a} {x} {y})"/>')
    p.append(f'<circle cx="{x}" cy="{y}" r="{r*0.62}" fill="{c2}"/>')
    p.append(f'<path d="M{x} {y} m{-r*.1} 0 a{r*.12} {r*.12} 0 1 1 {r*.24} 0 a{r*.25} {r*.25} 0 1 1 {-r*.48} 0 a{r*.38} {r*.38} 0 1 1 {r*.74} 0" fill="none" stroke="{c3}" stroke-width="{r*.07}" stroke-linecap="round"/>')
    return ''.join(p)

def hoja(x, y, l, ang, c=VERDE):
    return (f'<g transform="rotate({ang} {x} {y})"><path d="M{x} {y} q{l*.5} {-l*.32} {l} 0 q{-l*.5} {l*.32} {-l} 0z" fill="{c}"/>'
            f'<path d="M{x} {y} L{x+l*.9} {y}" stroke="{VERDE2}" stroke-width=".6"/></g>')

def florcita(x, y, r, c=LILA):
    p = ''.join(f'<circle cx="{x}" cy="{y-r}" r="{r*.62}" fill="{c}" transform="rotate({i*72} {x} {y})"/>' for i in range(5))
    return p + f'<circle cx="{x}" cy="{y}" r="{r*.45}" fill="{DORADO}"/>'

def mariposa(x, y, s, ang=0, c1=LILA, c2=ROSA):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
            f'<ellipse cx="-9" cy="-7" rx="9" ry="11" fill="{c1}" transform="rotate(-25 -9 -7)"/>'
            f'<ellipse cx="9" cy="-7" rx="9" ry="11" fill="{c1}" transform="rotate(25 9 -7)"/>'
            f'<ellipse cx="-7" cy="8" rx="6" ry="7.5" fill="{c2}" transform="rotate(20 -7 8)"/>'
            f'<ellipse cx="7" cy="8" rx="6" ry="7.5" fill="{c2}" transform="rotate(-20 7 8)"/>'
            f'<circle cx="-9" cy="-8" r="3" fill="#fff" opacity=".6"/><circle cx="9" cy="-8" r="3" fill="#fff" opacity=".6"/>'
            f'<rect x="-1.3" y="-12" width="2.6" height="26" rx="1.3" fill="#7d6a8a"/>'
            f'<path d="M-1 -12 q-4 -8 -8 -9 M1 -12 q4 -8 8 -9" stroke="#7d6a8a" stroke-width="1" fill="none"/></g>')

def corazon(x, y, s, c=ROSA2):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 4 C-6 -2 -10 2 -10 -3 C-10 -8 -3 -9 0 -4 C3 -9 10 -8 10 -3 C10 2 6 -2 0 4z" fill="{c}"/>'

def ramo(x, y, esc=1.0, espejo=False):
    # ramito de esquina: 3 rosas, hojas y florcitas
    g = [hoja(30, 64, 34, -30), hoja(52, 40, 30, -75), hoja(62, 74, 30, 15), hoja(20, 40, 26, -120)]
    g += [rosa(40, 50, 20), rosa(70, 32, 13, ROSA3, ROSA, '#fff'), rosa(22, 82, 12, LILA, '#b59bd8', '#efe6fa')]
    g += [florcita(88, 58, 5), florcita(58, 88, 4.5, ROSA3), florcita(10, 22, 4)]
    t = f'translate({x} {y}) scale({-esc if espejo else esc} {esc})'
    return f'<g transform="{t}">{"".join(g)}</g>'

def marco(W, H):
    return (f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="18" fill="none" stroke="#f1c4d1" stroke-width="1.2"/>'
            f'<rect x="20" y="20" width="{W-40}" height="{H-40}" rx="14" fill="none" stroke="#f6dbe3" stroke-width=".8" stroke-dasharray="2 4"/>')

def adornos_pagina(seed):
    rnd = random.Random(seed)
    W, H = 559, 794  # A5 en px a 96 dpi
    s = [marco(W, H), ramo(-8, -8, 1.55), ramo(W + 8, H + 8, 1.55).replace('scale(1.55 1.55)', 'scale(-1.55 -1.55)')]
    s += [ramo(W + 6, -6, .9).replace('scale(0.9 0.9)', 'scale(-0.9 0.9)'), ramo(-6, H + 6, .9).replace('scale(0.9 0.9)', 'scale(0.9 -0.9)')]
    s.append(mariposa(W - 150, 60, 1.05, 18))
    s.append(mariposa(150, H - 62, .9, -15, ROSA3, LILA))
    s.append(mariposa(W - 34, H / 2 - 40, .6, 30, ROSA, LILA))
    for (x, y) in [(W - 40, 170), (36, H - 190), (W - 210, 36), (210, H - 34), (34, H / 2 + 30)]:
        s.append(corazon(x, y, .75 + rnd.random() * .35, rnd.choice([ROSA, ROSA2, LILA])))
    for (x, y) in [(W - 30, 240), (30, H - 260)]:
        s.append(florcita(x, y, 4, rnd.choice([ROSA3, LILA])))
    return f'<svg class="deco" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{"".join(s)}</svg>'

def divisor():
    return ('<svg class="div" viewBox="0 0 300 20"><path d="M10 10 H128 M172 10 H290" stroke="#e9b6c4" stroke-width="1"/>'
            + corazon(150, 10, 1.0) + florcita(136, 10, 3.2, ROSA3) + florcita(164, 10, 3.2, ROSA3) + '</svg>')

def fecha_txt(f):
    d = datetime.date.fromisoformat(f)
    return DIAS[d.weekday()].capitalize(), f'{d.day} de {MESES[d.month-1]}'

vers = json.load(open('versiculos.json', encoding='utf-8'))
paginas = []
# Tapa
tapa_deco = ''.join([marco(559, 794), ramo(-10, -10, 2.3), ramo(569, 804, 2.3).replace('scale(2.3 2.3)', 'scale(-2.3 -2.3)'), ramo(565, -6, 1.2).replace('scale(1.2 1.2)', 'scale(-1.2 1.2)'), ramo(-6, 800, 1.2).replace('scale(1.2 1.2)', 'scale(1.2 -1.2)'),
                     mariposa(450, 170, 1.4, 20), mariposa(110, 600, 1.1, -20, ROSA3, LILA), mariposa(470, 560, .8, 10),
                     corazon(90, 250, 1.3), corazon(480, 330, 1.1, LILA), corazon(300, 690, 1.2, ROSA), corazon(200, 120, .9, ROSA), corazon(380, 640, .9, LILA), mariposa(150, 380, .7, -10, ROSA, LILA)])
paginas.append(f'''<section class="pag tapa"><svg class="deco" viewBox="0 0 559 794">{tapa_deco}</svg>
<div class="tapa-txt"><p class="chico">Un versículo para cada día</p><h1>2027</h1>{divisor()}
<p class="sub">Palabra de Dios para empezar cada mañana</p><p class="version">Reina-Valera 1960</p></div></section>''')
# Portada de mes
meses_usados = sorted({datetime.date.fromisoformat(v['fecha']).month for v in vers})
por_mes = {m: [v for v in vers if datetime.date.fromisoformat(v['fecha']).month == m] for m in meses_usados}
n = 0
for m in meses_usados:
    paginas.append(f'''<section class="pag mes">{adornos_pagina(m*100)}<div class="mes-txt"><h2>{MESES[m-1].capitalize()}</h2>{divisor()}
<p>Nuevas son cada mañana sus misericordias</p></div></section>''' if m == 1 else
                   f'<section class="pag mes">{adornos_pagina(m*100)}<div class="mes-txt"><h2>{MESES[m-1].capitalize()}</h2>{divisor()}</div></section>')
    lista = por_mes[m]
    for i in range(0, len(lista), 2):
        n += 1
        bloques = []
        for v in lista[i:i+2]:
            dia, fecha = fecha_txt(v['fecha'])
            bloques.append(f'<article><p class="dia">{dia}</p><p class="fecha">{fecha}</p><blockquote>“{v["texto"]}”</blockquote><p class="cita">{v["cita"]}</p></article>')
        paginas.append(f'<section class="pag">{adornos_pagina(n)}<div class="dias">{divisor().join(bloques)}</div></section>')

css = '''@page{size:148mm 210mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Lora",serif;color:#5a4650;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pag{width:148mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;background:#fffafb}
.deco{position:absolute;inset:0;width:100%;height:100%}
.div{display:block;width:62%;margin:0 auto;height:auto}
.tapa{background:linear-gradient(#fff5f7,#fdeef3)}
.tapa-txt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 18mm}
.tapa .chico{font:400 25pt "Great Vibes",cursive;color:#c76b86}
.tapa h1{font:500 66pt "Cormorant Garamond",serif;letter-spacing:.06em;color:#b85c79;line-height:1;margin:2mm 0 3mm}
.tapa .sub{font:italic 400 12pt "Lora",serif;margin-top:4mm}.tapa .version{font-size:8.5pt;letter-spacing:.2em;text-transform:uppercase;margin-top:3mm;color:#a88a96}
.mes-txt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 20mm}
.mes h2{font:400 52pt "Great Vibes",cursive;color:#c76b86;margin-bottom:2mm}.mes p{font:italic 11pt "Lora",serif;margin-top:4mm}
.dias{position:absolute;inset:34mm 19mm 34mm;display:flex;flex-direction:column;justify-content:space-around}
article{text-align:center}
.dia{font-size:8.5pt;letter-spacing:.22em;text-transform:uppercase;color:#a88a96}
.fecha{font:400 25pt "Great Vibes",cursive;color:#c76b86;line-height:1.15;margin-bottom:3mm}
blockquote{font:italic 400 12.5pt/1.55 "Lora",serif}
.cita{font:600 9pt "Lora",serif;letter-spacing:.08em;color:#b85c79;margin-top:2.5mm}
.marca{position:absolute;top:4mm;left:0;right:0;text-align:center;font:600 7pt Lora;letter-spacing:.25em;color:#c76b86}'''
html = f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Un versículo para cada día 2027</title>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+Garamond:wght@500&family=Lora:ital,wght@0,400;0,600;1,400&display=block" rel="stylesheet">
<style>{css}</style><body>{"".join(paginas)}</body></html>'''
open('muestra.html' if MUESTRA else 'libro.html', 'w', encoding='utf-8').write(html)
print(len(paginas), 'páginas;', len(vers), 'versículos')
