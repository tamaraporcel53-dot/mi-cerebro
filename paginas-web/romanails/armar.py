# Arma la muestra de Roma Nails. Uso (desde paginas-web): python -I romanails/armar.py
# Base de la fábrica + extras: cinta animada, test "¿Qué uñas van con vos?", sección de cursos y link a su agenda online.
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g

d = json.loads((B / 'romanails/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


# 1) Cinta animada debajo del inicio
frases = ['Uñitas lindas', 'Chismecito', 'Mate', 'Nail art a mano', 'Personajes', 'Glitter y reflectivos', 'Cursos y talleres']
items = ''.join(f'<span>{f}</span><i>✦</i>' for f in frases)
r('</section>', '</section>\n  <div class="cinta" aria-hidden="true"><div>' + items * 3 + '</div></div>')

# 2) Test "¿Qué uñas van con vos?" antes de los trabajos
preguntas = [
    ('¿Cómo es tu onda?', [('Divertida y colorida', 'pers'), ('Rockera', 'art'), ('Fiestera', 'glit'), ('Natural', 'del')]),
    ('¿Para cuándo las querés?', [('Para una fiesta', 'glit'), ('Para todos los días', 'del'), ('Para sorprender', 'art'), ('Para una fecha especial', 'pers')]),
    ('¿Qué te gusta más?', [('Brillo', 'glit'), ('Dibujos', 'art'), ('Personajes', 'pers'), ('Algo finito', 'del')]),
]
qhtml = ''
for i, (p, ops) in enumerate(preguntas):
    bots = ''.join(f'<button type="button" data-q="{i}" data-v="{v}">{t}</button>' for t, v in ops)
    qhtml += f'<div class="q"><b>{i + 1}. {p}</b><div class="ops">{bots}</div></div>'
test = f'''
  <section id="test" class="test"><div class="wrap">
    <div class="head"><div><span class="eyebrow">Test</span><h2>¿Qué uñas van <em>con vos?</em></h2></div><p class="lead">Respondé 3 preguntitas y te digo qué diseño es para vos.</p></div>
    <div class="test-caja">{qhtml}
      <div class="res" id="res" hidden><img id="res-img" alt=""><div><small>Tus uñas ideales son</small><h3 id="res-nom"></h3><p id="res-txt"></p><a class="btn btn-lleno" href="#reservar" id="res-btn">¡Las quiero!</a></div></div>
    </div>
  </div></section>
'''
r('  <section id="trabajos">', test + '  <section id="trabajos">')

# 3) Cursos y talleres después de "Sobre mí"
cursos = '''
  <section id="cursos" class="cursos"><div class="wrap">
    <div class="head"><div><span class="eyebrow">Cursos y talleres</span><h2>Aprendé <em>conmigo</em></h2></div><p class="lead">Para pintar tus propias uñas o para arrancar a trabajar de esto.</p></div>
    <div class="cur-grid">
      <article class="cur"><span class="tag">Presencial</span><h3>En mi espacio</h3><p>Practicás conmigo al lado, con materiales y todas tus dudas resueltas en el momento.</p><a class="btn btn-lleno btn-sm" href="#" data-consulta="el curso presencial">Quiero info</a></article>
      <article class="cur"><span class="tag">Virtual</span><h3>Desde tu casa</h3><p>Aprendés a tu ritmo, estés donde estés, desde el celu o la compu.</p><a class="btn btn-lleno btn-sm" href="#" data-consulta="el curso virtual">Quiero info</a></article>
    </div>
  </div></section>
'''
r('  <section class="alt" id="visitanos">', cursos + '  <section class="alt" id="visitanos">')
r('<li><a href="#nosotros">Sobre mí</a></li>', '<li><a href="#test">Test</a></li><li><a href="#nosotros">Sobre mí</a></li><li><a href="#cursos">Cursos</a></li>')

# 4) Agenda online en "Pedí tu turno"
r('<section id="reservar">', '<section id="reservar"><div class="wrap"><div class="agenda-aviso"><span>¿Preferís elegir el horario vos?</span> <a href="https://agendam.com.ar/RomaNails" target="_blank" rel="noopener">Reservá en mi agenda online →</a></div></div>')

css = '''
.cinta{background:var(--primario);color:#fff;border-block:2px solid var(--texto);overflow:hidden;white-space:nowrap;padding:12px 0;font:400 22px var(--display)}
.cinta div{display:inline-flex;gap:22px;animation:cinta 28s linear infinite}.cinta i{font-style:normal;color:#FFE27A}
@keyframes cinta{to{transform:translateX(-33.333%)}}
@media (prefers-reduced-motion:reduce){.cinta div{animation:none}}
.test-caja{background:#fff;border:2px solid var(--texto);border-radius:var(--radio);box-shadow:8px 8px 0 var(--primario);padding:26px;display:grid;gap:22px}
.q b{display:block;font-size:18px;margin-bottom:10px}.ops{display:flex;flex-wrap:wrap;gap:10px}
.ops button{font:500 15px var(--texto-f);padding:10px 16px;border-radius:999px;border:2px solid var(--texto);background:var(--fondo);color:var(--texto);cursor:pointer;min-height:44px;transition:transform .15s}
.ops button:hover{transform:translateY(-2px)}.ops button.on{background:var(--primario);color:#fff;box-shadow:3px 3px 0 var(--texto)}
.res{display:grid;grid-template-columns:150px 1fr;gap:20px;align-items:center;background:var(--fondo2);border-radius:18px;padding:18px;border:2px dashed var(--primario)}
.res img{width:150px;height:150px;object-fit:cover;border-radius:16px;border:2px solid var(--texto)}
.res small{text-transform:uppercase;letter-spacing:.12em;font-size:12px;color:var(--primario);font-weight:700}.res h3{font-size:28px;margin:4px 0 6px}.res p{margin-bottom:12px}
.cur-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.cur{background:#fff;border:2px solid var(--texto);border-radius:var(--radio);padding:28px;box-shadow:6px 6px 0 var(--fondo2);display:flex;flex-direction:column;align-items:flex-start;gap:10px}
.cur .tag{background:var(--texto);color:#fff;border-radius:999px;padding:4px 14px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.cur h3{font-size:28px}.cur p{color:var(--suave)}.cur .btn{margin-top:auto}
.agenda-aviso{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;text-align:center;background:#fff;border:2px solid var(--texto);border-radius:999px;padding:14px 22px;margin:0 auto 34px;max-width:560px;box-shadow:4px 4px 0 var(--primario);font-size:15.5px}
.agenda-aviso a{color:var(--primario);font-weight:700;text-decoration:underline}
@media (max-width:760px){.cur-grid{grid-template-columns:1fr}.res{grid-template-columns:1fr}.res img{width:100%;height:200px}.test-caja{padding:20px;box-shadow:6px 6px 0 var(--primario)}.cinta{font-size:19px}}
</style>'''
r('</style>', css)

js = '''<script>
(function(){
  var R={art:["Nail art a mano alzada","Pintadas a mano, uña por uña. Un diseño que no tiene nadie más.","img/p03.jpg"],
         pers:["Personajes y temáticas","Tus personajes favoritos en tus uñas, para que te miren todo el tiempo.","img/p02.jpg"],
         glit:["Glitter y reflectivos","Brillo que se nota de lejos. Ideales para salir y para las fiestas.","img/v07.jpg"],
         del:["Delicadas y francesitas","Tonos suaves y detalles finitos, para llevar todos los días.","img/p11.jpg"]};
  var elegido={};
  document.querySelectorAll(".ops button").forEach(function(b){b.addEventListener("click",function(){
    var q=b.getAttribute("data-q");elegido[q]=b.getAttribute("data-v");
    document.querySelectorAll('.ops button[data-q="'+q+'"]').forEach(function(x){x.classList.toggle("on",x===b)});
    if(Object.keys(elegido).length<3)return;
    var c={};Object.keys(elegido).forEach(function(k){c[elegido[k]]=(c[elegido[k]]||0)+1});
    var gan=elegido[2];Object.keys(c).forEach(function(k){if(c[k]>=2)gan=k});
    var r=R[gan];document.getElementById("res-nom").textContent=r[0];document.getElementById("res-txt").textContent=r[1];
    var im=document.getElementById("res-img");im.src=r[2];im.alt=r[0];
    var box=document.getElementById("res");box.hidden=false;box.setAttribute("data-serv",r[0]);
  })});
  document.getElementById("res-btn").addEventListener("click",function(){
    var s=document.getElementById("r-serv"),v=document.getElementById("res").getAttribute("data-serv");
    if(s){for(var i=0;i<s.options.length;i++){if(s.options[i].text===v){s.selectedIndex=i}}s.dispatchEvent(new Event("change"))}
  });
  /* solo para las capturas de muestra (página dentro de un marco): deja el test respondido */
  if(window.parent!==window){["0","1","2"].forEach(function(q,i){var v=["pers","pers","art"][i];var b=document.querySelector('.ops button[data-q="'+q+'"][data-v="'+v+'"]');if(b)b.click()})}
})();
</script>
</body>'''
r('</body>', js)

(B / 'romanails/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / d['carpeta']
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'PAGINA DE MUESTRA - Roma Nails.html').write_text(g.archivo_unico(s, B / 'romanails/img'), encoding='utf-8')
sv = g.servidor()
try:
    for f, m, sec, y in (('1-inicio', 'tel', None, 0), ('2-servicios', 'tel', 'servicios', 0), ('3-test', 'tel', 'test', 0), ('4-test-resultado', 'tel', 'test', 800),
                         ('5-trabajos', 'tel', 'trabajos', 0), ('6-cursos', 'tel', 'cursos', 0), ('7-turno', 'tel', 'reservar', 0),
                         ('compu (por si la piden)/compu', 'compu', None, 0), ('compu (por si la piden)/compu-test', 'compu', 'test', 0)):
        g.captura(str(out / (f + '.png')), 'romanails', m, sec, y)
finally:
    sv.shutdown()
print('Listo:', out)
