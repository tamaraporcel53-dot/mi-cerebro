# Arma Dulce Flor (pastelería: turnos -> pedidos). Uso (desde paginas-web): python -I dulceflor/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'dulceflor/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b, todos=False):
    global s
    assert a in s, a
    s = s.replace(a, b) if todos else s.replace(a, b, 1)


r('<span class="eyebrow">Servicios</span>', '<span class="eyebrow">Productos</span>')
r('<a href="#servicios" class="btn">Ver servicios</a>', '<a href="#servicios" class="btn">Ver productos</a>')
r('<a href="#servicios">Servicios</a>', '<a href="#servicios">Productos</a>', todos=True)
r('<span class="eyebrow">Trabajos</span>', '<span class="eyebrow">Galería</span>')
r('<span class="eyebrow">Turnos</span>', '<span class="eyebrow">Pedidos</span>')
r('¿Qué te querés hacer?', '¿Qué querés encargar?')
r('¿Qué día te queda bien?', '¿Para qué día lo necesitás?')
r('¿En qué momento del día?', '¿Cuándo lo pasás a buscar?')
r('">Reservar</a>', '">Encargar</a>', todos=True)
r('Quiero que me asesoren', 'Otra cosa (te cuento abajo)')
r('y quiero pedir turno:', 'y quiero encargar:')
r('data-consulta="un turno"', 'data-consulta="un pedido"')
if 'Pedí tu turno' in s:
    r('Pedí tu turno', 'Encargos por WhatsApp', todos=True)
r('</style>', '.serv .info p{display:block!important}\n.sobre .foto{max-width:240px;width:100%;aspect-ratio:1;margin:0 auto;border-radius:50%;overflow:hidden;border:4px solid var(--primario)}.sobre .foto img{width:100%;height:100%;object-fit:cover}\n</style>')

(B / 'dulceflor/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / d['carpeta']
(out / 'compu (por si la piden)').mkdir(parents=True, exist_ok=True)
(out / 'pagina-completa-DulceFlor.html').write_text(g.archivo_unico(s, B / 'dulceflor/img'), encoding='utf-8')
sv = g.servidor()
try:
    for f, m, sec in (('1-inicio', 'tel', None), ('2-productos', 'tel', 'servicios'), ('3-delicias', 'tel', 'trabajos'),
                      ('4-encargar', 'tel', 'reservar'), ('5-yesica', 'tel', 'nosotros'), ('compu (por si la piden)/compu', 'compu', None)):
        g.captura(str(out / (f + '.png')), 'dulceflor', m, sec)
finally:
    sv.shutdown()
print('Listo:', out)
