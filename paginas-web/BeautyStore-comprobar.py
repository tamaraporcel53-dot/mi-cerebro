# Compara la planilla publicada con BeautyStore-productos.csv
import csv, re, random, urllib.request
h = open('beautystore/index.html', encoding='utf-8').read()
u = re.search(r'PLANILLA="([^"]+)"', h).group(1) + '&t=' + str(random.random())
open('BeautyStore-hoja-publicada.csv', 'wb').write(urllib.request.urlopen(u, timeout=60).read())
g = lambda f: [[c.replace(chr(13), '') for c in r] for r in csv.reader(open(f, encoding='utf-8', newline=''))]
a, b = g('BeautyStore-productos.csv'), g('BeautyStore-hoja-publicada.csv')
print(len(a) - 1, len(b) - 1, 'distintas:', [i for i, (x, y) in enumerate(zip(a, b)) if x != y[:11]])
