# Arma Perfumería Paris. Uso (desde paginas-web): python parisperfu/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'parisperfu/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


r('</style>', '''[hidden]{display:none!important}.wa{display:none}h1 em,h2 em{color:#8a7b66}
#rubro{background:#141414;color:#f6f4f0}#rubro .eyebrow,#rubro h2 em{color:#cdbb9d}#rubro .lead{color:#c9c5be}
.rubros{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:28px}.rubros button{min-height:92px;padding:14px;border:1px solid #ffffff40;border-radius:16px;background:none;color:inherit;font:500 17px/1.25 Jost,sans-serif;cursor:pointer}.rubros button[aria-pressed=true]{background:#f6f4f0;color:#141414}
.busca{width:100%;max-width:520px;min-height:52px;padding:0 20px;border:1px solid #bdb7ae;border-radius:999px;font:17px Jost,sans-serif;color:#171717;background:#fff;margin:20px 0}
.cats{display:flex;flex-wrap:wrap;gap:9px;margin-bottom:26px}.cats button{min-height:46px;padding:0 18px;border:1px dashed #8a7b66;border-radius:999px;background:#fff;color:#171717;font:500 16px Jost,sans-serif;cursor:pointer}.cats button::before{content:"+ "}.cats button[aria-pressed=true]{background:#141414;color:#fff;border-style:solid}.cats button[aria-pressed=true]::before{content:"✓ "}
.prods{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}.prod{border:1px solid #e2ddd5;border-radius:18px;overflow:hidden;background:#fff;display:flex;flex-direction:column}.prod img{width:100%;aspect-ratio:1;object-fit:cover}.prod div{padding:16px;display:flex;flex-direction:column;gap:6px;flex:1}.prod small{letter-spacing:.12em;text-transform:uppercase;font-size:12px;color:#6f6557}.prod h3{font-size:22px;line-height:1.15}.prod p{color:#5d5d5d;margin-top:auto}.prod .btn{width:100%;padding-inline:8px}
.prod .cant{display:flex;flex-direction:row;padding:0;align-items:center;justify-content:space-between;border:1px solid #141414;border-radius:999px;flex:none;min-height:46px}.cant button{width:46px;height:46px;border:0;background:none;font-size:22px;cursor:pointer;color:#141414}
.vacio{padding:26px 0;color:#5d5d5d}
#reservar ul{list-style:none;margin:22px 0;max-width:680px}#reservar li{display:flex;justify-content:space-between;gap:14px;padding:14px 0;border-bottom:1px solid #d9d3ca;font-size:18px}.datos-l{display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:680px;margin-bottom:16px}.datos-l input,.datos-l select{min-height:52px;width:100%;padding:0 16px;border:1px solid #bdb7ae;border-radius:14px;font:17px Jost,sans-serif;background:#fff;color:#171717}.datos-l label{font-weight:500;display:block;margin-bottom:6px}
#l-ok{white-space:pre-line;margin-top:16px;max-width:680px;padding:18px;border-radius:14px;background:#f3f1ee}#l-err{color:#a11;min-height:24px}
@media(max-width:1000px){.prods{grid-template-columns:repeat(3,1fr)}}@media(max-width:820px){.rubros{grid-template-columns:1fr 1fr}.rubros button{min-height:62px}.rubros button:last-child{grid-column:1/-1}.prods{grid-template-columns:1fr 1fr;gap:12px}.prod h3{font-size:19px}.prod div{padding:12px}section{padding-block:44px}.hero .chips{display:none}.hero p{margin-bottom:20px}.datos-l{grid-template-columns:1fr}}
</style>''')
R = [('peluquera', 'Peluquería'), ('lashista', 'Cejas y pestañas'), ('manicura', 'Uñas'), ('barbero', 'Barbería'), ('todo', 'Ver todo')]
rub = ''.join(f'<button type="button" data-r="{k}" aria-pressed="{"true" if k == "todo" else "false"}">{n}</button>' for k, n in R)
C = [('Peluquería', 'peluquera'), ('Tratamientos', 'peluquera'), ('Gel y fijador', 'peluquera barbero'), ('Cepillos y peines', 'peluquera barbero'), ('Uñas', 'manicura'),
     ('Cabinas', 'manicura'), ('Cejas y pestañas', 'lashista'), ('Punto por punto', 'lashista'), ('Barbería', 'barbero')]
