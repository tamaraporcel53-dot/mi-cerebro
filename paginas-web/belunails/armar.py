# Arma Belén Nails. Uso (desde paginas-web): python belunails/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'belunails/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


r('</style>', '''.wa{display:none}h1 em,h2 em{color:var(--primario)}.serv .info{padding:24px}.serv p{display:block!important}.hero img{object-position:50% 62%}
#disenos{background:var(--fondo2)}.filtros{display:flex;flex-wrap:wrap;gap:9px;margin:22px 0}.filtros button{min-height:44px;padding:0 18px;border-radius:999px;border:2px solid var(--texto);background:#fff;color:var(--texto);font:500 15px var(--texto-f);cursor:pointer}.filtros button[aria-pressed=true]{background:var(--primario);color:#fff}
.dis{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.dis button{padding:0;border:2px solid var(--texto);border-radius:20px;overflow:hidden;background:#fff;cursor:pointer;text-align:left;color:var(--texto);font:inherit;position:relative;display:flex;flex-direction:column;justify-content:flex-start}.dis button[hidden]{display:none}
.dis img{width:100%;aspect-ratio:1;object-fit:cover;object-position:50% 40%;display:block}.dis span{display:block;padding:12px 14px;font:19px/1.2 var(--display)}
.dis button[aria-pressed=true]{outline:4px solid var(--primario);outline-offset:2px}.dis button[aria-pressed=true]::after{content:"♥";position:absolute;top:10px;right:10px;width:38px;height:38px;border-radius:50%;background:var(--primario);color:#fff;display:grid;place-items:center;font-size:20px}
.elegi{margin-top:24px;display:flex;flex-wrap:wrap;gap:14px;align-items:center;font-size:17px}
.pasos{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:30px;list-style:none}.pasos li{border-top:2px solid var(--primario);padding-top:16px}.pasos i{font:italic 34px var(--display);color:var(--primario);display:block}.pasos b{font-size:19px}.pasos p{color:var(--suave)}
@media(max-width:820px){.dis{grid-template-columns:1fr 1fr;gap:12px}.dis span{font-size:16px;padding:10px}.pasos{grid-template-columns:1fr}.servs{grid-template-columns:1fr!important}section{padding-block:44px}.hero .chips{display:none}.hero p{margin-bottom:20px}}
</style>''')
D = [('p12', 'Francesa con flores azules', 'Francesas'), ('p07', 'Brillos con estrellas', 'Con brillos'), ('p08', 'Animal print', 'Con dibujos'),
     ('p11', 'Francesa con strass', 'Francesas'), ('p13', 'Verde con sol y luna', 'Con dibujos'), ('p14', 'Azul y plateado', 'Con brillos'),
     ('p10', 'Estrellas y lunares azules', 'Con dibujos'), ('p15', 'Difuminado con flor blanca', 'Con dibujos'), ('p09', 'Otoño', 'Con dibujos')]
cards = ''.join(f'<button type="button" data-c="{c}" data-n="{n}" aria-pressed="false"><img src="img/{f}.jpg" alt="Uñas: {n}" loading="lazy"><span>{n}</span></button>' for f, n, c in D)
fil = ''.join(f'<button type="button" data-f="{x}" aria-pressed="{"true" if x == "Todos" else "false"}">{x}</button>' for x in ('Todos', 'Francesas', 'Con brillos', 'Con dibujos'))
r('<section class="alt" id="visitanos">', f'''<section id="disenos"><div class="wrap"><span class="eyebrow">Mis trabajos</span><h2>¿Cuál te <em>gustó?</em></h2><p class="lead" style="margin-top:12px">Tocá el diseño que te gusta y se suma solo a tu pedido de turno.</p>
<div class="filtros" role="group" aria-label="Filtrar diseños">{fil}</div><div class="dis">{cards}</div>
<div class="elegi"><span id="d-txt" aria-live="polite">Todavía no elegiste ninguno.</span><a class="btn btn-lleno" href="#reservar">Pedir turno</a></div></div></section>
<section id="como"><div class="wrap"><span class="eyebrow">Fácil</span><h2>Tu turno en <em>tres pasos</em></h2><ol class="pasos"><li><i>1</i><b>Elegí</b><p>Tu servicio y el diseño que te gustó.</p></li><li><i>2</i><b>Escribime</b><p>El mensaje se arma solo y lo pegás en mi Instagram.</p></li><li><i>3</i><b>Confirmamos</b><p>Te paso el horario. Podés pagar en efectivo, con Mercado Pago o Cuenta DNI.</p></li></ol></div></section>
<section class="alt" id="visitanos">''')
r('<li><a href="#visitanos">', '<li><a href="#disenos">Diseños</a></li><li><a href="#visitanos">')
r('<h3>Dónde estamos</h3>', '<h3>Contacto</h3>')
r('<span class="eyebrow">Visitanos</span>', '<span class="eyebrow">Contacto</span>')
s = s.replace('Contanos lo que quieras', 'Contame lo que quieras')
r('</body>', '''<script>
(function(){var q=function(x){return [].slice.call(document.querySelectorAll(x))},t=document.getElementById("d-txt"),n=document.getElementById("r-nota"),prev="";
q(".filtros button").forEach(function(b){b.onclick=function(){q(".filtros button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});q(".dis button").forEach(function(x){x.hidden=b.dataset.f!=="Todos"&&x.dataset.c!==b.dataset.f})}});
q(".dis button").forEach(function(b){b.onclick=function(){var on=b.getAttribute("aria-pressed")!=="true";q(".dis button").forEach(function(x){x.setAttribute("aria-pressed",on&&x===b)});
var nue=on?"Me gustó el diseño: "+b.dataset.n:"",v=prev?n.value.replace(prev,"").trim():n.value.trim();n.value=[nue,v].filter(Boolean).join(String.fromCharCode(10));prev=nue;
t.textContent=on?"Elegiste: "+b.dataset.n+" ♥":"Todavía no elegiste ninguno."}})})();
</script></body>''')
(B / 'belunails/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'Belen Nails'
(out / 'no mandar').mkdir(parents=True, exist_ok=True)
(out / 'no mandar/pagina-completa-BelenNails.html').write_text(g.archivo_unico(s, B / 'belunails/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-elegi-tu-diseno', 'tel', 'disenos'), ('4-turno', 'tel', 'reservar'), ('compu', 'compu', None), ('compu-disenos', 'compu', 'disenos')):
    g.captura(str(out / (f + '.png')), 'belunails', m, sec)
sv.shutdown()
