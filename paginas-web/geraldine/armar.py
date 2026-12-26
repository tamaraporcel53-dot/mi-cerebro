# Muestra de Trenzas Gerii. Uso (desde paginas-web): python -I geraldine/armar.py
# Base de la fábrica + "Armá tu diseño" (los datos que ella pide para dar turno), promo socias, cursos y cuidados.
import sys, json, re, base64, pathlib, os, subprocess
from concurrent.futures import ThreadPoolExecutor
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g

d = json.loads((B / 'geraldine/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


r('<link rel="stylesheet"', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kaushan+Script&display=swap">\n<link rel="stylesheet"')
r('<span class="eyebrow">Visitanos</span>', '<span class="eyebrow">Dónde estoy</span>')
r('<h3>Dónde estamos</h3>', '<h3>Datos de contacto</h3>')

items = ''.join(f'<span>{f}</span><i>♥</i>' for f in ['Trenzas cocidas', 'Peinados', 'Alisados', 'Nutrición', 'Cursos personalizados'])
r('</section>', '</section>\n  <div class="cinta" aria-hidden="true"><div>' + items * 4 + '</div></div>')


def ops(grupo, lista):
    return ''.join(f'<button type="button" data-g="{grupo}" data-v="{v}" aria-pressed="false">{v}</button>' for v in lista)


diseno = f'''
  <section id="diseno" class="look"><div class="wrap look-grid">
    <div class="look-foto"><img id="look-img" src="img/t-cocidas.jpg" alt="Diseño de trenzas"><div class="look-pie"><small>Tu diseño</small><b id="look-res">Elegí tus opciones</b></div></div>
    <div><span class="eyebrow">Probalo</span><h2>Armá <em>tu diseño</em></h2>
      <p class="lead" style="margin:14px 0 26px">Contame qué te gustaría y me llega todo junto con tu pedido de turno.</p>
      <div class="lk"><b>¿Qué tipo de diseño?</b><div class="ops">{ops('tipo', ['Toda la cabeza', 'Con corazón', 'De costado', 'Medio cabello'])}</div></div>
      <div class="lk"><b>¿Cuántas trenzas?</b><div class="ops">{ops('cantidad', ['Pocas', 'Intermedio', 'Muchas', 'No sé, asesorame'])}</div></div>
      <div class="lk"><b>¿Para qué ocasión?</b><div class="ops">{ops('ocasion', ['Una fiesta', 'Vacaciones', 'Todos los días'])}</div></div>
      <p class="error" id="look-err" role="alert"></p>
      <a class="btn btn-lleno" id="look-btn" href="#reservar">Pedir este diseño</a>
    </div>
  </div></section>
'''
r('<section id="trabajos">', diseno + '<section id="trabajos">')

promo = '''
  <section id="promo" class="promo"><div class="wrap promo-grid">
    <div class="ticket"><div class="tk-a"><small>Promo socias</small><b>2 peinados<br>con trenzas</b></div><div class="tk-b"><small>Las dos por</small><strong>$20.000</strong></div></div>
    <div><span class="eyebrow">Promo</span><h2>Vení con <em>tu socia</em></h2>
      <p class="lead" style="margin:14px 0 24px">Elijan cada una su diseño y salgan divinas las dos.</p>
      <a class="btn btn-lleno" id="promo-btn" href="#reservar">Pedir turno para dos</a>
      <p class="nota-m">Promo de tu Instagram. La cambiás cuando quieras.</p></div>
  </div></section>
'''
temas = ['Paso a paso para hacer trenzas cocidas', 'Técnicas básicas de trenzado', 'Herramientas y productos necesarios', 'Preparación del cabello',
         'Salud, higiene y cuidados del cabello', 'Consejos para mantener las trenzas', 'Acompañamiento post curso']
curso = f'''
  <section id="cursos" class="cursos"><div class="wrap curso-grid">
    <div><span class="eyebrow">Cursos</span><h2>Aprendé a <em>trenzar</em></h2>
      <p class="lead" style="margin:14px 0 22px">Desde cero, o para perfeccionar tu técnica si ya tenés conocimientos. También vemos precios y atención al cliente para tu emprendimiento.</p>
      <ul class="temas">{''.join(f'<li>{t}</li>' for t in temas)}</ul>
      <a class="btn btn-lleno" data-consulta="el curso de trenzas cocidas" href="#">Quiero info del curso</a></div>
    <div class="curso-foto"><img src="img/g-curso.jpg" alt="Clase de trenzas" loading="lazy"><div class="curso-dato"><b>4 clases</b><span>de 4 a 5 horas cada una</span></div><p class="nota-m">Foto ilustrativa. Acá va una foto con tus alumnas.</p></div>
  </div></section>
'''
cuid = '''
  <section id="cuidados" class="tips"><div class="wrap">
    <span class="eyebrow">Cuidados</span><h2>Que tus trenzas <em>duren más</em></h2>
    <div class="tips-grid">
      <article><i>1</i><h3>Al dormir</h3><p>Usá un pañuelo o una funda de satén para que no se despeinen con el roce.</p></article>
      <article><i>2</i><h3>Al lavarlas</h3><p>Masajeá suave el cuero cabelludo, sin frotar las trenzas, y secalas bien.</p></article>
      <article><i>3</i><h3>Si te tiran</h3><p>No tienen que doler. Si las sentís muy tirantes, escribime y lo vemos.</p></article>
    </div></div></section>
'''
r('<section class="sobre" id="nosotros">', promo + curso + cuid + '<section class="sobre" id="nosotros">')
r('<li><a href="#nosotros">Sobre mí</a></li>', '<li><a href="#diseno">Armá tu diseño</a></li><li><a href="#cursos">Cursos</a></li><li><a href="#nosotros">Sobre mí</a></li>')

m = re.search(r'<div class="galeria">.*?</div>\s*</div>', s, re.S)
assert m
s = s.replace(m.group(0), m.group(0)[:m.group(0).rstrip().rfind('</div>')] + '<div class="mas"><span>+</span>Acá van más fotos de tus diseños</div></div>', 1)

css = '''
:root{--suave:#D3BDD3;--oro:#EBC06B;--error:#FFA3B8}
h1 em,h2 em{font-family:"Kaushan Script",cursive;font-style:normal;color:var(--primario);letter-spacing:0}
.eyebrow,.hero .antetitulo{color:var(--oro)}
.btn-lleno{background:linear-gradient(100deg,#C81E7A,#8F219C);border-color:transparent;background-origin:border-box;color:#fff}.btn-lleno:hover{background:linear-gradient(100deg,#A81565,#741A80)}
.propuesta{background:#8F1F72;color:#fff}.logo img{box-shadow:0 0 0 2px var(--oro)}.menu{gap:20px}
.hero{background:radial-gradient(ellipse at 78% 40%,#5A1668 0,#2B0C35 45%,#17081B 80%)}
.fotos .f1{width:86%;height:100%;border:2px solid var(--oro);box-shadow:0 0 70px -10px rgba(240,79,168,.55)}.fotos .f1 img{object-position:45% 40%}
.fotos{aspect-ratio:1/1.15}
.nota-m{font-size:13.5px;color:var(--suave);font-style:italic;margin-top:14px}
.cinta{background:linear-gradient(90deg,#A81868,#7A1C8C);color:#fff;overflow:hidden;white-space:nowrap;padding:12px 0;font:400 22px "Kaushan Script",cursive}
.cinta div{display:inline-flex;gap:26px;animation:cinta 40s linear infinite}.cinta i{font-style:normal;color:#F9D58E;font-size:15px;align-self:center}
@keyframes cinta{to{transform:translateX(-25%)}}
.serv{background:var(--fondo2);border-color:#4A1D55}.serv figure{aspect-ratio:1}.serv ul:empty{display:none}.serv p{flex:1}.serv .precio{border-color:#4A1D55}.serv .precio b{color:var(--oro)}
.look{background:var(--fondo2)}.look-grid{display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(30px,5vw,70px);align-items:center}
.look-foto{position:relative;aspect-ratio:1;border-radius:28px;overflow:hidden;border:2px solid var(--oro)}.look-foto img{width:100%;height:100%;object-fit:cover}
.look-pie{position:absolute;left:14px;right:14px;bottom:14px;background:rgba(23,8,27,.92);border-radius:16px;padding:12px 18px}.look-pie small{display:block;font-size:12px;color:var(--oro);font-weight:600}.look-pie b{font:500 19px/1.3 var(--display)}
.lk{margin-bottom:20px}.lk>b{display:block;font-weight:600;font-size:15px;margin-bottom:10px}.ops{display:flex;flex-wrap:wrap;gap:8px}
.ops button{min-height:44px;padding:0 17px;border-radius:999px;border:1.5px solid #6B2F78;background:transparent;cursor:pointer;font-size:14.5px;transition:background .2s}.ops button[aria-pressed="true"]{background:#B51D74;border-color:#B51D74;color:#fff}
.galeria .mas{border:1.5px dashed var(--primario);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:14px;font-size:14.5px;line-height:1.4}.galeria .mas span{font:400 44px/1 var(--display);color:var(--primario)}
.promo{background:linear-gradient(120deg,#7A1C8C,#B51D74)}.promo .lead,.promo .nota-m{color:#FFE9F5}.promo h2 em,.promo .eyebrow{color:#FFE0A3}.promo .btn-lleno{background:#17081B}
.promo-grid,.curso-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(34px,5vw,70px);align-items:center}
.ticket{display:grid;grid-template-columns:1.25fr 1fr;background:#17081B;color:#fff;border-radius:22px;transform:rotate(-2.5deg);box-shadow:0 34px 50px -26px rgba(0,0,0,.7)}
.ticket>div{padding:clamp(20px,3vw,32px);display:flex;flex-direction:column;justify-content:center;gap:8px;min-height:180px}.ticket small{color:var(--oro);font-weight:600;font-size:14px}
.tk-a b{font:400 clamp(24px,2.9vw,34px)/1.15 "Kaushan Script",cursive;color:#FF9FD2}.tk-b{border-left:2px dashed #7A3A88}.tk-b strong{font:500 clamp(25px,2.9vw,36px)/1 var(--display);font-variant-numeric:lining-nums}
.temas{list-style:none;margin-bottom:28px}.temas li{padding:9px 0 9px 30px;position:relative;border-bottom:1px solid var(--linea)}.temas li:before{content:"♥";position:absolute;left:2px;color:var(--primario)}
.curso-foto{position:relative}.curso-foto img{border-radius:28px;width:100%}.curso-dato{position:absolute;right:16px;top:16px;background:rgba(23,8,27,.92);border:1px solid var(--oro);border-radius:16px;padding:12px 18px}.curso-dato b{display:block;font:500 24px/1.2 var(--display);color:var(--oro)}.curso-dato span{font-size:14px}
.tips{background:var(--fondo2)}.tips-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(24px,4vw,48px);margin-top:34px}
.tips article{border-top:2px solid var(--primario);padding-top:18px}.tips article i{font:400 34px/1 "Kaushan Script",cursive;color:var(--oro)}.tips h3{font-size:23px;margin:8px 0}.tips p{font-size:15.5px;color:var(--suave)}
.sobre{text-align:center}.sobre p{margin-inline:auto}
.wa{width:52px;height:52px;bottom:18px;right:14px}
@media (prefers-reduced-motion:reduce){.cinta div{animation:none}}
@media (max-width:880px){
 .hero{padding-block:26px 48px}.hero-grid{gap:26px}.hero .fotos{order:-1;max-width:330px;aspect-ratio:1/1.02}.fotos .f1{width:100%}
 .hero p{margin-bottom:22px}.hero h1{margin-bottom:14px}.chips{margin-top:22px}
 .look-grid,.promo-grid,.curso-grid,.tips-grid{grid-template-columns:1fr}
}
@media (max-width:620px){.servs{grid-template-columns:1fr}.serv .info{padding:20px}.serv p{display:block}.serv h3{font-size:25px}.cinta{font-size:19px}section{padding-block:62px}}
</style>'''
r('</style>', css)

js = '''<script>
(function(){
  var $=function(i){return document.getElementById(i)},E={},promo=false;
  var F={"Toda la cabeza":"img/t-cocidas.jpg","Con corazón":"img/t-corazon.jpg","De costado":"img/t-flequillo.jpg","Medio cabello":"img/p11.jpg"};
  function serv(v){var o=$("r-serv").options;for(var i=0;i<o.length;i++)if(o[i].text===v)$("r-serv").selectedIndex=i}
  function txt(){return [E.tipo,E.cantidad,E.ocasion].filter(Boolean).join(" · ")}
  function listo(){return E.tipo&&E.cantidad&&E.ocasion}
  function nota(){var t=[];if(listo())t.push("Diseño: "+E.tipo+". Cantidad de trenzas: "+E.cantidad+". Ocasión: "+E.ocasion);if(promo)t.push("Promo socias: 2 peinados con trenzas x $20.000");$("r-nota").value=t.join(". ")}
  document.querySelectorAll(".ops button").forEach(function(b){b.addEventListener("click",function(){
    var gr=b.getAttribute("data-g"),v=b.getAttribute("data-v");E[gr]=v;
    document.querySelectorAll('.ops button[data-g="'+gr+'"]').forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
    if(gr==="tipo"){$("look-img").src=F[v];$("look-img").alt="Diseño: "+v}
    $("look-res").textContent=txt();$("look-err").textContent="";
  })});
  $("look-btn").addEventListener("click",function(e){
    if(!listo()){e.preventDefault();$("look-err").textContent="Elegí una opción de cada pregunta.";return}
    serv(E.tipo==="Medio cabello"?"Peinados con trenzas":"Trenzas cocidas");nota();
  });
  $("promo-btn").addEventListener("click",function(){promo=true;serv("Peinados con trenzas");nota()});
  /* solo en las capturas: deja un diseño elegido */
  if(window.parent!==window)["Con corazón","Muchas","Una fiesta"].forEach(function(v){document.querySelector('.ops button[data-v="'+v+'"]').click()});
})();
</script>
</body>'''
r('</body>', js)
(B / 'geraldine/index.html').write_text(s, encoding='utf-8')


def b64(m):
    return 'data:image/jpeg;base64,' + base64.b64encode((B / 'geraldine/img' / m.group(1)).read_bytes()).decode()


out = g.DESCARGAS / d['carpeta']
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'PAGINA DE MUESTRA - Trenzas Gerii.html').write_text(re.sub(r'img/([A-Za-z0-9_.-]+\.jpg)', b64, s), encoding='utf-8')


def cap(t):
    i, (f, mo, sec) = t
    u = f"http://127.0.0.1:{g.PUERTO}/captura.html?pag=geraldine&modo={mo}&fondo=EADCF0" + (f"&sec={sec}&y=28" if sec else "")
    subprocess.run([g.EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={os.environ['TEMP']}/geri-edge-{i}",
                    "--virtual-time-budget=9000", "--force-device-scale-factor=2", "--window-size=" + ("520,880" if mo == "tel" else "1366,860"),
                    f"--screenshot={out / (f + '.png')}", u], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)


sv = g.servidor()
try:
    with ThreadPoolExecutor(2) as ex:
        tomas = [t for t in enumerate([('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-arma-tu-diseno', 'tel', 'diseno'), ('4-trabajos', 'tel', 'trabajos'),
                                    ('5-promo-socias', 'tel', 'promo'), ('6-cursos', 'tel', 'cursos'), ('7-turno', 'tel', 'reservar'), ('compu (por si la piden)/compu', 'compu', None)]) if len(sys.argv) < 2 or t[1][0][0] in sys.argv[1]]  # armar.py 14 = solo capturas 1 y 4
        list(ex.map(cap, tomas))
finally:
    sv.shutdown()
print('Listo:', out)