cats = ''.join(f'<button type="button" data-r="{k}" data-n="{n}" aria-pressed="false">{n}</button>' for n, k in C)
P = [('p16', 'Tratamientos', 'Línea Capilatis Puro Rubio', 'peluquera', '50% 70%'), ('p22', 'Tratamientos', 'Set Karseell Maca Power', 'peluquera', '50% 60%'),
     ('p11', 'Peluquería', 'Pegamento para extensiones Salon Pro', 'peluquera', '50% 60%'), ('p17', 'Pestañas', 'Pestañas en estuche', 'lashista', '50% 40%'),
     ('v13', 'Pestañas', 'Kit de pestañas en racimos', 'lashista', '50% 50%'), ('p15', 'Pestañas', 'Kit de extensiones de pestañas', 'lashista', '50% 40%'),
     ('v14', 'Barbería', 'Máquinas y secador Kemei', 'barbero', '50% 68%')]
prods = ''.join(f'<article class="prod" data-r="{k}" data-n="{n}"><img src="img/{f}.jpg" alt="{n}" loading="lazy" style="object-position:{pos}"><div><small>{c}</small><h3>{n}</h3><p>Consultá precio</p><span class="acc"></span></div></article>' for f, c, n, k, pos in P)
r('<section id="servicios">', f'''<section id="rubro"><div class="wrap"><span class="eyebrow">Empezá por acá</span><h2>¿A qué te <em>dedicás?</em></h2><p class="lead" style="margin-top:10px">Elegí tu rubro y te mostramos lo que usás todos los días.</p><div class="rubros" role="group" aria-label="Rubro">{rub}</div></div></section>
<section id="catalogo"><div class="wrap"><span class="eyebrow">Catálogo</span><h2>Armá tu <em>lista</em></h2><input class="busca" id="busca" type="search" placeholder="Buscar un producto" aria-label="Buscar un producto"><div class="prods">{prods}</div><p class="vacio" id="vacio" hidden></p><h3 style="margin:34px 0 12px">¿No está lo que buscás? Pedinos el catálogo de:</h3><div class="cats" role="group" aria-label="Categorías">{cats}</div></div></section>
<section class="alt" id="reservar"><div class="wrap"><span class="eyebrow">Tu pedido</span><h2>Mi <em>lista</em></h2><ul id="l-ul"></ul>
<div class="datos-l"><div><label for="l-nom">Tu nombre</label><input id="l-nom" autocomplete="name"></div><div><label for="l-ent">¿Cómo lo querés?</label><select id="l-ent"><option>Retiro en el local</option><option>Envío</option></select></div></div>
<p id="l-err" role="alert"></p><button type="button" class="btn btn-lleno" id="l-env">Copiar y abrir Instagram</button><div id="l-ok" hidden></div></div></section>
<section id="servicios" hidden>''')
r('<section id="reservar">', '<section id="turno-oculto" hidden>')
r('<li><a href="#servicios">Servicios</a></li>', '<li><a href="#rubro">Tu rubro</a></li><li><a href="#catalogo">Catálogo</a></li>')
r('class="btn btn-lleno">Mi lista</a><a href="#servicios" class="btn">Ver servicios</a>', 'class="btn btn-lleno">Mi lista</a><a href="#rubro" class="btn">Elegir mi rubro</a>')
r('<div class="hero-cta"><a href="#reservar"', '<div class="hero-cta"><a href="#catalogo"')
r('class="btn btn-lleno">Mi lista</a><a href="#rubro"', 'class="btn btn-lleno">Ver catálogo</a><a href="#rubro"')
r('</body>', '''<script>
(function(){var q=function(x){return [].slice.call(document.querySelectorAll(x))},$=function(x){return document.getElementById(x)},NL=String.fromCharCode(10),rub="todo",L={};
function sin(t){return t.toLowerCase().normalize("NFD").replace(/[^a-z0-9 ]/g,"")}
function va(el){return rub==="todo"||el.dataset.r.split(" ").indexOf(rub)>-1}
function filtra(){var b=sin($("busca").value.trim()),n=0;q(".prod").forEach(function(p){var ok=b?sin(p.dataset.n+" "+p.querySelector("small").textContent).indexOf(b)>-1:va(p);p.hidden=!ok;if(ok)n++});
q(".cats button").forEach(function(c){c.hidden=!va(c)});$("vacio").hidden=n>0;$("vacio").textContent=b?"No encontramos ese producto en esta muestra. Pedinos el catálogo acá abajo.":"Las fotos de este rubro se cargan con ustedes. Pedinos el catálogo acá abajo."}
function pinta(){var k=Object.keys(L);$("l-ul").innerHTML="";k.forEach(function(n){var li=document.createElement("li");li.innerHTML="<span></span><b></b>";li.children[0].textContent=n;li.children[1].textContent=L[n]==="cat"?"catálogo":"x "+L[n];$("l-ul").appendChild(li)});
if(!k.length){$("l-ul").innerHTML="<li>Tu lista está vacía. Agregá productos del catálogo.</li>"}
q(".prod").forEach(function(p){var n=p.dataset.n,a=p.querySelector(".acc");a.innerHTML=L[n]?'<div class="cant"><button type="button" data-d="-1" aria-label="Quitar uno">−</button><b>'+L[n]+'</b><button type="button" data-d="1" aria-label="Agregar uno">+</button></div>':'<button type="button" class="btn btn-sm" data-d="1">Agregar</button>';
[].forEach.call(a.querySelectorAll("[data-d]"),function(x){x.onclick=function(){L[n]=(L[n]||0)+ +x.dataset.d;if(L[n]<1)delete L[n];pinta()}})});
q(".cats button").forEach(function(c){c.setAttribute("aria-pressed",!!L[c.dataset.n+" (rubro)"])})}
q(".rubros button").forEach(function(b){b.onclick=function(){rub=b.dataset.r;$("busca").value="";q(".rubros button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});filtra();$("catalogo").scrollIntoView({behavior:"smooth"})}});
q(".cats button").forEach(function(c){c.onclick=function(){var n=c.dataset.n+" (rubro)";if(L[n])delete L[n];else L[n]="cat";pinta()}});
$("busca").oninput=filtra;
$("l-env").onclick=function(){var k=Object.keys(L),nom=$("l-nom").value.trim(),e=$("l-err");if(!k.length){e.textContent="Agregá al menos un producto.";return}if(nom.length<2){e.textContent="Escribí tu nombre.";$("l-nom").focus();return}
var t="¡Hola Paris! Soy "+nom+" y quiero consultar:"+NL+k.map(function(n){return L[n]==="cat"?"• Catálogo de "+n.replace(" (rubro)",""):"• "+L[n]+" x "+n}).join(NL)+NL+"Entrega: "+$("l-ent").value+NL+"¿Me pasás precio y stock?";
$("l-ok").hidden=false;$("l-ok").textContent=t;e.textContent="Copiamos tu pedido: pegalo en el chat que se abre.";if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).catch(function(){});
window.open("https://ig.me/m/perfumeriaparis__","_blank","noopener")};
filtra();pinta()})();
</script></body>''')
(B / 'parisperfu/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'Perfumeria Paris'
(out / 'no mandar').mkdir(parents=True, exist_ok=True)
(out / 'no mandar/pagina-completa-PerfumeriaParis.html').write_text(g.archivo_unico(s, B / 'parisperfu/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-tu-rubro', 'tel', 'rubro'), ('3-catalogo', 'tel', 'catalogo'), ('4-contacto', 'tel', 'visitanos'), ('compu', 'compu', None), ('compu-catalogo', 'compu', 'catalogo')):
    g.captura(str(out / (f + '.png')), 'parisperfu', m, sec)
sv.shutdown()
