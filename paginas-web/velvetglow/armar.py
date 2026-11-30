# Arma Velvet Glow: plantilla + pedido de press on. Uso (desde paginas-web): python velvetglow/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'velvetglow/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b, n=1):
    global s
    assert a in s, a
    s = s.replace(a, b) if n == 0 else s.replace(a, b, n)


r('family=Jost', 'family=Lobster&family=Jost')
r('</style>', '''.logo b{font-family:Lobster,cursive!important;font-weight:400!important;font-size:30px!important;color:var(--primario)}footer .logo b{color:#fff}
.hero{background:linear-gradient(150deg,#FCEBF0,#F6CFDC)}.serv{border-top:4px solid var(--primario)}.serv .info{padding:26px}.serv h3{font-size:30px}.serv ul{display:none}.serv p{flex:1}.serv .precio b{font-size:30px;color:var(--primario)}
.fotos .f2{border-color:#fff}.galeria .g-claras img{object-position:20% 60%}
#presson{background:var(--oscuro);color:#fff}#presson .eyebrow,#presson h2 em{color:#F7B9CC}#presson .lead{color:#F3D5DF;margin:14px 0 22px}.po{display:grid;grid-template-columns:.85fr 1.15fr;gap:clamp(30px,5vw,70px);align-items:center}.po .pf{border-radius:24px;overflow:hidden;aspect-ratio:4/5}.po .pf img{width:100%;height:100%;object-fit:cover}
.pfila{display:flex;align-items:center;gap:14px;padding:16px 0;border-bottom:1px solid #ffffff30}.pfila div:first-child{flex:1}.pfila b{display:block;font-size:18px}.pfila small{color:#F7B9CC;font-size:16px}.cant{display:flex;align-items:center;gap:6px}.cant button{width:44px;height:44px;border-radius:50%;border:1.5px solid #F7B9CC;background:none;color:#fff;font-size:20px;cursor:pointer}.cant span{min-width:26px;text-align:center}
#presson .campo{margin-top:18px}#presson .franjas{grid-template-columns:1fr 1fr}#presson .franjas button{color:var(--texto)}#presson .franjas button[aria-pressed=true]{background:#F7B9CC;border-color:#F7B9CC}#po-total{font:500 30px var(--display);margin:18px 0 4px}#po-err{color:#FFD0DC;min-height:24px;font-weight:600}#presson .btn{background:#F7B9CC;border-color:#F7B9CC;color:#5E1733;width:100%}
@media(max-width:880px){.po{grid-template-columns:1fr}.po .pf{max-width:380px}}@media(max-width:620px){.servs{grid-template-columns:1fr}.serv p{display:block}.logo b{font-size:27px!important}}
</style>''')


def fila(n, p, t):
    return (f'<div class="pfila" data-n="{n}" data-p="{p}"><div><b>{n}</b><small>{t}</small></div><div class="cant">'
            f'<button type="button" data-d="-1" aria-label="Quitar {n}">−</button><span aria-live="polite">0</span>'
            f'<button type="button" data-d="1" aria-label="Agregar {n}">+</button></div></div>')


cargado = ('17000', '$ 17.000') if d.get('cargado_confirmado') else ('', 'Precio a consultar')
r('<section id="trabajos">', '<section id="presson"><div class="wrap po"><div class="pf"><img src="img/presson.jpg" alt="Set de press on de Velvet Glow con lunares rosas" loading="lazy"></div><div><span class="eyebrow" id="po-pedido">Press on</span><h2>Armá tu <em>pedido</em></h2><p class="lead">Elegí tus sets y mandame el pedido por WhatsApp. También hago envíos.</p>'
  + fila('Lisas', '6000', '$ 6.000') + fila('Con diseño', '10000', '$ 10.000') + fila('Con diseño cargado', *cargado)
  + '<div class="campo"><span class="label">¿Cómo lo recibís?</span><div class="franjas" id="po-ent"><button type="button" data-e="Retiro" aria-pressed="false">Lo retiro</button><button type="button" data-e="Envío" aria-pressed="false">Envío</button></div></div><div class="campo"><label for="po-nom">Tu nombre</label><input id="po-nom" autocomplete="name"></div><div class="campo"><label for="po-nota">¿Qué diseño te gustaría? (opcional)</label><input id="po-nota"></div><p id="po-total">Total: $ 0</p><p id="po-err" role="alert"></p><a class="btn" id="po-enviar" href="#" target="_blank" rel="noopener">Pedir por WhatsApp</a></div></div></section><section id="trabajos">')
