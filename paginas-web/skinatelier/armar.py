# Arma la página FINAL de The Skin Atelier (Mónica). Uso (desde paginas-web): python -I skinatelier/armar.py
# Tratamientos con precio: menu.json. PLANILLA = CSV publicado de Google (columnas: tratamiento, precio); vacío = precios de menu.json.
import sys, json, pathlib, re
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
PLANILLA = ''
d = json.loads((B / 'skinatelier/datos.json').read_text(encoding='utf-8'))
menu = json.loads((B / 'skinatelier/menu.json').read_text(encoding='utf-8'))
d['servicios'] = [x for x in d['servicios'] if x['nombre'] != 'Limpieza facial profunda']
s = g.armar(d)


def r(a, b, todos=False):
    global s
    assert a in s, a
    s = s.replace(a, b) if todos else s.replace(a, b, 1)


pesos = lambda n: '$' + f'{n:,}'.replace(',', '.')
cards, ops = [], []
for m in menu:
    li = ''.join(f'<li>{g.e(x)}</li>' for x in m['incluye'])
    ex = m.get('extra')
    fila2 = f'<div class="fila"><span>{g.e(ex["etiqueta"])}</span><b data-precio="{g.e(ex["nombre"])}">{pesos(ex["precio"])}</b></div>' if ex else ''
    cards.append(f'<article class="ses"><div class="dur">{g.e(m["duracion"])}</div><h3>{g.e(m["nombre"])}</h3><p>{g.e(m["texto"])}</p>'
                 f'<details><summary>¿Qué incluye?</summary><ul>{li}</ul></details>'
                 f'<div class="pie"><div class="fila"><span>Valor de la sesión</span><b data-precio="{g.e(m["nombre"])}">{pesos(m["precio"])}</b></div>{fila2}'
                 f'<a class="btn btn-sm" href="#reservar" data-servicio="{g.e(m["nombre"])}">Pedir turno</a></div></article>')
    ops.append(f'<option>{g.e(m["nombre"])}</option>')
    if ex:
        ops.append(f'<option>{g.e(ex["nombre"])}</option>')
r('<div class="servs">', '<div class="bloque"><h3>Higienes faciales</h3><p>La base de toda piel sana: el punto de partida de todo tratamiento.</p></div>'
  f'<div class="sesiones">{"".join(cards)}</div><div class="bloque"><h3>Otros tratamientos</h3></div><div class="servs">')
r('<select id="r-serv">', '<select id="r-serv">' + ''.join(ops))
r('¿Qué te querés hacer?', '¿Qué sesión querés?')
r('<span class="eyebrow">Servicios</span>', '<span class="eyebrow">Sesiones</span>')
r('Ver servicios</a>', 'Ver sesiones</a>')
r('<a href="#servicios">Servicios</a>', '<a href="#servicios">Sesiones</a>', todos=True)
# versión final: sin carteles de propuesta
s = re.sub(r'<div class="propuesta">.*?</div>\s*', '', s, flags=re.S)
s = re.sub(r'<p[^>]*>Propuesta de diseño</p>\s*', '', s)
s = s.replace(' · Propuesta de diseño', '')
assert 'ropuesta de dise' not in s
r('</style>', '''.bloque{margin:34px 0 18px}.bloque h3{font-size:30px}.bloque p{color:var(--suave);margin-top:4px}
.sesiones{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start}
.ses{background:var(--fondo2);border-radius:var(--radio);padding:26px;display:flex;flex-direction:column}
.ses .dur{align-self:flex-start;font-size:13px;background:var(--fondo);border-radius:999px;padding:4px 12px;color:var(--oscuro);margin-bottom:12px}
.ses h3{font-size:27px;line-height:1.15;margin-bottom:8px}.ses p{font-size:16px;color:var(--suave);margin-bottom:14px}
.ses details{border-top:1px solid var(--linea);padding:12px 0}.ses summary{cursor:pointer;font-weight:500;color:var(--oscuro);min-height:28px}
.ses ul{margin:8px 0 0;padding-left:20px;font-size:15.5px;line-height:1.7}
.ses .fila{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-top:1px solid var(--linea);padding:12px 0;font-size:15px;color:var(--suave)}
.ses .fila b{font:500 25px var(--display);font-variant-numeric:lining-nums;color:var(--texto)}.ses .btn{margin-top:6px;width:100%}
@media (max-width:760px){.sesiones{grid-template-columns:1fr}.ses{padding:22px}}
</style>''')
r('</body>', '<script>\n' + 'var PLANILLA=' + json.dumps(PLANILLA) + r''';
(function(){
  /* Precios desde la planilla de Mónica. Si no carga, quedan los que ya están escritos. */
  if(!PLANILLA||!window.fetch)return;
  var k=function(t){return String(t||"").normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase().replace(/[^a-z0-9]+/g," ").trim()};
  fetch(PLANILLA+(PLANILLA.indexOf("?")>-1?"&":"?")+"t="+Date.now()).then(function(x){if(!x.ok)throw 0;return x.text()}).then(function(t){
    var p={};t.split(/\r?\n/).forEach(function(l){var m=l.match(/^(?:"([^"]*)"|([^,]*)),(.*)$/);if(!m)return;var n=parseInt(m[3].replace(/[,.]00"?\s*$/,"").replace(/\D/g,""),10);if(n>0)p[k(m[1]||m[2])]=n});
    document.querySelectorAll("[data-precio]").forEach(function(b){var n=p[k(b.getAttribute("data-precio"))];if(n)b.textContent="$"+String(n).replace(/\B(?=(\d{3})+$)/g,".")});
  }).catch(function(){});
})();
</script>
</body>''')
(B / 'skinatelier/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'The Skin Atelier - PAGINA FINAL (en armado)'
out.mkdir(parents=True, exist_ok=True)
(out / 'pagina-TheSkinAtelier.html').write_text(g.archivo_unico(s, B / 'skinatelier/img'), encoding='utf-8')
sv = g.servidor()
try:
    for f, m, sec, y in (('1-inicio', 'tel', None, 0), ('2-higienes', 'tel', 'servicios', 0), ('3-higienes-mas', 'tel', 'servicios', 640), ('4-mi-atelier', 'tel', 'trabajos', 0), ('5-otros', 'tel', 'trabajos', -700), ('6-contacto', 'tel', 'visitanos', 330), ('compu-atelier', 'compu', 'trabajos', 0), ('compu-higienes', 'compu', 'servicios', 0)):
        g.captura(str(out / (f + '.png')), 'skinatelier&fondo=E9EDE3', m, sec, y)
finally:
    sv.shutdown()
print('Listo:', out)
