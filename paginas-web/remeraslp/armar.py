# Arma Remeras Personalizadas LP (turnos -> pedidos con talle y cantidad). Uso (desde paginas-web): python -I remeraslp/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'remeraslp/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b, todos=False):
    global s
    assert a in s, a
    s = s.replace(a, b) if todos else s.replace(a, b, 1)


r('<span class="eyebrow">Servicios</span>', '<span class="eyebrow">Remeras</span>')
r('<a href="#servicios" class="btn">Ver servicios</a>', '<a href="#servicios" class="btn">Ver remeras</a>')
r('<a href="#servicios">Servicios</a>', '<a href="#servicios">Remeras</a></li><li><a href="#como">Cómo pedir</a>')
r('<span class="eyebrow">Turnos</span>', '<span class="eyebrow">Pedidos</span>')
r('<span class="eyebrow">Visitanos</span>', '<span class="eyebrow">Contacto</span>')
r('<h3>Dónde estamos</h3>', '<h3>Datos</h3>')
r('">Reservar</a>', '">Pedir</a>', todos=True)
r('¿Qué te querés hacer?', '¿Qué remera querés?')
r('Quiero que me asesoren', 'Otra cosa (te cuento abajo)')
r('¿Qué día te queda bien?', '¿Para qué día la necesitás?')
# cantidad en lugar de franja horaria
r('¿En qué momento del día?', '¿Cuántas remeras?')
for v, n in (('Mañana', '1'), ('Mediodía', '2 a 5'), ('Tarde', 'Más de 5')):
    r(f'data-f="{v}" aria-pressed="false">{v}</button>', f'data-f="{n}" aria-pressed="false">{n}</button>')
r('Elegí mañana, mediodía o tarde.', 'Elegí cuántas remeras querés.')
r('<div class="campo"><label for="r-nombre">', '<div class="campo"><label for="r-talle">Talle o talles</label><input id="r-talle" placeholder="Por ejemplo: 2 M y 1 L"></div><div class="campo"><label for="r-nombre">')
r('Contanos lo que quieras', 'La frase, el color o la idea que tenés')
i = s.index('var t=CONFIG.saludo+" Soy "'); j = s.index('\n', i)
s = s[:i] + r'''var ta=$("#r-talle").value.trim();
    var t=CONFIG.saludo+" Soy "+nom+" y quiero hacer un pedido:\nRemera: "+$("#r-serv").value+"\nCantidad: "+franja+(ta?"\nTalle: "+ta:"")+"\nPara el: "+DIAS[d.getDay()]+" "+d.getDate()+"/"+(d.getMonth()+1)+(no?"\nDetalle: "+no:"")+"\nAhora te mando la imagen.";''' + s[j:]
r('data-consulta="un turno"', 'data-consulta="una remera personalizada"')
r('Ver más en @remeraspersonalizadas.laplata', 'Ver más en Instagram')
pasos = [('1', 'Mandanos la idea', 'La imagen o la frase que querés estampar.'), ('2', 'Elegí modelo y talle', 'Y cuántas necesitás.'),
         ('3', 'Coordinamos la entrega', 'Día, horario y forma de entrega.'), ('4', 'Aboná como prefieras', 'Efectivo, Cuenta DNI, Mercado Pago o transferencia.')]
li = ''.join(f'<li><b>{a}</b><div><h3>{b}</h3><p>{c}</p></div></li>' for a, b, c in pasos)
r('<section id="trabajos">', f'<section class="alt" id="como"><div class="wrap"><span class="eyebrow">Cómo pedir</span><h2>Tu remera en <em>4 pasos</em></h2><ol class="pasos">{li}</ol></div></section><section id="trabajos">')
r('</style>', '''.serv .info p{display:block!important}
.pasos{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}
.pasos li{display:flex;gap:16px;background:var(--fondo);border:1px solid var(--linea);border-radius:18px;padding:18px}
.pasos b{flex:none;width:42px;height:42px;border-radius:50%;background:var(--primario);color:#fff;display:grid;place-items:center;font-size:18px}
.pasos h3{font-size:18px;margin:0 0 4px}.pasos p{margin:0;font-size:15px;color:var(--suave)}
.hero .antetitulo{display:none}
@media (max-width:880px){.hero{padding-top:22px}.hero-grid>.fotos{order:-1;max-width:290px}.hero h1{font-size:36px;margin-bottom:14px}.hero p{font-size:16.5px;margin-bottom:20px}}
@media (max-width:620px){.hero-cta .btn{padding-left:18px;padding-right:18px;font-size:14px}}
.lista b{text-align:right;overflow-wrap:anywhere}
</style>''')
(B / 'remeraslp/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / d['carpeta']
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'pagina-completa-Remeras.html').write_text(g.archivo_unico(s, B / 'remeraslp/img'), encoding='utf-8')
sv = g.servidor()
try:
    for f, m, sec in (('1-inicio', 'tel', None), ('2-remeras', 'tel', 'servicios'), ('3-como-pedir', 'tel', 'como'),
                      ('4-trabajos', 'tel', 'trabajos'), ('5-pedido', 'tel', 'reservar'), ('6-contacto', 'tel', 'visitanos'), ('compu (por si la piden)/compu', 'compu', None)):
        g.captura(str(out / (f + '.png')), 'remeraslp&fondo=DCE6E9', m, sec)
finally:
    sv.shutdown()
print('Listo:', out)
