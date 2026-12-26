# Catálogo de muestra de Alejandra en PDF, tamaño celular. Uso (desde paginas-web): python -I alejandra/catalogo.py
import json, pathlib, subprocess, os, html
from urllib.parse import quote
B = pathlib.Path(__file__).resolve().parent
d = json.loads((B / 'datos.json').read_text(encoding='utf-8'))
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = pathlib.Path.home() / 'Downloads/Propuestas' / d['carpeta'] / 'CATALOGO DE MUESTRA - Alejandra Cosmetologa.pdf'
TEL = dict(d['datos_contacto'])['WhatsApp']
e = html.escape
wa = lambda t: f"https://wa.me/{d['whatsapp']}?text={quote('¡Hola Alejandra! Vi tu catálogo y quiero consultar por ' + t)}"


def item(s):
    return f'''<article><img src="img/{s['foto']}" alt=""><div class="t"><h2>{e(s['nombre'])}</h2><p>{e(s['texto'])}</p>
<div class="pie"><span>Precio <b>{e(s['precio'])}</b></span><a class="btn" href="{wa(s['nombre'])}">Pedir turno</a></div></div></article>'''


S = d['servicios']
hojas = ''.join(f'<section class="dos">{item(S[i])}{item(S[i + 1])}</section>' for i in range(0, 6, 2))
pasos = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in [
    ('Peeling vegetal', 'Limpia los poros y prepara la piel.'), ('Limpieza ultrasónica', 'Retira impurezas y da luminosidad.'),
    ('Electroporación con ácido hialurónico', 'Hidratación con una técnica suave.'), ('Máscara LED de fototerapia', 'Luz para revitalizar la piel.'),
    ('Máscara hidroplástica de cereza', 'Un cierre fresco que ayuda a retener la humedad.')])
doc = f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Catálogo de tratamientos - Alejandra, cosmetóloga</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gilda+Display&family=Cormorant+Garamond:ital,wght@1,500&family=Jost:wght@400;500;600&display=block">
<style>
@page{{size:540px 960px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font:400 18px/1.45 Jost,sans-serif;color:#2F2D26;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
section{{width:540px;height:960px;overflow:hidden;break-after:page;position:relative;background:#FCF9F6}}section:last-child{{break-after:auto}}
h1,h2{{font-family:"Gilda Display",serif;font-weight:400;line-height:1.12}}em{{font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;font-size:1.08em;color:#A2563F}}
img{{display:block;object-fit:cover;width:100%}}a{{color:inherit;text-decoration:none}}
.btn{{display:inline-block;background:#5A6140;color:#fff;font-weight:500;border-radius:99px;padding:10px 22px;font-size:17px}}
.tapa{{background:#F3E7E0;padding:46px 40px 0;text-align:center}}.tapa img{{width:400px;height:480px;margin:0 auto 34px;border-radius:200px 200px 22px 22px;object-position:50% 25%}}
.tapa h1{{font-size:50px}}.tapa p{{font-size:20px;margin-top:14px;color:#5F5A4F}}.tapa .q{{font:400 28px "Gilda Display",serif;margin:0 0 26px;color:#2F2D26}}
.nota{{position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:14.5px;color:#6A665B}}
.dos article{{height:480px;display:flex;flex-direction:column}}.dos article+article{{background:#F3E7E0}}.dos img{{height:238px;object-position:50% 45%}}
.t{{padding:18px 34px 20px;flex:1;display:flex;flex-direction:column}}.t h2{{font-size:29px;margin-bottom:7px}}.t p{{color:#4F4B41;flex:1}}
.pie{{display:flex;justify-content:space-between;align-items:center}}.pie b{{font:400 23px "Gilda Display",serif;margin-left:6px;color:#A2563F}}
.ses{{background:#3C4229;color:#FBF6F0}}.ses img{{height:300px;object-position:50% 45%}}.ses .in{{padding:30px 38px}}.ses h2{{font-size:37px}}.ses em{{color:#F0BFAC}}
ol{{list-style:none;counter-reset:p;margin:20px 0 26px}}li{{counter-increment:p;position:relative;padding:9px 0 9px 46px}}li:before{{content:counter(p);position:absolute;left:0;top:13px;width:31px;height:31px;border-radius:50%;background:#F0D3C6;color:#2F2D26;display:grid;place-items:center;font-size:16px}}
li b{{display:block;font-weight:500}}li span{{font-size:16px;color:#DEDCCB}}.ses .btn{{background:#F0D3C6;color:#2F2D26}}.ses .btn+.btn{{background:none;border:1.5px solid #F0D3C6;color:#fff;margin-left:8px;padding:9px 20px}}
.fin{{background:#F3E7E0;padding:84px 44px}}.fin h1{{font-size:46px;margin-bottom:22px}}.fin p{{font-size:20px;color:#4F4B41;margin-bottom:18px}}
.fin dl{{margin:30px 0 34px;border-top:1px solid #D5BFB3}}.fin dl div{{display:flex;justify-content:space-between;gap:20px;padding:15px 0;border-bottom:1px solid #D5BFB3;font-size:18px}}.fin dt{{color:#5F5A4F}}.fin dd{{font-weight:500}}.fin .btn{{font-size:20px;padding:15px 30px}}
</style>
<section class="tapa"><div class="q">Alejandra, cosmetóloga</div><img src="img/hero.jpg" alt=""><h1>Catálogo de <em>tratamientos</em></h1><p>Morón, Buenos Aires</p><div class="nota">Catálogo de muestra, con fotos de ejemplo</div></section>
{hojas}
<section class="ses"><img src="img/led.jpg" alt=""><div class="in"><h2>Renovación facial en <em>5 pasos</em></h2><ol>{pasos}</ol><a class="btn" href="{wa('la Sesión de Renovación Facial')}">Pedir esta sesión</a><a class="btn" href="{wa('el voucher de regalo')}">Regalar un voucher</a></div></section>
<section class="fin"><h1>Pedí tu <em>turno</em></h1><p>Trabajo exclusivamente con productos aprobados por ANMAT.</p><p>Si no sabés qué tratamiento elegir, escribime y lo vemos juntas.</p>
<dl><div><dt>WhatsApp</dt><dd>{TEL}</dd></div><div><dt>Instagram</dt><dd>@{d['instagram']}</dd></div><div><dt>Zona</dt><dd>Morón, Buenos Aires</dd></div><div><dt>Atención</dt><dd>Con turno previo</dd></div></dl>
<a class="btn" href="{wa('un turno')}">Escribirme por WhatsApp</a><div class="nota">Catálogo de muestra, con fotos de ejemplo</div></section></html>'''
(B / 'catalogo.html').write_text(doc, encoding='utf-8')
subprocess.run([EDGE, '--headless', '--disable-gpu', '--no-first-run', f"--user-data-dir={os.environ['TEMP']}/ale-pdf", '--virtual-time-budget=9000',
                '--no-pdf-header-footer', f'--print-to-pdf={OUT}', (B / 'catalogo.html').as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
print(OUT, OUT.stat().st_size // 1024, 'KB', OUT.read_bytes().count(b'/URI ('), 'links')
