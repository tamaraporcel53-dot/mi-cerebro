# Arma JM Studio. Uso (desde paginas-web): python jmstudio/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'jmstudio/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


r('</style>', '''h1 em,h2 em{color:#8b7d73;white-space:nowrap}.serv{border-top:3px solid var(--primario)}.serv .info{padding:26px}.serv .n{font:italic 22px var(--display);color:#8b7d73;margin-bottom:10px}.serv p{display:block!important}
#disena{background:#0d0d0d;color:#f6f3ef}#disena h2 em,#disena .eyebrow{color:#cfc2b6}#disena .lead{color:#c9c3bd}
.dis{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,70px);align-items:center;margin-top:34px}
.vista{background:radial-gradient(circle at 50% 35%,#4a433d,#1d1a19);border:1px solid #ffffff1f;border-radius:26px;padding:26px 20px 22px;text-align:center}.vista svg{width:100%;max-height:300px;display:block}.vista p{font:italic 21px var(--display);margin-top:14px}
.grupo{margin-bottom:24px}.grupo b{display:block;font:500 13px var(--texto-f);letter-spacing:.18em;text-transform:uppercase;margin-bottom:12px}.ops{display:flex;flex-wrap:wrap;gap:9px}
.ops button{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid #ffffff40;background:none;color:inherit;cursor:pointer}.ops button[aria-pressed=true]{background:#f6f3ef;color:#111;border-color:#f6f3ef}
.ops button.col,.ops button.col[aria-pressed=true]{width:44px;padding:0;border:3px solid #0d0d0d;box-shadow:0 0 0 1px #ffffff90;background:var(--c)}.ops button.col[aria-pressed=true]{box-shadow:0 0 0 3px #f6f3ef}
#disena .btn{background:#f6f3ef;color:#111;border-color:#f6f3ef;width:100%}#disena small{display:block;margin-top:12px;color:#b7b0aa;font-size:14px}
.pasos{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:34px;list-style:none}.pasos li{border-top:1px solid var(--primario);padding-top:18px}.pasos i{font:italic 34px var(--display);color:#8b7d73;display:block}.pasos b{font-size:19px}.pasos p{color:var(--suave)}
.btn-lleno:hover{color:#fff}@media(max-width:820px){.dis,.pasos{grid-template-columns:1fr}.servs{grid-template-columns:1fr!important}.galeria div:first-child{grid-column:1/-1;aspect-ratio:4/3}.vista svg{max-height:130px}.vista{padding:14px}.vista p{margin-top:6px;font-size:18px}section{padding-block:44px}.dis{margin-top:18px;gap:18px}.grupo{margin-bottom:14px}.grupo b{margin-bottom:8px}.ops{gap:7px}.ops button{padding:0 15px}.ops button.col,.ops button.col[aria-pressed=true]{width:44px}.hero .chips{display:none}.hero{padding-block:26px 50px}.hero p{margin-bottom:20px}}
</style>''')
for i in range(1, 5):
    r('<article class="serv"><div class="info"><h3>', f'<article class="serv"><div class="info"><span class="n">0{i}</span><h3>')


def ops(g_, xs):
    return ''.join(f'<button type="button" data-g="{g_}" data-v="{x}" aria-pressed="{"true" if i == 0 else "false"}">{x}</button>' for i, x in enumerate(xs))


