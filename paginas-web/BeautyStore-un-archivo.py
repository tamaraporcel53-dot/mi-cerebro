# Arma una copia de la página en UN archivo (fotos y productos adentro), para mirar con doble clic.
import base64, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
h = open('beautystore/index.html', encoding='utf-8').read()
c = open('BeautyStore-productos.csv', encoding='utf-8', newline='').read()
def b64(n):
    e = n.rsplit('.', 1)[1].lower()
    return 'data:image/%s;base64,%s' % ({'jpg': 'jpeg', 'svg': 'svg+xml'}.get(e, e), base64.b64encode(open('beautystore/img/' + n, 'rb').read()).decode())
fotos = sorted(set(re.findall(r'fidelite-[\w-]+\.jpg|jessamy-[\w-]+\.jpg|xzn-[\w-]+\.jpg|revlon-[\w-]+\.jpg|lovely-[\w-]+\.jpg', c)))
h = re.sub(r'img/([\w.-]+\.(?:jpg|jpeg|png|webp|svg))', lambda m: b64(m.group(1)) if os.path.exists('beautystore/img/' + m.group(1)) else m.group(0), h)
a = 'return f?"img/"+f:'
assert h.count(a) == 1
h = h.replace(a, 'return f?(window.FOTOS[f]||f):')
s = '<script>window.FOTOS=%s;window.CSV_LOCAL=%s;(function(){var f=window.fetch;window.fetch=function(u){if(String(u).indexOf("gid=0")>-1)return Promise.resolve({ok:true,text:function(){return Promise.resolve(window.CSV_LOCAL)}});return f.apply(window,arguments)}})();</script>' % (json.dumps({n: b64(n) for n in fotos}), json.dumps(c).replace('</', '<\\/'))
h = h.replace('</head>', s + '</head>', 1)
open('C:/Users/Tamara/Downloads/BEAUTY STORE - LA ACTUAL.html', 'w', encoding='utf-8').write(h)
print(len(fotos), 'fotos', round(len(h) / 1e6, 1), 'MB')
