# Arma la carpeta para subir a Netlify (link de prueba): solo la página y las fotos que se usan. Con noindex.
import csv, os, re, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
h = open('beautystore/index.html', encoding='utf-8', newline='').read()
# limpieza en la página base (una sola vez)
h = re.sub(r'\s*<article class="prod" data-cat=.*?</article>', '', h, flags=re.S)
h = h.replace('<b>Propuesta de diseño</b> para Beauty Store · Con fotos de su Instagram · Precios se completan con ustedes', '<b>Página de prueba</b> · Todavía estamos cargando productos')
h = h.replace('<p style="margin-top:8px">Propuesta de diseño</p>', '')
h = h.replace('<title>Beauty Store · Juli &amp; Ro · Propuesta de diseño</title>', '<title>Beauty Store · Juli &amp; Ro</title>')
h = h.replace('Página de muestra: el pedido todavía no está conectado al número del local.', 'El pedido se manda por WhatsApp y se paga directo con el local.')
h = h.replace('.catch(function(){/* si la planilla no carga, quedan los productos de muestra */})', '.catch(function(){$("#portadas").innerHTML="<p>No pudimos cargar los productos. Recargá la página o escribinos por WhatsApp.</p>"})')
h = h.replace(' (o si la planilla no carga) = se ven los productos de muestra que están escritos en la página.', ' = no se ven productos.')
h = h.replace('<div class="propuesta"><b>Página de prueba</b> · Todavía estamos cargando productos</div>', '')  # 2026-12-02: publicada de verdad (Tamy)
if 'noindex' not in h:
    h = h.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n<meta name="robots" content="noindex">', 1)
open('beautystore/index.html', 'w', encoding='utf-8', newline='').write(h)
D = 'C:/Users/Tamara/Downloads/BEAUTY STORE - SUBIR A NETLIFY'
os.makedirs(D + '/img', exist_ok=True)
shutil.copy('beautystore/index.html', D)
usa = set(re.findall(r'img/([\w.-]+\.\w+)', h)) | {r['foto'] for r in csv.DictReader(open('BeautyStore-productos.csv', encoding='utf-8', newline=''))}
falta = [n for n in usa if not os.path.exists('beautystore/img/' + n)]
for n in usa - set(falta):
    shutil.copy('beautystore/img/' + n, D + '/img')
print(len(usa), 'imágenes; faltan', falta, '| noindex', 'noindex' in h, '| muestra', 'Primont Signature' in h)
