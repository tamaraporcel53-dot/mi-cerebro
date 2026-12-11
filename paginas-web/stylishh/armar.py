# Arma Stylishh Nails: plantilla + más onda + tarjeta de puntos (como Beauty Store). Uso (desde paginas-web): python -I stylishh/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'stylishh/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b, n=1):
    global s
    assert a in s, a
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)


r('family=Jost', 'family=Great+Vibes&family=Jost')
r('</style>', '''.logo b{font-family:"Great Vibes",cursive!important;font-weight:400!important;font-size:31px!important;color:var(--primario)}footer .logo b{color:#fff}
.hero{background:radial-gradient(120% 90% at 85% 10%,#F7D3E2 0%,transparent 60%),linear-gradient(160deg,#FFF7FA,#F8E1EB)}
h1 em,h2 em{font-family:"Great Vibes",cursive;font-style:normal;font-size:1.18em;letter-spacing:0}
.cinta{background:var(--primario);color:#fff;overflow:hidden;padding:16px 0;white-space:nowrap}
.cinta div{display:inline-block;animation:correr 26s linear infinite;font:500 15px var(--texto-f);letter-spacing:.22em;text-transform:uppercase}
.cinta span{margin:0 22px;color:#FAD9E7}
@keyframes correr{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.cinta div{animation:none}}
.serv{border-top:4px solid var(--primario);box-shadow:0 18px 40px -26px rgba(110,50,80,.4)}
#puntos{background:var(--oscuro);color:#fff}
#puntos .eyebrow{color:#F2B8D0}#puntos h2 em{color:#F6CADC}#puntos .lead{color:#F1DDE7;margin:14px 0 22px}
.puntos-grid{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(30px,5vw,70px);align-items:center}
.pasos-m{list-style:none;display:grid;gap:14px;margin:0 0 28px}
.pasos-m li{display:flex;gap:14px;align-items:flex-start;font-size:16.5px}
.pasos-m b{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#F2B8D0,#C9719A);color:var(--oscuro);font-weight:600}
#puntos .btn{background:#F2B8D0;border-color:#F2B8D0;color:var(--oscuro)}
.tarjeta{background:linear-gradient(140deg,#5E2C47,#3B1A2C);border:1px solid #D58FB0;border-radius:26px;padding:clamp(22px,3.5vw,36px);box-shadow:0 30px 60px -30px #000}
.t-top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:24px}
.t-top b{font:400 clamp(34px,4.6vw,46px)/1 "Great Vibes",cursive;color:#F6CADC}
.t-top span{font:500 11px var(--texto-f);letter-spacing:.18em;text-transform:uppercase;color:#F1DDE7}
.sellitos{list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(8px,1.4vw,14px)}
.sellitos li{position:relative;aspect-ratio:1;border:1.5px dashed rgba(242,184,208,.6);border-radius:50%;display:grid;place-items:center;font:500 clamp(18px,2.4vw,24px) var(--display);color:#F6CADC}
.sellitos li.on{background:linear-gradient(135deg,#F6CADC,#C9719A);border:0;color:rgba(59,26,44,.4)}
.sellitos li.on::before,.sellitos li.on::after{content:"";position:absolute;left:20%;top:calc(50% - 1.5px);width:60%;height:3px;border-radius:3px;background:#3B1A2C;transform:rotate(45deg)}
.sellitos li.on::after{transform:rotate(-45deg)}
.p-estado{margin-top:20px;text-align:center;font-size:15.5px;color:#F1DDE7}
@media(max-width:880px){.puntos-grid{grid-template-columns:1fr}}
</style>''')

items = ['Semipermanente', 'Kapping', 'Soft gel', 'Press on nails', 'Lobos']
linea = ''.join(f'{t}<span>✦</span>' for t in items) * 4
r('<section id="servicios">', f'<div class="cinta" aria-hidden="true"><div>{linea}</div></div>\n  <section id="servicios">')

r('<section id="trabajos">', '''<section id="puntos"><div class="wrap puntos-grid"><div>
        <span class="eyebrow" id="puntos-ojo">Tarjeta de puntos</span>
        <h2>Tus turnos <em>suman</em></h2>
        <p class="lead">Con cada turno te marco un sello. Cuando completás los 10, tenés un descuento en tu próximo turno.</p>
        <ol class="pasos-m">
          <li><b>1</b><span>Pedime tu tarjeta y te doy tu código.</span></li>
          <li><b>2</b><span>Cuando pidas turno, poné tu código.</span></li>
          <li><b>3</b><span>Con cada turno te marco un sello.</span></li>
          <li><b>4</b><span>Completá los 10 y usá tu descuento.</span></li>
        </ol>
        <a class="btn" href="#" data-consulta="mi tarjeta de puntos">Quiero mi tarjeta</a>
      </div>
      <div class="tarjeta"><div class="t-top"><b>Stylishh</b><span>Ejemplo</span></div><ul class="sellitos" id="sellitos" aria-hidden="true"></ul><p class="p-estado">Así se ve una tarjeta con 3 sellos</p></div>
    </div></section>
  <section id="tienda"><div class="wrap"><div class="tienda-box">
      <div><span class="eyebrow" id="tienda-ojo">Mi tienda online</span>
        <h2>Llevate tu <em>makeup</em></h2>
        <p class="lead">Además de las uñas, tengo mi tienda de maquillaje. Mirá los productos y comprá desde casa.</p></div>
      <a class="btn" href="https://stylishhmakeup.empretienda.com.ar" target="_blank" rel="noopener">Ir a la tienda</a>
    </div></div></section>
  <section id="trabajos">''')
r('</style>', '''#tienda{background:var(--fondo2);padding-top:clamp(50px,7vw,80px);padding-bottom:clamp(50px,7vw,80px)}
.tienda-box{display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap;border:1.5px solid var(--primario);border-radius:26px;padding:clamp(24px,4vw,44px);background:#fff}
.tienda-box .lead{margin-top:10px;max-width:520px}
</style>''')
r('<li><a href="#trabajos">', '<li><a href="#puntos">Tarjeta</a></li><li><a href="#trabajos">')
r('  /* Reserva */', '''  /* Tarjeta de puntos (ejemplo) */
  (function(){var u=$("#sellitos");for(var i=1;i<=10;i++){var l=document.createElement("li");l.textContent=i;if(i<=3)l.className="on";u.appendChild(l)}})();

  /* Reserva */''')

(B / 'stylishh/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / d['carpeta']
for f in out.glob('*.png'):
    f.unlink()
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'pagina-completa-StylishhNails.html').write_text(g.archivo_unico(s, B / 'stylishh/img'), encoding='utf-8')
viejo = out / 'pagina-completa-StylishhNails-viejo.html'
if viejo.exists():
    viejo.unlink()
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-tarjeta-de-puntos', 'tel', 'puntos-ojo'),
                  ('4-tienda', 'tel', 'tienda-ojo'), ('5-trabajos', 'tel', 'trabajos'), ('6-turno', 'tel', 'reservar'), ('compu (por si la piden)/compu', 'compu', None)):
    g.captura(str(out / (f + '.png')), 'stylishh', m, sec)
sv.shutdown()
print(sorted(p.name for p in out.rglob('*') if p.is_file()))