r('<li><a href="#trabajos">', '<li><a href="#presson">Press on</a></li><li><a href="#trabajos">')
r('<a href="#servicios" class="btn">Ver servicios</a>', '<a href="#presson" class="btn">Pedir press on</a>')
r('<div><img src="img/claras.jpg"', '<div class="g-claras"><img src="img/claras.jpg"')
for v, h in (('Mañana', '14 a 16'), ('Mediodía', '16 a 18'), ('Tarde', '18 a 20')):
    r(f'data-f="{v}" aria-pressed="false">{v}<', f'data-f="{h}" aria-pressed="false">{h} h<')
r('¿En qué momento del día?', '¿Qué horario te queda mejor?')
r('Elegí mañana, mediodía o tarde.', 'Elegí un horario.')
r('", "+({"Mañana":"a la mañana","Mediodía":"al mediodía","Tarde":"a la tarde"})[franja]', '", de "+franja+" h"')
r('abrimos', 'abro', 0)
r('>Visitanos<', '>Contacto<')
r('Dónde estamos', 'Dónde estoy')
r('Contanos lo que quieras', 'Contame el diseño o color que te gusta')
r('aria-label="Escribinos"', 'aria-label="Escribime"')
r('  /* Reserva */', r'''  /* Press on */
  var ent=null,plata=function(n){return "$ "+String(n).replace(/\B(?=(\d{3})+$)/g,".")};
  function sumaPo(){var o={t:0,c:false,l:[]};$$(".pfila").forEach(function(f){var n=+f.querySelector(".cant span").textContent,p=f.getAttribute("data-p");if(!n)return;o.l.push("• "+n+" × "+f.getAttribute("data-n")+(p?" — "+plata(n*p):" (a consultar)"));if(p)o.t+=n*p;else o.c=true});return o}
  $$(".pfila button").forEach(function(b){b.addEventListener("click",function(){var s=b.parentNode.querySelector("span");s.textContent=Math.max(0,Math.min(20,+s.textContent+ +b.getAttribute("data-d")));var o=sumaPo();$("#po-total").textContent="Total: "+plata(o.t)+(o.c?" + a consultar":"")})});
  $("#po-ent").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;ent=b.getAttribute("data-e");$$("#po-ent button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")})});
  $("#po-enviar").addEventListener("click",function(e){var o=sumaPo(),n=$("#po-nom").value.trim(),no=$("#po-nota").value.trim(),m=!o.l.length?"Elegí al menos un set.":!ent?"Elegí retiro o envío.":n.length<2?"Escribí tu nombre.":"";$("#po-err").textContent=m;if(m){e.preventDefault();return}this.href=waLink("¡Hola Nara! Soy "+n+" y quiero pedir press on:\n"+o.l.join("\n")+"\nTotal: "+plata(o.t)+(o.c?" + a consultar":"")+(ent==="Envío"?" (sin el envío)":"")+"\nEntrega: "+ent+(no?"\nDiseño: "+no:""))});

  /* Reserva */''')
(B / 'velvetglow/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'Velvet Glow'
out.mkdir(parents=True, exist_ok=True)
(out / 'pagina-completa-VelvetGlow.html').write_text(g.archivo_unico(s, B / 'velvetglow/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-press-on', 'tel', 'presson'), ('4-pedido', 'tel', 'po-pedido'), ('5-trabajos', 'tel', 'trabajos'), ('6-turno', 'tel', 'reservar'), ('compu', 'compu', None)):
    g.captura(str(out / (f + '.png')), 'velvetglow', m, sec)
sv.shutdown()
print(sorted(p.name for p in out.iterdir()))
