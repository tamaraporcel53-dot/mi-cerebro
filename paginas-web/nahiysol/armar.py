# Arma Nahi & Sol. Uso (desde paginas-web): python nahiysol/armar.py
import sys, json, pathlib
from urllib.parse import quote
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'nahiysol/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


def wa(t):
    return 'https://wa.me/5492214280411?text=' + quote(t)


r('</style>', '''.cur{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:34px}.cur article{background:#24181f;border:1px solid #ffffff1f;border-radius:24px;overflow:hidden;display:flex;flex-direction:column}.cur figure{margin:0;aspect-ratio:16/10}.cur img{width:100%;height:100%;object-fit:cover}.cur .in{padding:28px;display:flex;flex-direction:column;flex:1}.cur h3{font-size:30px;margin-bottom:10px}.cur ul,.cuid ul{padding:0;margin:18px 0 24px;list-style:none}.cur li{padding:8px 0 8px 26px;position:relative}.cur li:before{content:"✓";color:var(--primario);position:absolute;left:0}.cur .btn{margin-top:auto;align-self:flex-start}
.alum{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(26px,5vw,64px);align-items:center;margin-top:64px}.alum img{width:100%;border-radius:24px;aspect-ratio:4/3;object-fit:cover}
.frases{display:flex;gap:16px;flex-wrap:wrap;margin-top:24px}.frases blockquote{margin:0;flex:1 1 240px;padding:24px;border:1px solid #ffffff26;border-radius:20px;font:italic 25px/1.3 var(--display)}.frases small{display:block;margin-top:12px;font:15px var(--texto-f,inherit);opacity:.7}
.cuid{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,64px)}.cuid li{padding:14px 0;border-bottom:1px solid #ffffff22}.cuid li b{display:block;color:var(--primario)}.cuid ol{padding-left:22px;margin:18px 0}.cuid ol li{padding:10px 0}.sena{border:1px solid var(--primario);border-radius:20px;padding:22px}
.btn-lleno,header .btn{color:#2a0d1b!important}.sobre .foto img{object-position:50% 20%}@media(max-width:820px){.cur,.alum,.cuid{grid-template-columns:1fr}.servs{grid-template-columns:1fr!important}}
</style>''')
extra = f'''<section class="alt" id="cursos"><div class="wrap"><span class="eyebrow">Cursos</span><h2>Aprendé <em>con nosotras</em></h2><p class="lead" style="margin-top:14px">Generá ingresos con lo que te apasiona. Clases presenciales en City Bell.</p>
<div class="cur"><article><figure><img src="img/aula.jpg" alt="Mesa preparada para una clase en Nahi &amp; Sol" loading="lazy"></figure><div class="in"><h3>Técnica clásica</h3><p>Para arrancar en el mundo de las pestañas.</p><ul><li>No requiere conocimientos previos</li><li>Curso personalizado</li><li>Cupos limitados</li><li>Diseño de mapping, higiene y remoción</li></ul><a class="btn" target="_blank" rel="noopener" href="{wa('¡Hola Nahi y Sole! Quiero información del curso de Técnica clásica.')}">Consultar fechas y precio</a></div></article>
<article id="ruso"><figure><img src="img/ruso.jpg" alt="Trabajo de volumen ruso" loading="lazy"></figure><div class="in"><h3>Volumen ruso inicial</h3><p>Dos clases para dominar los abanicos y su colocación.</p><ul><li>Clase 1: armado de abanicos y mapping</li><li>Clase 2: colocación en una modelo</li><li>Manual y materiales incluidos</li><li>Coffee break y certificado</li></ul><a class="btn" target="_blank" rel="noopener" href="{wa('¡Hola Nahi y Sole! Quiero información del curso de Volumen ruso inicial.')}">Consultar fechas y precio</a></div></article></div>
<div class="alum" id="alumnas"><img src="img/practica.jpg" alt="Alumna practicando la colocación" loading="lazy"><div><span class="eyebrow">Nuestras alumnas</span><h2>De la primera clase <em>al certificado</em></h2><p class="lead" style="margin-top:14px">Teoría con manual, práctica en maniquí y colocación en modelo. Mirá a las chicas que ya se formaron en el estudio.</p><a class="btn" style="margin-top:22px" target="_blank" rel="noopener" href="https://www.instagram.com/stories/highlights/18107899741825553/">Ver a las alumnas</a></div></div></div></section>
'''
men = '''<section id="menciones"><div class="wrap"><span class="eyebrow">Lo que dicen</span><h2>Nos <em>mencionan</em></h2><div class="frases"><blockquote>“Hoy turno con las mejores!”<small>Mención de una clienta en historias</small></blockquote><blockquote>“Siempre dejándome linda”<small>Mención de una clienta en historias</small></blockquote></div></div></section>
<section class="alt" id="cuidados"><div class="wrap cuid"><div><span class="eyebrow">Después de tu turno</span><h2>Cuidá tus <em>pestañas</em></h2><ul><li><b>Cepillalas a diario</b>Con cepillito suave y siempre en seco.</li><li><b>No las mojes por 24 horas</b>Ni agua, ni vapor, ni sauna.</li><li><b>Nada de calor directo</b>Secador, vapor y plancha acortan la duración.</li><li><b>No las toques ni las frotes</b>Evitá rascar, jalar o dormir boca abajo.</li><li><b>Sin maquillaje graso</b>Evitá rímel, delineador y desmaquillantes con aceite.</li></ul></div>
<div id="como"><span class="eyebrow">Turnos</span><h2>Cómo <em>reservar</em></h2><ol><li>Elegí tu servicio y el diseño que te gusta.</li><li>Mandanos nombre, fecha y horario preferido.</li><li>Te pasamos las opciones disponibles.</li><li>Enviás la seña y te confirmamos el turno.</li></ol><div class="sena"><b>Seña para diciembre: $10.000</b><p style="margin-top:8px">Se descuenta del total. Si cancelás o no asistís no se reintegra. Para cambiar el turno, avisanos 48 horas antes.</p></div><p style="margin-top:20px">Llegá 5 o 10 minutos antes. Por espacio, te pedimos venir sin acompañantes.</p><a href="#reservar" class="btn btn-lleno" style="margin-top:22px">Pedir mi turno</a></div></div></section>
'''
r('<section id="trabajos">', extra + '<section id="trabajos">')
a = s.index('<section class="sobre" id="nosotros">')
s = s[:a] + men + s[a:]
r('<li><a href="#trabajos">', '<li><a href="#cursos">Cursos</a></li><li><a href="#trabajos">')
r('    if(!franja){e.preventDefault();err.textContent="Elegí mañana, mediodía o tarde.";return}', '''    if(!franja){e.preventDefault();err.textContent="Elegí mañana, mediodía o tarde.";return}
    if(new Date(fe+"T12:00").getDay()===6&&franja!=="Mañana"){e.preventDefault();err.textContent="Los sábados atendemos de 8 a 12. Elegí mañana.";return}''')
(B / 'nahiysol/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'Nahi y Sol'
(out / 'no mandar').mkdir(parents=True, exist_ok=True)
(out / 'no mandar' / 'pagina-completa-NahiySol.html').write_text(g.archivo_unico(s, B / 'nahiysol/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-cursos', 'tel', 'cursos'), ('4-alumnas', 'tel', 'alumnas'), ('3b-curso-ruso', 'tel', 'ruso'), ('5-trabajos', 'tel', 'trabajos'), ('6-reservar', 'tel', 'como'), ('7-nosotras', 'tel', 'nosotros'), ('compu', 'compu', None)):
    g.captura(str(out / (f + '.png')), 'nahiysol', m, sec)
g.captura(str(out / 'no mandar/x-turno.png'), 'nahiysol', 'tel', 'reservar')
g.captura(str(out / 'no mandar/x-menciones.png'), 'nahiysol', 'tel', 'menciones')
sv.shutdown()
