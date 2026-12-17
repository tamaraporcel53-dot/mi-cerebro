# Arma la página FINAL de The Skin Atelier (Mónica). Uso (desde paginas-web): python -I skinatelier/armar.py
# Tratamientos con precio: menu.json. PLANILLA = CSV publicado de Google (columnas: tratamiento, precio); vacío = precios de menu.json.
import sys, json, pathlib, re
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
PLANILLA = ''
CAPTURAS = [('1-inicio', 'tel', None, 0), ('2-higienes', 'tel', 'servicios', 0), ('2b-higiene-espuma', 'tel', 'servicios', 680), ('3-peelings', 'tel', 'servicios', 3465), ('4-microneedling', 'tel', 'servicios', 4675), ('5-corporales', 'tel', 'servicios', 6395), ('5b-espalda-video', 'tel', 'servicios', 6985), ('5c-rituales', 'tel', 'servicios', 8155), ('5d-rituales-2', 'tel', 'servicios', 9035), ('5e-masaje-facial', 'tel', 'servicios', 9915), ('6-antes-despues', 'tel', 'antes-despues', 0), ('7-sobre-mi', 'tel', 'nosotros', 0), ('7b-sobre-mi-texto', 'tel', 'nosotros', 560), ('8-horarios', 'tel', 'visitanos', 470), ('9-turno', 'tel', 'reservar', 0), ('compu-inicio', 'compu', None, 0), ('compu-tratamientos', 'compu', 'servicios', 0)]
d = json.loads((B / 'skinatelier/datos.json').read_text(encoding='utf-8'))
menu = json.loads((B / 'skinatelier/menu.json').read_text(encoding='utf-8'))
d['servicios'] = [x for x in d['servicios'] if x['nombre'] != 'Limpieza facial profunda']
s = g.armar(d)


def r(a, b, todos=False):
    global s
    assert a in s, a
    s = s.replace(a, b) if todos else s.replace(a, b, 1)


pesos = lambda n: '$' + f'{n:,}'.replace(',', '.')
html, ops = [], []
for gr in menu:
    cards = []
    for m in gr['items']:
        li = ''.join(f'<li>{g.e(x)}</li>' for x in m['incluye'])
        ex = m.get('extra')
        fila2 = f'<div class="fila"><span>{g.e(ex["etiqueta"])}</span><b data-precio="{g.e(ex["nombre"])}">{pesos(ex["precio"])}</b></div>' if ex else ''
        if m.get('video'):
            media = f'<div class="media vid{" cuad" if m.get("cuadrado") else ""}"><video src="img/{m["video"]}" poster="img/{m["foto"]}" autoplay muted loop playsinline preload="auto" aria-label="{g.e(m["nombre"])}"></video></div>'
        elif m.get('foto'):
            media = f'<div class="media"><img src="img/{m["foto"]}" alt="{g.e(m["nombre"])}" loading="lazy"></div>'
        else:
            media = ''
        tags = (f'<span class="dur">{g.e(m["duracion"])}</span>' if m.get('duracion') else '') + (f'<span class="dur et">{g.e(m["etiqueta"])}</span>' if m.get('etiqueta') else '')
        if m.get('precio'):
            valor = f'<b data-precio="{g.e(m["nombre"])}">{pesos(m["precio"])}</b>'
        else:
            valor = f'<a class="consulta" href="#" data-consulta="el valor de {g.e(m["nombre"])}">Consultá</a>'
        cards.append(f'<article class="ses">{media}<div class="cuerpo">' + (f'<div class="tags">{tags}</div>' if tags else '') + f'<h3>{g.e(m["nombre"])}</h3><p>{g.e(m["texto"])}</p>'
                     f'<details><summary>¿Qué incluye?</summary><ul>{li}</ul></details>'
                     f'<div class="pie"><div class="fila"><span>Valor de la sesión</span>{valor}</div>{fila2}'
                     f'<a class="btn btn-sm" href="#reservar" data-servicio="{g.e(m["nombre"])}">Pedir turno</a></div></div></article>')
        ops.append(f'<option>{g.e(m["nombre"])}</option>')
        if ex:
            ops.append(f'<option>{g.e(ex["nombre"])}</option>')
    html.append(f'<div class="bloque"><h3>{g.e(gr["titulo"])}</h3><p>{g.e(gr["texto"])}</p></div><div class="sesiones">{"".join(cards)}</div>')
r('<div class="servs">', '<div class="aviso"><p class="av-t">En todos mis tratamientos</p><ul><li><b>Personalizados:</b> cada sesión se adapta a tu piel y a lo que necesitás.</li><li><b>Rostro, cuello y escote:</b> en los faciales trabajo las tres zonas.</li><li><b>Tu rutina para casa:</b> te armo la rutina de cuidado para que sigas los resultados.</li></ul></div>' + ''.join(html) + '<div class="bloque"><h3>Más tratamientos</h3><p>Consultame por estos tratamientos y te paso el detalle.</p></div><div class="servs">')
r('<select id="r-serv">', '<select id="r-serv">' + ''.join(ops))
r('¿Qué te querés hacer?', '¿Qué tratamiento querés?')
r('<span class="eyebrow">Servicios</span>', '<span class="eyebrow">Tratamientos</span>')
r('Ver servicios</a>', 'Ver tratamientos</a>')
r('<a href="#servicios">Servicios</a>', '<a href="#servicios">Tratamientos</a>', todos=True)
r('Así llegaron y así se fueron.', 'Resultados de mis sesiones de higiene facial, dermaplaning y microneedling. Deslizá para ver cada uno.')
# turnos con los horarios fijos de Mónica
r('<span class="label" id="lbl-f">¿En qué momento del día?</span>', '<span class="label" id="lbl-f">¿En qué horario?</span>')
r('<button type="button" data-f="Mañana" aria-pressed="false">Mañana</button><button type="button" data-f="Mediodía" aria-pressed="false">Mediodía</button><button type="button" data-f="Tarde" aria-pressed="false">Tarde</button>',
  ''.join(f'<button type="button" data-f="{h} h" aria-pressed="false">{h} h</button>' for h in (9, 11, 14, 16, 18)))
