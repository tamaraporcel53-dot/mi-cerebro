# Arma Renuova. Uso (desde paginas-web): python renuova/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'renuova/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)


def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)


r('</style>', '''h1 em,h2 em{color:var(--primario);font-family:Lora,serif;font-weight:400}.serv{border-top:3px solid var(--primario)}.serv .info{padding:26px}.serv p{display:block!important}
.f1,.f2{overflow:hidden}.f1 img{transform:scale(1.3);transform-origin:50% 92%}.f2 img{transform:scale(1.9);transform-origin:50% 48%}
#combo{background:#2b211a;color:#f7f0e7}#combo .eyebrow,#combo h2 em{color:#d9b98f}#combo .lead{color:#d5c9bb}
.tabs{display:flex;gap:10px;margin:26px 0 20px}.tabs button,.zonas button{min-height:48px;padding:0 20px;border-radius:999px;border:1px solid #ffffff4d;background:none;color:inherit;font:500 16px Poppins,sans-serif;cursor:pointer}
.tabs button[aria-pressed=true]{background:#f7f0e7;color:#2b211a}.zonas{display:flex;flex-wrap:wrap;gap:10px}.zonas button[hidden]{display:none}.zonas button::before{content:"+ ";opacity:.7}.zonas button[aria-pressed=true]{background:#d9b98f;color:#2b211a;border-color:#d9b98f}.zonas button[aria-pressed=true]::before{content:"✓ "}
.resumen{margin-top:26px;padding:24px;border:1px solid #ffffff33;border-radius:20px;display:flex;gap:20px;justify-content:space-between;align-items:center;flex-wrap:wrap}.resumen p{font-size:18px;max-width:48ch}.resumen .btn{background:#f7f0e7;color:#2b211a;border-color:#f7f0e7}.resumen .btn[aria-disabled=true]{opacity:.5}
.promo{border:1px solid var(--primario);border-radius:24px;padding:clamp(24px,4vw,44px);display:flex;gap:28px;align-items:center;justify-content:space-between;flex-wrap:wrap}.promo b{display:block;font:500 clamp(40px,6vw,60px)/1.1 Poppins,sans-serif;color:var(--primario)}.promo small{color:var(--suave);font-size:14px}
@media(max-width:820px){.servs{grid-template-columns:1fr!important}section{padding-block:44px}.hero .chips{display:none}.hero p{margin-bottom:20px}.resumen .btn{width:100%}}
</style>''')
Z = [('Mujer', x) for x in ('Rostro', 'Axilas', 'Cavado completo', 'Tira de cola', 'Media pierna', 'Piernas completas')] + \
    [('Hombre', x) for x in ('Pecho', 'Abdomen', 'Espalda', 'Piernas completas')]
zonas = ''.join(f'<button type="button" data-p="{p}" data-z="{z}" aria-pressed="false"{" hidden" if p == "Hombre" else ""}>{z}</button>' for p, z in Z)
r('<section id="servicios">', f'''<section id="combo"><div class="wrap"><span class="eyebrow">Tu combo</span><h2>Armá tu <em>combo de zonas</em></h2><p class="lead" style="margin-top:12px">Tocá las zonas que querés hacerte y te llega la consulta armada.</p>
<div class="tabs" role="group" aria-label="Para quién"><button type="button" data-t="Mujer" aria-pressed="true">Mujer</button><button type="button" data-t="Hombre" aria-pressed="false">Hombre</button></div>
<div class="zonas" role="group" aria-label="Zonas">{zonas}</div>
<div class="resumen"><p id="c-txt" aria-live="polite">Todavía no elegiste ninguna zona.</p><a class="btn" id="c-wa" href="#combo" aria-disabled="true">Consultar mi combo</a></div></div></section>
<section id="promo"><div class="wrap"><span class="eyebrow">Promo</span><div class="promo"><div><h2>Combo <em>4 zonas</em></h2><p class="lead" style="margin-top:10px">Axilas, cavado completo, tira de cola y media pierna.</p></div><div><b>$ 18.900</b><small>Promo publicada en su Instagram el 11/11/2026. Consultá vigencia.</small></div></div></div></section>
<section id="servicios">''')
r('te llega la consulta armada', 'la consulta se arma sola en WhatsApp')
r('<ul class="menu" id="menu">', '<ul class="menu" id="menu"><li><a href="#combo">Armá tu combo</a></li><li><a href="#promo">Promo</a></li>')
r('<a href="#servicios" class="btn">Ver servicios</a>', '<a href="#combo" class="btn">Armar mi combo</a>')
r('</body>', '''<script>
(function(){var q=function(x){return [].slice.call(document.querySelectorAll(x))},t="Mujer",NL=String.fromCharCode(10),txt=document.getElementById("c-txt"),a=document.getElementById("c-wa");
function pinta(){var z=q(".zonas [aria-pressed=true]").map(function(b){return b.dataset.z}),ok=z.length>0;
txt.textContent=ok?t+" · "+z.join(", "):"Todavía no elegiste ninguna zona.";a.setAttribute("aria-disabled",!ok);
if(ok){a.href="https://wa.me/5492216061041?text="+encodeURIComponent("¡Hola Renuova! Armé mi combo en la página:"+NL+"• Para: "+t+NL+"• Zonas: "+z.join(", ")+NL+"¿Qué precio tiene y qué turnos hay?");a.target="_blank";a.rel="noopener"}else{a.href="#combo";a.removeAttribute("target")}}
q(".tabs button").forEach(function(b){b.onclick=function(){t=b.dataset.t;q(".tabs button").forEach(function(x){x.setAttribute("aria-pressed",x===b)});q(".zonas button").forEach(function(x){x.hidden=x.dataset.p!==t;x.setAttribute("aria-pressed",false)});pinta()}});
q(".zonas button").forEach(function(b){b.onclick=function(){b.setAttribute("aria-pressed",b.getAttribute("aria-pressed")!=="true");pinta()}})})();
</script></body>''')
(B / 'renuova/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / 'Renuova'
(out / 'no mandar').mkdir(parents=True, exist_ok=True)
(out / 'no mandar/pagina-completa-Renuova.html').write_text(g.archivo_unico(s, B / 'renuova/img'), encoding='utf-8')
sv = g.servidor()
for f, m, sec in (('1-inicio', 'tel', None), ('2-arma-tu-combo', 'tel', 'combo'), ('3-promo', 'tel', 'promo'), ('4-turno', 'tel', 'reservar'), ('compu', 'compu', None), ('compu-combo', 'compu', 'combo')):
    g.captura(str(out / (f + '.png')), 'renuova', m, sec)
sv.shutdown()
