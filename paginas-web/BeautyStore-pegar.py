# Pasa BeautyStore-productos.csv a texto para pegar en Google Sheets
import csv
N, TAB = chr(10), chr(9)
rows = list(csv.reader(open('BeautyStore-productos.csv', encoding='utf-8', newline='')))
q = lambda s: '"' + s.replace('"', '""') + '"' if N in s else s
open('BeautyStore-pegar.tsv', 'w', encoding='utf-8', newline='').write((chr(13) + N).join(TAB.join(map(q, r)) for r in rows))
print(len(rows) - 1, 'filas')
