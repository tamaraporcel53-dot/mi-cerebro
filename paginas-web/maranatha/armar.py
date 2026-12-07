# Arma Maranatha Beauty (2026-12-07). Uso (desde paginas-web): python maranatha/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'maranatha/datos.json').read_text(encoding='utf-8'))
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
D = [('p11', 'Mármol rosado', 'Uñas'), ('v12', 'Francesa azul con dorado', 'Uñas'), ('p13', 'Almendradas color vino', 'Uñas'),
     ('p14', 'Baby boomer', 'Uñas'), ('v08', 'Mi mesa de trabajo', 'El estudio'), ('v15', 'El estudio', 'El estudio')]
cards = ''.join(f'<button type="button" data-c="{c}" data-n="{n}" aria-pressed="false"><img src="img/{f}.jpg" alt="{n}" loading="lazy"><span>{n}</span></button>' for f, n, c in D)
fil = ''.join(f'<button type="button" data-f="{x}" aria-pressed="{"true" if x == "Todos" else "false"}">{x}</button>' for x in ('Todos', 'Uñas', 'El estudio'))
r('<section class="alt" id="visitanos">', f'''<section id="disenos"><div class="wrap"><span class="eyebrow">Meus trabalhos</span><h2>Qual você <em>amou?</em></h2><p class="lead" style="margin-top:12px">Toque no trabalho que você gostou e ele entra sozinho no seu pedido de horário.</p>
<div class="filtros" role="group" aria-label="Filtrar fotos">{fil}</div><div class="dis">{cards}</div>
<div class="elegi"><span id="d-txt" aria-live="polite">Você ainda não escolheu nenhum.</span><a class="btn btn-lleno" href="#reservar">Agendar horário</a></div></div></section>
<section id="como"><div class="wrap"><span class="eyebrow">Fácil</span><h2>Seu horário em <em>três passos</em></h2><ol class="pasos"><li><i>1</i><b>Escolha</b><p>Seu serviço e o trabalho que você gostou.</p></li><li><i>2</i><b>Me chame</b><p>A mensagem se monta sozinha e chega no meu WhatsApp.</p></li><li><i>3</i><b>Confirmamos</b><p>Eu te passo o dia e o horário.</p></li></ol></div></section>
<section class="alt" id="visitanos">''')
r('<li><a href="#visitanos">', '<li><a href="#disenos">Trabalhos</a></li><li><a href="#visitanos">')
r('</body>', '''<script>
(function(){var q=function(x){return [].slice.call(document.querySelectorAll(x))},t=document.getElementById("d-txt"),n=document.getElementById("r-nota"),prev="";
q(".filtros button").forEach(function(b){b.onclick=function(){q(".filtros button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});q(".dis button").forEach(function(x){x.hidden=b.dataset.f!=="Todos"&&x.dataset.c!==b.dataset.f})}});
q(".dis button").forEach(function(b){b.onclick=function(){var on=b.getAttribute("aria-pressed")!=="true";q(".dis button").forEach(function(x){x.setAttribute("aria-pressed",on&&x===b)});
var nue=on?"Gostei deste trabalho: "+b.dataset.n:"",v=prev?n.value.replace(prev,"").trim():n.value.trim();n.value=[nue,v].filter(Boolean).join(String.fromCharCode(10));prev=nue;
t.textContent=on?"Você escolheu: "+b.dataset.n+" ♥":"Você ainda não escolheu nenhum."}})})();
</script></body>''')
PT = [('lang="es-AR"', 'lang="es"'), ('America/Argentina/Buenos_Aires', 'America/New_York'),
 ('Meus trabalhos', 'Mis trabajos'), ('Qual você <em>amou?</em>', '¿Cuál te <em>gustó?</em>'), ('Toque no trabalho que você gostou e ele entra sozinho no seu pedido de horário.', 'Toca el diseño que te gusta y se suma solo a tu pedido de cita.'),
 ('Você ainda não escolheu nenhum.', 'Todavía no elegiste ninguno.'), ('Agendar horário', 'Pedir cita'), ('Seu horário em <em>três passos</em>', 'Tu cita en <em>tres pasos</em>'),
 ('<b>Escolha</b><p>Seu serviço e o trabalho que você gostou.</p>', '<b>Elige</b><p>Tu servicio y el diseño que te gustó.</p>'),
 ('<b>Me chame</b><p>A mensagem se monta sozinha e chega no meu WhatsApp.</p>', '<b>Escríbeme</b><p>El mensaje se arma solo y me lo envías por Instagram.</p>'),
 ('<p>Eu te passo o dia e o horário.</p>', '<p>Te confirmo el día y la hora.</p>'), ('>Trabalhos</a>', '>Diseños</a>'), ('Gostei deste trabalho: ', 'Me gustó el diseño: '), ('"Você escolheu: "', '"Elegiste: "'),
 ('Elegí', 'Elige'), ('Escribí tu nombre', 'Escribe tu nombre'), ('Contanos lo que quieras', 'Cuéntame lo que quieras'), ('>Escribinos<', '>Escríbeme<'),
 ('Pedir turno', 'Pedir cita'), ('Pedí tu <em>turno</em>', 'Pide tu <em>cita</em>'), ('>Turnos<', '>Citas<'), ('quiero pedir turno', 'quiero pedir una cita'),
 ('¿Qué te querés hacer?', '¿Qué te quieres hacer?'), ('¿Qué día te queda bien?', '¿Qué día te queda bien?'), ('Quiero que me asesoren', 'Quiero asesoría'),
 ('Visitanos', 'Visítanos'), ('Completá', 'Completa'), ('Copiar y abrir mensaje directo', 'Copiar y abrir mensaje directo'), ('mandás', 'envías'), ('Mirá', 'Mira'), ('Tocá', 'Toca'), ('consultá', 'consulta')]
for a_, b_ in PT:
    s = s.replace(a_, b_)
(B / 'maranatha/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'Maranatha Beauty'
(out / 'no mandar').mkdir(parents=True, exist_ok=True)
(out / 'no mandar/pagina-completa-MaranathaBeauty.html').write_text(g.archivo_unico(s, B / 'maranatha/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-servicios', 'tel', 'servicios'), ('3-elegi-tu-diseno', 'tel', 'disenos'), ('4-turno', 'tel', 'reservar'), ('compu', 'compu', None), ('compu-disenos', 'compu', 'disenos')):
    g.captura(str(out / (f + '.png')), 'maranatha', m, sec)
sv.shutdown()