cols = [('Verde', '#12713f'), ('Azul', '#1580b8'), ('Rojo', '#b3172b'), ('Rosa', '#e58fab'), ('Lila', '#b79ad0'), ('Nude', '#c98f78'), ('Blanco', '#f5f1ec'), ('Negro', '#191919')]
bc = ''.join(f'<button type="button" class="col" style="--c:{h}" data-g="color" data-v="{n}" data-h="{h}" aria-label="{n}" aria-pressed="{"true" if i == 0 else "false"}"></button>' for i, (n, h) in enumerate(cols))
r('<section id="trabajos">', f'''<section id="disena"><div class="wrap"><span class="eyebrow">Diseños personalizados</span><h2>Diseñá <em>tus uñas</em></h2><p class="lead" style="margin-top:14px">Elegí forma, color y estilo. Me llega tu idea por WhatsApp.</p>
<div class="dis"><div class="vista"><svg id="v" viewBox="0 0 440 250" role="img" aria-label="Vista de tu diseño"></svg><p id="vt" aria-live="polite"></p></div>
<div><div class="grupo"><b>Forma</b><div class="ops">{ops("forma", ["Almendra", "Cuadrada", "Stiletto"])}</div></div><div class="grupo"><b>Color</b><div class="ops">{bc}</div></div><div class="grupo"><b>Estilo</b><div class="ops">{ops("estilo", ["Francesa", "Color pleno", "Con brillos"])}</div></div>
<a class="btn" id="vw" href="#" target="_blank" rel="noopener">Mandar mi idea</a><small>La vista es orientativa: el diseño final lo definimos en el turno.</small></div></div></div></section>
<section id="trabajos">''')
r('<section class="alt" id="visitanos">', '''<section id="como"><div class="wrap"><span class="eyebrow">Fácil</span><h2>Tu turno en <em>tres pasos</em></h2><ol class="pasos"><li><i>1</i><b>Elegí</b><p>Tu servicio, o armá tu diseño.</p></li><li><i>2</i><b>Escribime</b><p>El mensaje se arma solo en WhatsApp.</p></li><li><i>3</i><b>Confirmamos</b><p>Te paso el horario. Podés pagar en efectivo o por transferencia.</p></li></ol></div></section>
<section class="alt" id="visitanos">''')
r('<li><a href="#trabajos">', '<li><a href="#disena">Diseñá tus uñas</a></li><li><a href="#trabajos">')
r('<h3>Dónde estamos</h3>', '<h3>Contacto</h3>')
r('<span class="eyebrow">Visitanos</span>', '<span class="eyebrow">Contacto</span>')
r('", a la "+franja.toLowerCase()', '", "+({"Mañana":"a la mañana","Mediodía":"al mediodía","Tarde":"a la tarde"})[franja]')
r('</body>', '''<script>
(function(){var st={forma:"Almendra",color:"Verde",estilo:"Francesa",h:"#12713f"},v=document.getElementById("v");
var P={Almendra:"M4 130 C2 60 16 4 35 0 C54 4 68 60 66 130 C64 156 6 156 4 130Z",Cuadrada:"M6 8 Q6 2 14 2 L56 2 Q64 2 64 8 L66 130 C64 156 6 156 4 130Z",Stiletto:"M4 130 C6 80 24 24 35 -14 C46 24 64 80 66 130 C64 156 6 156 4 130Z"};
function pinta(){var d=P[st.forma],f=st.estilo==="Francesa",o='<defs><clipPath id="cl"><path d="'+d+'"/></clipPath><linearGradient id="br"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff" stop-opacity=".45"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>';
[[16,66,.9],[114,40,1],[212,30,1.06],[318,52,.95]].forEach(function(p,i){var base=f?"#e2b3aa":st.h;o+='<g transform="translate('+p[0]+' '+p[1]+') scale('+(p[2]*1.18)+')"><g clip-path="url(#cl)"><rect x="-5" y="-20" width="85" height="185" fill="'+base+'"/>';
if(f)o+='<path d="M-5 -20H80V74Q35 10 -5 74Z" fill="'+st.h+'"/>';
if(st.estilo==="Con brillos"){for(var k=0;k<26;k++){var x=8+(k*37)%56,y=18+(k*53)%116,t=k%4===0?3:1.7;o+='<path transform="translate('+x+' '+y+') rotate(45)" fill="'+(st.color==="Blanco"?"#b59b6a":"#fff")+'" opacity="'+(k%3?.75:1)+'" d="M'+-t+' '+-t+'h'+2*t+'v'+2*t+'h'+-2*t+'z"/>'}}
o+='<rect x="0" y="-20" width="70" height="180" fill="url(#br)"/></g></g>'});v.innerHTML=o;
document.getElementById("vt").textContent=st.forma+" · "+st.estilo+" · "+st.color;
document.getElementById("vw").href="https://wa.me/5493413060339?text="+encodeURIComponent("¡Hola JM Studio! Armé mi diseño en tu página:\\n💅 Forma: "+st.forma+"\\n🎨 Color: "+st.color+"\\n✨ Estilo: "+st.estilo+"\\n¿Qué precio tiene y qué turnos hay?")}
document.querySelectorAll("#disena [data-g]").forEach(function(b){b.onclick=function(){st[b.dataset.g]=b.dataset.v;if(b.dataset.h)st.h=b.dataset.h;document.querySelectorAll('#disena [data-g="'+b.dataset.g+'"]').forEach(function(x){x.setAttribute("aria-pressed",x===b)});pinta()}});pinta()})();
</script></body>''')
(B / 'jmstudio/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'JM Studio'
(out / 'no mandar').mkdir(parents=True, exist_ok=True)
(out / 'no mandar/pagina-completa-JMStudio.html').write_text(g.archivo_unico(s, B / 'jmstudio/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-disena-tus-unas', 'tel', 'disena'), ('4-trabajos', 'tel', 'trabajos'), ('5-turno', 'tel', 'reservar'), ('compu', 'compu', None), ('compu-disena', 'compu', 'disena')):
    g.captura(str(out / (f + '.png')), 'jmstudio', m, sec)
g.captura(str(out / 'no mandar/x-como.png'), 'jmstudio', 'tel', 'como')
sv.shutdown()