r('err.textContent="Elegí mañana, mediodía o tarde."', 'err.textContent="Elegí el horario."')
r('if(nom.length<2)', 'if(d.getDay()===0){e.preventDefault();err.textContent="Los domingos no atiendo. Elegí otro día.";return}\n    if(d.getDay()===6&&franja==="18 h"){e.preventDefault();err.textContent="Los sábados el último turno es a las 16 h.";return}\n    if(nom.length<2)')
r('", "+({"Mañana":"a la mañana","Mediodía":"al mediodía","Tarde":"a la tarde"})[franja]+(no?', '", a las "+franja+(no?')
# versión final: sin carteles de propuesta
s = re.sub(r'<div class="propuesta">.*?</div>\s*', '', s, flags=re.S)
s = re.sub(r'<p[^>]*>Propuesta de diseño</p>\s*', '', s)
s = s.replace(' · Propuesta de diseño', '')
assert 'ropuesta de dise' not in s
r('</style>', '''.bloque{margin:40px 0 18px}.bloque h3{font-size:32px}.bloque p{color:var(--suave);margin-top:6px;max-width:640px}
.sesiones{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start}
.ses{background:var(--fondo2);border-radius:var(--radio);overflow:hidden;display:flex;flex-direction:column}
.ses .media{aspect-ratio:4/3;overflow:hidden;background:var(--linea)}.ses .media.vid{aspect-ratio:3/4}.ses .media.vid.cuad{aspect-ratio:1/1}.ses .media img,.ses .media video{width:100%;height:100%;object-fit:cover;display:block}
.ses .cuerpo{padding:26px;display:flex;flex-direction:column}
.ses .tags{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.ses .dur{font-size:13px;background:var(--fondo);border-radius:999px;padding:4px 12px;color:var(--oscuro)}.ses .dur.et{background:var(--primario);color:#fff}
.ses h3{font-size:27px;line-height:1.15;margin-bottom:8px}.ses p{font-size:16px;color:var(--suave);margin-bottom:14px}
.ses details{border-top:1px solid var(--linea);padding:12px 0}.ses summary{cursor:pointer;font-weight:500;color:var(--oscuro);min-height:28px}
.ses ul{margin:8px 0 0;padding-left:20px;font-size:15.5px;line-height:1.7}
.ses .fila{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-top:1px solid var(--linea);padding:12px 0;font-size:15px;color:var(--suave)}
.ses .fila b{font:500 25px var(--display);font-variant-numeric:lining-nums;color:var(--texto)}.ses .fila .consulta{font:500 21px var(--display);color:var(--oscuro);text-decoration:underline;text-underline-offset:4px}.ses .btn{margin-top:6px;width:100%}
#franjas{flex-wrap:wrap}
.wa{bottom:76px}
.aviso{background:#fff;border:1px solid var(--linea);border-left:4px solid var(--oscuro);border-radius:18px;padding:22px 24px;margin:8px 0 34px}.aviso .av-t{font:500 24px var(--display);color:var(--texto);margin:0 0 10px}.aviso ul{list-style:none;margin:0;padding:0}.aviso li{position:relative;padding:7px 0 7px 26px;font-size:15.5px;line-height:1.55;color:var(--suave)}.aviso li:before{content:'';position:absolute;left:2px;top:15px;width:12px;height:7px;border-left:2px solid var(--oscuro);border-bottom:2px solid var(--oscuro);transform:rotate(-45deg)}.aviso b{color:var(--texto);font-weight:500}
@media (max-width:760px){.sesiones{grid-template-columns:1fr}.ses .cuerpo{padding:22px}}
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
(function(){
  /* Los videos de las tarjetas: que arranquen solos y, si el celu no los deja, al tocarlos. */
  document.querySelectorAll(".ses video").forEach(function(v){
    v.muted=true;var play=function(){var p=v.play();if(p&&p.catch)p.catch(function(){})};
    if("IntersectionObserver" in window){new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?play():v.pause()})},{threshold:.25}).observe(v)}else play();
    v.addEventListener("click",play);
  });
})();
</script>
</body>''')
(B / 'skinatelier/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'The Skin Atelier - Monica' / 'PAGINA FINAL'
out.mkdir(parents=True, exist_ok=True)
unico = g.archivo_unico(s, B / 'skinatelier/img')
import base64
for v in ('espalda.mp4', 'dermaplaning.mp4', 'masaje-autor.mp4', 'pediluvio.mp4', 'espuma.mp4'):
    unico = unico.replace(f'img/{v}', 'data:video/mp4;base64,' + base64.b64encode((B / 'skinatelier/img' / v).read_bytes()).decode())
(out / 'PAGINA FINAL - The Skin Atelier.html').write_text(unico, encoding='utf-8')
if len(sys.argv) > 1 and sys.argv[1] == 'sin-capturas':
    sys.exit()
sv = g.servidor()
try:
    for f, m, sec, y in CAPTURAS:
        g.captura(str(out / (f + '.png')), 'skinatelier&fondo=E9EDE3', m, sec, y)
finally:
    sv.shutdown()
print('Listo:', out)
