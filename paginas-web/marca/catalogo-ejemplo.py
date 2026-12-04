# Catálogo de EJEMPLO (negocio inventado) para mostrar en el carrusel y el reel del servicio "catálogo PDF" (2026-12-03).
# No usa datos de clientas. Sale marca/catalogo-ejemplo.html con el mismo diseño que el de Beauty Store.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
plata = lambda n: '$ ' + f'{round(n):,}'.replace(',', '.')
M = {
 'Línea Argán': [('Shampoo Argán 300 ml','Shampoo',9800),('Acondicionador Argán 300 ml','Acondicionador',9800),('Máscara Argán 250 g','Máscaras',12500),('Sérum Argán 30 ml','Sérum',8900)],
 'Línea Keratina': [('Shampoo Keratina 300 ml','Shampoo',8500),('Máscara Keratina 500 g','Máscaras',15900),('Ampolla Keratina 15 ml','Ampollas',2300)],
 'Línea Rulos': [('Crema de Peinar Rulos 250 g','Cremas de peinar',7900),('Gel Definidor 200 ml','Fijación',6500)],
 'Accesorios': [('Cepillo Ondas','Cepillos',8500),('Plancha Cerámica','Planchas',79500)],
}
b = []
for marca, ps in M.items():
    f = ''.join(f'<tr><td>{n}{" <em>Sin stock</em>" if n=="Sérum Argán 30 ml" else ""}<small>{c}</small></td><td>{plata(p)}</td><td>{plata(p*.9)}</td><td>{plata(p*.8)}</td></tr>' for n, c, p in ps)
    b.append(f'<section><h2>{marca}</h2><table><thead><tr><th>Descripción</th><th>Público</th><th>Profesional</th><th>Mayorista*</th></tr></thead><tbody>{f}</tbody></table></section>')
html = '''<!doctype html><html lang="es"><meta charset="utf-8"><title>Catálogo de ejemplo</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400&family=Jost:wght@300;400;500&display=block" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0;padding:0}body{width:794px;padding:40px 44px;font:300 13px/1.3 Jost;color:#111;background:#fff}
header{background:#111;color:#fff;padding:22px 28px;display:flex;align-items:center;gap:22px;margin-bottom:18px}
.logo{width:80px;height:80px;border-radius:50%;border:1.5px dashed #fff8;display:grid;place-items:center;font:400 11px Jost;letter-spacing:.2em}
header small{font:400 10px Jost;letter-spacing:.22em;text-transform:uppercase}header h1{font:italic 400 36px/1.1 "Cormorant Garamond"}
header .d{margin-left:auto;text-align:right;font-size:12px;line-height:1.6}
.nota{background:#f3f3f1;padding:10px 16px;font-size:12px;margin-bottom:16px}section{margin-bottom:16px}
h2{font:500 16px Jost;letter-spacing:.06em;text-transform:uppercase;border-bottom:2px solid #111;padding-bottom:4px;margin-bottom:4px}
table{width:100%;border-collapse:collapse}th{text-align:left;font:500 11px Jost;letter-spacing:.08em;text-transform:uppercase;color:#555;padding:5px 7px}
td{padding:6px 7px;border-bottom:1px solid #ddd;vertical-align:top}th:nth-child(n+2),td:nth-child(n+2){text-align:right;white-space:nowrap;width:96px}td:nth-child(2){font-weight:500}
td small{display:block;font-size:10.5px;color:#777}td em{font-style:normal;font-size:10px;background:#111;color:#fff;padding:1px 6px;margin-left:6px}</style><body>
<header><div class="logo">TU LOGO</div><div><small>Catálogo</small><h1>Tu Negocio</h1><small>Ejemplo</small></div><div class="d">Precios al 3 de diciembre<br>Pedidos por <b>WhatsApp</b></div></header>
<p class="nota"><b>Profesional:</b> 10 % menos. <b>*Mayorista:</b> 20 % menos desde 60 productos.</p>''' + ''.join(b) + '</body></html>'
open('catalogo-ejemplo.html', 'w', encoding='utf-8').write(html)
