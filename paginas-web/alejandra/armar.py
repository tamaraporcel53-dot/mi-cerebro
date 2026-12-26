# Muestra de Alejandra, cosmetóloga (Morón). Uso (desde paginas-web): python -I alejandra/armar.py [números de captura]
# Base de la fábrica + guía "¿Qué necesita tu piel?", Sesión de Renovación Facial con voucher y cuidados en casa.
import sys, json, re, base64, pathlib, os, subprocess
from concurrent.futures import ThreadPoolExecutor
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'alejandra/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


r('<link rel="stylesheet"', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gilda+Display&display=swap">\n<link rel="stylesheet"')
r('<span class="eyebrow">Visitanos</span>', '<span class="eyebrow">Contacto</span>')
r('<h3>Dónde estamos</h3>', '<h3>Datos de contacto</h3>')
r('placeholder="Contanos lo que quieras"', 'placeholder="Por ejemplo: alergias, embarazo o tratamientos en curso"')
r('Ver servicios</a>', 'Ver tratamientos</a>')
r('<span class="eyebrow">Servicios</span>', '<span class="eyebrow">Tratamientos</span>')
r('<a href="#servicios">Servicios</a>', '<a href="#servicios">Tratamientos</a>')

G = [('Opaca y con vello fino', 'Dermaplaning', 'derma', 'Retira las células superficiales y el vello fino, y deja la piel suave y pareja.'),
     ('Con poros y grasitud', 'Peeling vegetal', 'peeling', 'Ayuda a limpiar los poros y a retirar las impurezas y la grasitud.'),
     ('Deshidratada', 'Electroporación con ácido hialurónico', 'hialu', 'Ayuda a llevar hidratación a la piel de forma suave.'),
     ('Cansada o con poca firmeza', 'Exosomas', 'exosomas', 'Pensado para la piel opaca o cansada que necesita renovarse.'),
     ('Necesita un descanso', 'ADN de salmón', 'adn', 'Para recuperar la frescura sin cambiar tu expresión.'),
     ('Labios resecos', 'Protocolo Baby Lips', 'labios', 'Nutrición profunda, con el brillo que vos elijas.')]
bot = ''.join(f'<button type="button" data-i="{i}" aria-pressed="false">{x[0]}</button>' for i, x in enumerate(G))
guia = f'''
  <section id="guia" class="guia"><div class="wrap guia-grid">
    <div><span class="eyebrow">Guía rápida</span><h2>¿Qué necesita <em>tu piel</em>?</h2>
      <p class="lead" style="margin:14px 0 24px">Tocá cómo la sentís hoy y te muestro por dónde empezar.</p><div class="ops" id="g-ops">{bot}</div></div>
    <div class="g-res" aria-live="polite"><img id="g-img" src="img/derma.jpg" alt=""><div><small>Te puede servir</small><h3 id="g-nom"></h3><p id="g-txt"></p>
      <a class="btn btn-lleno btn-sm" id="g-btn" href="#reservar">Pedir turno</a><p class="nota-m">Es una orientación. Lo definimos juntas cuando vea tu piel.</p></div></div>
  </div></section>
'''
r('<section id="servicios">', guia + '<section id="servicios">')
P = [('Peeling vegetal', 'Limpia los poros y prepara la piel.'), ('Limpieza ultrasónica', 'Retira impurezas y da luminosidad.'),
     ('Electroporación con ácido hialurónico', 'Hidratación con una técnica suave.'), ('Máscara LED de fototerapia', 'Luz para revitalizar la piel.'),
     ('Máscara hidroplástica de cereza', 'Un cierre fresco que ayuda a retener la humedad.')]
ses = f'''
  <section id="sesion" class="sesion"><div class="wrap ses-grid">
    <div class="ses-foto"><img src="img/led.jpg" alt="Sesión con máscara LED de fototerapia"></div>
    <div><span class="eyebrow">Sesión completa</span><h2>Renovación facial en <em>5 pasos</em></h2>
      <ol class="pasos">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in P)}</ol>
      <div class="hero-cta"><a class="btn btn-lleno" id="ses-btn" href="#reservar">Pedir esta sesión</a><a class="btn" data-consulta="el voucher de regalo de la Sesión de Renovación Facial" href="#">Regalar un voucher</a></div></div>
  </div></section>
'''
casa = '''
  <section id="cuidados" class="casa"><div class="wrap">
    <span class="eyebrow">En casa</span><h2>El cuidado de la piel es <em>trabajo en equipo</em></h2>
    <div class="casa-grid"><article><h3>Tomá agua</h3><p>Suficiente y todos los días. La hidratación también empieza por dentro.</p></article>
    <article><h3>Usá protector solar</h3><p>Todos los días, también cuando está nublado.</p></article>
    <article><h3>Sé constante</h3><p>Los pequeños hábitos sostienen y potencian lo que hacemos en el gabinete.</p></article></div></div></section>
'''
r('<section class="sobre" id="nosotros">', ses + casa + '<section class="sobre" id="nosotros">')
r('<li><a href="#nosotros">', '<li><a href="#guia">Tu piel</a></li><li><a href="#sesion">Sesión completa</a></li><li><a href="#nosotros">')
r('<option>Quiero que me asesoren</option>', '<option>Sesión de Renovación Facial</option><option>Quiero que me asesores</option>')

css = '''
:root{--suave:#5F5A4F}
h1,h2,h3,.logo b{font-family:"Gilda Display",Georgia,serif;font-weight:400}
h1 em,h2 em{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:500;font-size:1.08em;color:#A2563F}
.menu{gap:20px}.fotos{aspect-ratio:1/1.12}.fotos .f1{width:84%;height:100%;border-radius:220px 220px 24px 24px}
.serv figure{aspect-ratio:1}.serv ul:empty{display:none}.serv p{flex:1}.serv h3{line-height:1.2}
.nota-m{font-size:13.5px;color:#6A665B;font-style:italic;margin-top:14px}
.guia{background:#3C4229;color:#FBF6F0}.guia .eyebrow{color:#E9C6B6}.guia h2 em{color:#F0BFAC}.guia .lead{color:#DEDCCB}
.guia-grid,.ses-grid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,70px);align-items:center}
.ops{display:flex;flex-wrap:wrap;gap:9px}.ops button{min-height:46px;padding:0 18px;border-radius:999px;border:1.5px solid #8B9170;background:transparent;color:inherit;font:inherit;font-size:15px;cursor:pointer;transition:background .2s}
.ops button[aria-pressed="true"]{background:#F0D3C6;border-color:#F0D3C6;color:#2F2D26}
.g-res{background:#FCF9F6;color:#2F2D26;border-radius:24px;overflow:hidden;display:grid;grid-template-columns:.8fr 1fr}.g-res img{width:100%;height:100%;object-fit:cover;min-height:300px}
.g-res>div{padding:26px}.g-res small{color:#A2563F;font-weight:600;font-size:13.5px}.g-res h3{font-size:25px;line-height:1.2;margin:6px 0 10px}.g-res p{font-size:15.5px}.g-res .btn{margin-top:18px}.g-res .nota-m{font-size:13px}
.sesion{background:var(--fondo2)}.ses-foto img{width:100%;aspect-ratio:1/1.05;object-fit:cover;border-radius:24px}
.pasos{list-style:none;counter-reset:p;margin:22px 0 28px}.pasos li{counter-increment:p;position:relative;padding:12px 0 12px 48px;border-bottom:1px solid #DFCDC3}
.pasos li:before{content:counter(p);position:absolute;left:0;top:13px;width:32px;height:32px;border-radius:50%;background:#5A6140;color:#fff;display:grid;place-items:center;font-size:15px}
.pasos b{display:block;font-weight:600}.pasos span{font-size:15px;color:#5F5A4F}
.casa-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(24px,4vw,48px);margin-top:32px}.casa article{border-top:2px solid #C98A73;padding-top:16px}.casa h3{font-size:23px;margin-bottom:8px}.casa p{color:#5F5A4F}
.sobre{text-align:center;background:var(--fondo2)}.sobre p{margin-inline:auto}
.wa{width:52px;height:52px;bottom:18px;right:14px}
@media (max-width:880px){.hero{padding-block:26px 48px}.hero-grid{gap:26px}.hero .fotos{order:-1;max-width:320px;aspect-ratio:1/1.05}.fotos .f1{width:100%}.hero p{margin-bottom:22px}.chips{margin-top:22px}
 .guia-grid,.ses-grid,.casa-grid{grid-template-columns:1fr}}
@media (max-width:620px){.servs{grid-template-columns:1fr}.serv .info{padding:20px}.serv p{display:block}.serv h3{font-size:25px}section{padding-block:60px}
 .g-res{grid-template-columns:1fr}.g-res img{min-height:0;height:190px;object-position:50% 40%}.g-res>div{padding:20px}}
</style>'''
r('</style>', css)
js = '<script>\n(function(){var G=' + json.dumps([[a, b, f'img/{c}.jpg', t] for a, b, c, t in G], ensure_ascii=False) + ''';
  var $=function(i){return document.getElementById(i)},act=0,bs=document.querySelectorAll("#g-ops button");
  function serv(v){var o=$("r-serv").options;for(var i=0;i<o.length;i++)if(o[i].text===v)$("r-serv").selectedIndex=i}
  function ver(i){act=i;$("g-img").src=G[i][2];$("g-img").alt=G[i][1];$("g-nom").textContent=G[i][1];$("g-txt").textContent=G[i][3];bs.forEach(function(b,j){b.setAttribute("aria-pressed",j===i?"true":"false")})}
  bs.forEach(function(b,i){b.addEventListener("click",function(){ver(i)})});ver(0);
  $("g-btn").addEventListener("click",function(){serv(G[act][1]);$("r-nota").value="Siento la piel así: "+G[act][0].toLowerCase()});
  document.querySelectorAll("[data-servicio],#ses-btn").forEach(function(b){b.addEventListener("click",function(){if($("r-nota").value.indexOf("Siento la piel así")===0)$("r-nota").value=""})});
  $("ses-btn").addEventListener("click",function(){serv("Sesión de Renovación Facial")});
})();
</script>
</body>'''
r('</body>', js)
(B / 'alejandra/index.html').write_text(s, encoding='utf-8')
b64 = lambda m: 'data:image/jpeg;base64,' + base64.b64encode((B / 'alejandra/img' / m.group(1)).read_bytes()).decode()
out = g.DESCARGAS / d['carpeta']
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'PAGINA DE MUESTRA - Alejandra Cosmetologa.html').write_text(re.sub(r'img/([A-Za-z0-9_.-]+\.jpg)', b64, s), encoding='utf-8')


def cap(t):
    i, (f, mo, sec) = t
    u = f"http://127.0.0.1:{g.PUERTO}/captura.html?pag=alejandra&modo={mo}&fondo=EADCD3" + (f"&sec={sec}&y=28" if sec else "")
    subprocess.run([g.EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={os.environ['TEMP']}/ale-edge-{i}",
                    "--virtual-time-budget=9000", "--force-device-scale-factor=2", "--window-size=" + ("520,880" if mo == "tel" else "1366,860"),
                    f"--screenshot={out / (f + '.png')}", u], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)


sv = g.servidor()
try:
    T = [('1-inicio', 'tel', None), ('2-tu-piel', 'tel', 'guia'), ('3-tratamientos', 'tel', 'servicios'), ('4-sesion-completa', 'tel', 'sesion'),
         ('5-cuidados', 'tel', 'cuidados'), ('6-turno', 'tel', 'reservar'), ('compu (por si la piden)/compu', 'compu', None)]
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(cap, [t for t in enumerate(T) if len(sys.argv) < 2 or t[1][0][0] in sys.argv[1]]))
finally:
    sv.shutdown()
print('Listo:', out)
