# Arma Nirá Lash Studio: plantilla + más onda + tarjeta de puntos (como Beauty Store). Uso (desde paginas-web): python -I niralash/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'niralash/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b, n=1):
    global s
    assert a in s, a
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)


r('family=Jost', 'family=Great+Vibes&family=Jost')
r('</style>', '''.logo b{font-family:"Great Vibes",cursive!important;font-weight:400!important;font-size:31px!important;color:var(--primario)}footer .logo b{color:#fff}
.hero{background:radial-gradient(120% 90% at 85% 10%,#F3D9CC 0%,transparent 60%),linear-gradient(160deg,#FFF8F4,#F7E4DA)}
h1 em,h2 em{font-family:"Great Vibes",cursive;font-style:normal;font-size:1.18em;letter-spacing:0}
.cinta{background:var(--primario);color:#fff;overflow:hidden;padding:16px 0;white-space:nowrap}
.cinta div{display:inline-block;animation:correr 26s linear infinite;font:500 15px var(--texto-f);letter-spacing:.22em;text-transform:uppercase}
.cinta span{margin:0 22px;color:#F6DCCD}
@keyframes correr{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.cinta div{animation:none}}
.serv{border-top:4px solid var(--primario);box-shadow:0 18px 40px -26px rgba(90,50,35,.45)}
#puntos{background:var(--oscuro);color:#fff}
#puntos .eyebrow{color:#E9BFA8}#puntos h2 em{color:#F0C9B4}#puntos .lead{color:#EADBD3;margin:14px 0 22px}
.puntos-grid{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(30px,5vw,70px);align-items:center}
.pasos-m{list-style:none;display:grid;gap:14px;margin:0 0 28px}
.pasos-m li{display:flex;gap:14px;align-items:flex-start;font-size:16.5px}
.pasos-m b{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#E9BFA8,#B9826A);color:var(--oscuro);font-weight:600}
#puntos .btn{background:#E9BFA8;border-color:#E9BFA8;color:var(--oscuro)}
.tarjeta{background:linear-gradient(140deg,#4A3630,#2B1F1B);border:1px solid #C99A82;border-radius:26px;padding:clamp(22px,3.5vw,36px);box-shadow:0 30px 60px -30px #000}
.t-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:24px}
.t-top b{font:400 clamp(34px,4.6vw,46px)/1 "Great Vibes",cursive;color:#F0C9B4}
.t-top span{font:500 11px var(--texto-f);letter-spacing:.18em;text-transform:uppercase;color:#EADBD3}
.sellitos{list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(8px,1.4vw,14px)}
.sellitos li{position:relative;aspect-ratio:1;border:1.5px dashed rgba(233,191,168,.6);border-radius:50%;display:grid;place-items:center;font:500 clamp(18px,2.4vw,24px) var(--display);color:#F0C9B4}
.sellitos li.on{background:linear-gradient(135deg,#F0C9B4,#B9826A);border:0;color:rgba(43,31,27,.4)}
.sellitos li.on::before,.sellitos li.on::after{content:"";position:absolute;left:20%;top:calc(50% - 1.5px);width:60%;height:3px;border-radius:3px;background:#2B1F1B;transform:rotate(45deg)}
.sellitos li.on::after{transform:rotate(-45deg)}
.p-estado{margin-top:20px;text-align:center;font-size:15.5px;color:#EADBD3}
@media(max-width:880px){.puntos-grid{grid-template-columns:1fr}}.wa{display:none}
</style>''')

items = ['Lifting de pestañas', 'Laminado de cejas', 'Berazategui', 'Tu mirada, natural']
linea = ''.join(f'{t}<span>✦</span>' for t in items) * 4
r('<section id="servicios">', f'<div class="cinta" aria-hidden="true"><div>{linea}</div></div>\n  <section id="servicios">')

r('<section id="trabajos">', '''<section id="puntos"><div class="wrap puntos-grid"><div>
        <span class="eyebrow" id="puntos-ojo">Tarjeta de puntos</span>
        <h2>Tus turnos <em>suman</em></h2>
        <p class="lead">Con cada turno te marcamos un sello. Cuando completás los 10, tenés un descuento en tu próximo turno.</p>
        <ol class="pasos-m">
          <li><b>1</b><span>Pedinos tu tarjeta y te damos tu código.</span></li>
          <li><b>2</b><span>Cuando pidas turno, poné tu código.</span></li>
          <li><b>3</b><span>Con cada turno te marcamos un sello.</span></li>
          <li><b>4</b><span>Completá los 10 y usá tu descuento.</span></li>
        </ol>
        <a class="btn" href="#" data-consulta="mi tarjeta de puntos">Quiero mi tarjeta</a>
      </div>
      <div class="tarjeta"><div class="t-top"><b>Nirá</b><span>Ejemplo</span></div><ul class="sellitos" id="sellitos" aria-hidden="true"></ul><p class="p-estado">Así se ve una tarjeta con 3 sellos</p></div>
    </div></section>
  <section id="trabajos">''')
r('<li><a href="#trabajos">', '<li><a href="#puntos">Tarjeta</a></li><li><a href="#trabajos">')
r('  /* Reserva */', '''  /* Tarjeta de puntos (ejemplo) */
  (function(){var u=$("#sellitos");for(var i=1;i<=10;i++){var l=document.createElement("li");l.textContent=i;if(i<=3)l.className="on";u.appendChild(l)}})();

  /* Reserva */''')

(B / 'niralash/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / d['carpeta']
for f in out.glob('*.png'):
    f.unlink()
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'pagina-completa-NiraLashStudio.html').write_text(g.archivo_unico(s, B / 'niralash/img'), encoding='utf-8')
viejo = out / 'pagina-completa-NirLashStudio.html'
if viejo.exists():
    viejo.unlink()
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-tarjeta-de-puntos', 'tel', 'puntos-ojo'),
                  ('4-trabajos', 'tel', 'trabajos'), ('5-turno', 'tel', 'reservar'), ('compu (por si la piden)/compu', 'compu', None)):
    g.captura(str(out / (f + '.png')), 'niralash', m, sec)
sv.shutdown()
print(sorted(p.name for p in out.rglob('*') if p.is_file()))
