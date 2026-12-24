# Muestra de Toque di Gio. Uso (desde paginas-web): python -I giovanna/armar.py
# Base de la fábrica + portada a pantalla completa, "Armá tu look", tarjeta de descuento y tips para rubias.
import sys, json, re, base64, pathlib
from concurrent.futures import ThreadPoolExecutor
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g

d = json.loads((B / 'giovanna/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


# 1) Cinta animada
items = ''.join(f'<span>{f}</span><i>✦</i>' for f in ['Peinados para eventos', 'Make up social', 'Color', 'Corte', 'Nutrición', 'Keratina', 'Máscaras'])
r('</section>', '</section>\n  <div class="cinta" aria-hidden="true"><div>' + items * 4 + '</div></div>')

# 2) Armá tu look
def ops(grupo, lista):
    return ''.join(f'<button type="button" data-g="{grupo}" data-v="{v}" aria-pressed="false">{v}</button>' for v in lista)
look = f'''
  <section id="look" class="look"><div class="wrap look-grid">
    <div class="look-foto"><img id="look-img" src="img/g-hero.jpg" alt="Peinado recogido"><div class="look-pie"><small>Tu look</small><b id="look-res">Elegí tus opciones</b></div></div>
    <div><span class="eyebrow">Probalo</span><h2>Armá <em>tu look</em></h2>
      <p class="lead" style="margin:14px 0 26px">Contame qué evento tenés y cómo te gustaría ir. Me llega todo junto con tu pedido de turno.</p>
      <div class="lk"><b>¿Qué evento tenés?</b><div class="ops">{ops('evento', ['Casamiento', '15 años', 'Egreso', 'Cumpleaños', 'Una salida'])}</div></div>
      <div class="lk"><b>¿Qué peinado te gusta?</b><div class="ops">{ops('peinado', ['Recogido', 'Semirecogido con trenza', 'Suelto con ondas', 'Lacio'])}</div></div>
      <div class="lk"><b>¿Sumás make up?</b><div class="ops">{ops('makeup', ['Sí, con make up', 'Solo peinado'])}</div></div>
      <p class="error" id="look-err" role="alert"></p>
      <a class="btn btn-lleno" id="look-btn" href="#reservar">Pedir este look</a>
    </div>
  </div></section>
'''
r('  <section id="trabajos">', look + '  <section id="trabajos">')

# 3) Tarjeta de descuento (el valor es de ejemplo: lo decide Giovanna)
tarjeta = '''
  <section id="descuento" class="desc"><div class="wrap desc-grid">
    <div class="tarjeta"><div class="t-top"><span class="t-logo"><img src="img/perfil.jpg" alt=""><span>Toque di Gio<small>Peluquería &amp; Beauty</small></span></span><span class="t-cor">♡</span></div>
      <div class="t-val"><b>10%</b><span>de descuento<br><i>en tu primera visita</i></span></div>
      <div class="t-pie"><span>Tarjeta de bienvenida</span><span>Mar del Plata</span></div></div>
    <div><span class="eyebrow">Un regalo para vos</span><h2>Tu tarjeta de <em>bienvenida</em></h2>
      <p class="lead" style="margin:14px 0 24px">Si es la primera vez que venís, activá tu tarjeta y pedí tu turno con el descuento incluido.</p>
      <a class="btn btn-lleno" id="desc-btn" href="#reservar">Usar mi descuento</a>
      <p class="nota-m">Ejemplo de muestra: el porcentaje y las condiciones los elige Giovanna.</p></div>
  </div></section>
'''
# 4) Tips para rubias (tiene una destacada con ese nombre)
tips = '''
  <section id="tips" class="tips"><div class="wrap">
    <span class="eyebrow">Cuidados</span><h2>Tips para <em>rubias</em></h2>
    <div class="tips-grid">
      <article><i>1</i><h3>Shampoo violeta</h3><p>Ayuda a neutralizar los tonos amarillos. Alternalo con tu shampoo de siempre.</p></article>
      <article><i>2</i><h3>Nutrición</h3><p>El pelo aclarado se reseca más. Una máscara lo ayuda a verse suave y con brillo.</p></article>
      <article><i>3</i><h3>Protector térmico</h3><p>Siempre antes de la planchita, el secador o la buclera.</p></article>
    </div></div></section>
'''
r('<section class="sobre" id="nosotros">', tarjeta + tips + '<section class="sobre" id="nosotros">')
r('<li><a href="#nosotros">Sobre mí</a></li>', '<li><a href="#look">Armá tu look</a></li><li><a href="#descuento">Descuento</a></li><li><a href="#nosotros">Sobre mí</a></li>')

# 5) Lugar para sus fotos
m = re.search(r'<div class="galeria">.*?</div>\s*</div>', s, re.S)
assert m
s = s.replace(m.group(0), m.group(0)[:m.group(0).rstrip().rfind('</div>')] + '<div class="mas"><span>+</span>Acá van más fotos de tus trabajos</div></div>', 1)
r('<p class="lead">Elegí lo que te querés hacer y pedí tu turno por WhatsApp.</p></div>', '<p class="lead">Elegí lo que te querés hacer y pedí tu turno por WhatsApp.</p></div><p class="nota-m" style="margin:-24px 0 24px">Fotos ilustrativas de esta muestra. En la página final van las de tus trabajos.</p>')

css = '''
.hero{padding:0;position:relative}.hero .hero-grid{position:relative;min-height:680px}
.fotos{max-width:none;height:100%;aspect-ratio:auto;min-height:680px}.fotos .f1{inset:0;width:100%;height:100%;border-radius:0 0 0 220px}.fotos .f1 img{object-position:50% 20%}
.nota-m{font-size:13.5px;color:var(--suave);font-style:italic;margin-top:14px}
.cinta{background:var(--oscuro);color:#fff;overflow:hidden;white-space:nowrap;padding:14px 0;font:italic 500 22px var(--display)}
.cinta div{display:inline-flex;gap:24px;animation:cinta 40s linear infinite}.cinta i{font-style:normal;color:#EBC7A4;font-size:15px}
@keyframes cinta{to{transform:translateX(-25%)}}
.servs{grid-template-columns:repeat(6,1fr);gap:22px}.serv{grid-column:span 2;border:0;box-shadow:0 24px 50px -34px rgba(126,74,90,.6)}.serv:nth-child(-n+2){grid-column:span 3}
.serv figure{aspect-ratio:4/3}.serv figure img{transition:transform .7s}.serv:hover figure img{transform:scale(1.05)}.serv p{flex:1}.serv h3{font-size:27px}.serv ul:empty{display:none}
.look{background:linear-gradient(160deg,var(--fondo2),#F6E3E0)}.look-grid{display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(30px,5vw,70px);align-items:center}
.look-foto{position:relative;aspect-ratio:4/5;border-radius:220px 220px 28px 28px;overflow:hidden;box-shadow:0 40px 70px -40px rgba(126,74,90,.7)}.look-foto img{width:100%;height:100%;object-fit:cover;transition:opacity .3s}
.look-pie{position:absolute;left:16px;right:16px;bottom:16px;background:rgba(255,255,255,.94);border-radius:18px;padding:14px 18px}.look-pie small{display:block;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--primario);font-weight:600}.look-pie b{font:600 21px/1.2 var(--display)}
.lk{margin-bottom:20px}.lk>b{display:block;font-weight:600;font-size:15px;margin-bottom:10px}.ops{display:flex;flex-wrap:wrap;gap:8px}
.ops button{min-height:44px;padding:0 17px;border-radius:999px;border:1.5px solid #E3C3CB;background:#fff;cursor:pointer;font-size:14.5px;transition:background .2s,color .2s}.ops button[aria-pressed="true"]{background:var(--oscuro);border-color:var(--oscuro);color:#fff}
.desc{overflow:hidden}.desc-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(34px,5vw,70px);align-items:center}
.tarjeta{position:relative;overflow:hidden;aspect-ratio:1.6;max-width:500px;width:100%;margin:auto;border-radius:24px;padding:clamp(20px,4vw,32px);display:flex;flex-direction:column;justify-content:space-between;color:#fff;background:linear-gradient(130deg,#6E3C4C,#B56C80 55%,#DDA79A);box-shadow:0 40px 60px -30px rgba(126,74,90,.75);transform:rotate(-3deg)}
.tarjeta:before{content:"";position:absolute;inset:12px;border:1px solid rgba(255,255,255,.4);border-radius:16px;pointer-events:none}
.tarjeta:after{content:"";position:absolute;top:-50%;bottom:-50%;width:60px;left:-30%;background:rgba(255,255,255,.22);transform:rotate(22deg);animation:brillo 5s ease-in-out infinite}
@keyframes brillo{0%,55%{left:-30%}100%{left:130%}}
.t-top,.t-pie,.t-logo{display:flex;align-items:center;justify-content:space-between;gap:12px}.t-logo img{width:42px;height:42px;border-radius:50%;border:2px solid #fff}.t-logo>span{font:600 20px/1.1 var(--display)}.t-logo small{display:block;font:500 9.5px var(--texto-f);letter-spacing:.2em;text-transform:uppercase;margin-top:3px}.t-cor{font-size:24px}
.t-val{display:flex;align-items:center;gap:16px}.t-val b{font:500 clamp(62px,9vw,92px)/.9 var(--display)}.t-val span{font-size:16px;line-height:1.35}.t-val i{font:italic 500 21px var(--display)}
.t-pie{font-size:11px;letter-spacing:.14em;text-transform:uppercase}
.tips{background:var(--oscuro);color:#fff}.tips .eyebrow,.tips h2 em{color:#F0C9B0}.tips-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:34px}
.tips article{border:1px solid rgba(255,255,255,.25);border-radius:22px;padding:26px}.tips article i{font:italic 500 40px/1 var(--display);color:#F0C9B0}.tips h3{font-size:25px;margin:8px 0}.tips p{font-size:15.5px;color:#F6E6EA}
.galeria .mas{border:1.5px dashed var(--primario);background:var(--fondo2);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:14px;color:var(--oscuro);font-size:14.5px;line-height:1.4}.galeria .mas span{font:400 44px/1 var(--display);color:var(--primario)}
.sobre{text-align:center}.sobre p{margin-inline:auto}
.aviso-desc{background:var(--fondo2);border:1.5px dashed var(--primario);border-radius:14px;padding:11px 14px;margin-bottom:16px;font-size:14.5px;font-weight:600;color:var(--oscuro)}
.wa{width:52px;height:52px;bottom:18px;right:14px}
@media (prefers-reduced-motion:reduce){.cinta div,.tarjeta:after{animation:none}}
@media (max-width:880px){
 .hero .hero-grid{display:block;min-height:0;padding-top:315px;padding-bottom:44px}
 .hero .fotos{position:absolute;inset:0 0 auto 0;height:450px;min-height:0}.fotos .f1{border-radius:0;box-shadow:none}
 .fotos .f1:after{content:"";position:absolute;inset:40% 0 0;background:linear-gradient(180deg,rgba(251,239,242,0),var(--fondo2) 88%)}
 .hero .hero-grid>div:first-child{position:relative;z-index:2}.hero p{margin-bottom:22px;color:var(--texto)}.hero h1{margin-bottom:14px}.chips{margin-top:22px}
 .look-grid,.desc-grid,.tips-grid{grid-template-columns:1fr}.look-foto{aspect-ratio:1;max-width:420px;width:100%;margin:auto}
 .servs{grid-template-columns:1fr}.serv,.serv:nth-child(-n+2){grid-column:auto}
}
@media (max-width:620px){.serv .info{padding:20px}.serv p{display:block}.serv h3{font-size:27px}.cinta{font-size:19px}section{padding-block:62px}}
</style>'''
r('</style>', css)

js = '''<script>
(function(){
  var $=function(i){return document.getElementById(i)},E={},desc=false;
  var F={"Recogido":"img/g-hero.jpg","Semirecogido con trenza":"img/g-peinado.jpg","Suelto con ondas":"img/g-color.jpg","Lacio":"img/g-keratina.jpg"};
  function serv(v){var o=$("r-serv").options;for(var i=0;i<o.length;i++)if(o[i].text===v)$("r-serv").selectedIndex=i}
  function txt(){return [E.evento,E.peinado,E.makeup].filter(Boolean).join(" · ")}
  document.querySelectorAll(".ops button").forEach(function(b){b.addEventListener("click",function(){
    var gr=b.getAttribute("data-g"),v=b.getAttribute("data-v");E[gr]=v;
    document.querySelectorAll('.ops button[data-g="'+gr+'"]').forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
    if(gr==="peinado"){$("look-img").src=F[v];$("look-img").alt="Peinado: "+v}
    $("look-res").textContent=txt();$("look-err").textContent="";
  })});
  function nota(){var t=[];if(E.evento&&E.peinado&&E.makeup)t.push("Mi look: "+txt());if(desc)t.push("Quiero usar la tarjeta de bienvenida (10% en mi primera visita)");$("r-nota").value=t.join(". ")}
  $("look-btn").addEventListener("click",function(e){
    if(!(E.evento&&E.peinado&&E.makeup)){e.preventDefault();$("look-err").textContent="Elegí una opción de cada pregunta.";return}
    serv("Peinados para eventos");nota();
  });
  $("desc-btn").addEventListener("click",function(){
    desc=true;nota();
    if(!$("aviso-desc")){var a=document.createElement("div");a.id="aviso-desc";a.className="aviso-desc";a.textContent="♡ Tarjeta de bienvenida activada";$("form").insertBefore(a,$("form").firstChild)}
  });
  /* solo en las capturas: deja un look elegido */
  if(window.parent!==window)["15 años","Semirecogido con trenza","Sí, con make up"].forEach(function(v){document.querySelector('.ops button[data-v="'+v+'"]').click()});
})();
</script>
</body>'''
r('</body>', js)
(B / 'giovanna/index.html').write_text(s, encoding='utf-8')

# Archivo único: solo las fotos que se usan, cada una una sola vez por aparición
def b64(m):
    f = B / 'giovanna/img' / m.group(1)
    return 'data:image/jpeg;base64,' + base64.b64encode(f.read_bytes()).decode()
out = g.DESCARGAS / d['carpeta']
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'PAGINA DE MUESTRA - Toque di Gio.html').write_text(re.sub(r'img/([A-Za-z0-9_.-]+\.jpg)', b64, s), encoding='utf-8')
import os, subprocess
def cap(t):
    i, (f, mo, sec) = t
    u = f"http://127.0.0.1:{g.PUERTO}/captura.html?pag=giovanna&modo={mo}" + (f"&sec={sec}" if sec else "")
    subprocess.run([g.EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={os.environ['TEMP']}/gio-edge-{i % 3}-{i}",
                    "--virtual-time-budget=6000", "--force-device-scale-factor=2", "--window-size=" + ("520,880" if mo == "tel" else "1366,860"),
                    f"--screenshot={out / (f + '.png')}", u], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
sv = g.servidor()
try:
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(cap, enumerate([('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-arma-tu-look', 'tel', 'look'), ('4-tarjeta-de-descuento', 'tel', 'descuento'),
                                    ('5-tips-rubias', 'tel', 'tips'), ('6-turno', 'tel', 'reservar'), ('compu (por si la piden)/compu', 'compu', None)])))
finally:
    sv.shutdown()
print('Listo:', out)
