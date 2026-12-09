# Arma Bernarda Beauty (sin WhatsApp público: turnos por DM). Uso (desde paginas-web): python -I bernarda/armar.py
import sys, json, pathlib
B = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
d = json.loads((B / 'bernarda/datos.json').read_text(encoding='utf-8'))
s = g.armar(d)
s = s.replace('</style>', '.serv .info p{display:block!important}\n.wa{display:none!important}\n</style>', 1)
(B / 'bernarda/index.html').write_text(s, encoding='utf-8')
out = g.DESCARGAS / d['carpeta']
out.mkdir(parents=True, exist_ok=True)
(out / 'pagina-completa-BernardaBeauty.html').write_text(g.archivo_unico(s, B / 'bernarda/img'), encoding='utf-8')
print('Listo:', out)
