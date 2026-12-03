# 2026-12-02: PARTE 2 (8 productos, zip productos-juli-2026-12-02-parte2.zip). Mismo método que BeautyStore-productos-juli-0212.py. Antes: 10 productos (además se sumaron al TEST del index.html a mano) que mandó Juli por WhatsApp (zip productos-juli-2026-12-02-final.zip).
# Copia las fotos a beautystore/img, agrega las filas a BeautyStore-productos.csv y arma
# Descargas/BEAUTY STORE - productos nuevos para pegar (parte 2).txt (una fila por línea, separada por tabulaciones,
# para pegar directo en la planilla de Google). Correr una sola vez.
import csv, os, shutil, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]  # carpeta productos-juli-2026-12-02 ya descomprimida
COLS = ['nombre', 'marca', 'descripcion', 'precio', 'precio mayorista', 'categoria', 'foto', 'mostrar', 'nota', 'modo de uso', 'contenido']

P = [
    (1, 'Crema Facial Anti-Arrugas 100 g', 'Adermicina', 'Cuidado facial', 9500, '100 g',
     'Crema facial reafirmante y remodeladora, día y noche, para pieles maduras. Con ácido hialurónico, niacinamida y vitamina E: mejora la apariencia de arrugas y líneas de expresión, aporta firmeza y elasticidad y previene el envejecimiento prematuro. Textura ultra liviana, de rápida absorción, no obstruye los poros, sin sensación grasosa.',
     'Uso diario. Aplicar sobre la piel limpia y seca con un suave masaje, desde el centro hacia afuera en el rostro y en forma ascendente en papada, cuello y escote.'),
    (2, 'Crema Facial Humectante 100 g', 'Adermicina', 'Cuidado facial', 9500, '100 g',
     'Crema facial humectante que mantiene la piel hidratada y fresca desde la primera aplicación. Con niacinamida, que fortalece la barrera de la piel, y protección contra la polución. Apta para todo tipo de clima. Textura ultra liviana, de rápida absorción, no obstruye los poros, sin sensación grasosa. Apto vegano.',
     'Uso diario. Aplicar sobre la piel limpia y seca con un suave masaje, desde el centro hacia afuera en el rostro y en forma ascendente en papada, cuello y escote.'),
    (3, 'Crema Facial Unificadora 100 g', 'Adermicina', 'Cuidado facial', 9500, '100 g',
     'Crema facial que hidrata y unifica el tono de la piel, con efecto aclarante. Sus activos despigmentantes logran una piel más uniforme y luminosa. Textura ultra liviana, de rápida absorción, no obstruye los poros, sin sensación grasosa.',
     'Uso diario. Aplicar sobre la piel limpia y seca con un suave masaje, desde el centro hacia afuera en el rostro y en forma ascendente en papada, cuello y escote.'),
    (4, 'Protector Térmico Thermal Protector 250 ml', 'La Puissance', 'Protector térmico', 18000, '250 ml',
     'Protector térmico en spray para todo tipo de cabello, con extracto de té verde antioxidante, ácido hialurónico y filtro UV. Crea una barrera contra el calor de planchitas, secadores y bucleras, rellena los microporos de la fibra capilar y da acondicionamiento y brillo.',
     'Rociar el cabello y distribuir con peine fino antes de usar planchita, buclera o secador.'),
    (5, 'Sérum Óleos Vitales 30 ml', 'System 3', 'Sérum', 7500, '30 ml',
     'Sérum con extractos de argán, macadamia, lino, oliva y almendras. Da brillo, luminosidad y nutrición; regenera la cutícula, hidrata, controla el frizz y actúa como protector térmico con planchita o secador. Frasco con tapa dosificadora.',
     'Aplicar unas gotas en la palma de las manos y distribuir en largos y puntas sobre el cabello seco. Peinar o secar.'),
    (6, 'Ampolla Argán 15 ml', 'Fidelité', 'Ampollas', 2400, '15 ml',
     'Ampolla intensiva Argán, tratamiento restaurador (precio por unidad). Con aceite virgen de argán, omega 3 y 9 y vitamina E: hidratación profunda y brillo para cabellos muy secos, dañados y maltratados. Repara y nutre la fibra capilar.',
     'Si tiene partes blancas, sumergir la ampolla en agua tibia hasta que se vea transparente. Mezclar los 15 ml con 120 ml de agua tibia en el shaker Fidelité hasta formar una crema. Aplicar sobre el cabello lavado y húmedo, evitando las raíces. Dejar actuar mínimo 10 minutos y enjuagar. Para recuperación intensiva, dos veces por semana.'),
    (7, 'Perfume Shine Gold Rose Woman EDP 100 ml', 'Wellington', 'Perfumes', 40900, '100 ml',
     'Eau de parfum floral, elegante y femenina. Salida: flor de naranja (azahar) y bergamota. Corazón: nardo y jazmín. Fondo: vainilla y almizcle.', ''),
    (8, 'Cepillo Ultraliviano Ondas C2302', 'Jessamy', 'Accesorios, Cepillos', 8500, '',
     'Cepillo ultraliviano para cabello con rulos u ondas. Diseño ergonómico que evita la fatiga de la muñeca, cerdas suaves y flexibles que desenredan sin dolor y mango antideslizante. Color: negro. Medidas: 24 x 7,7 x 3 cm.', ''),
]

fotos = {int(f[:2]): f for f in os.listdir(os.path.join(SRC, 'fotos'))}
filas = []
for n, nom, marca, cat, precio, cont, desc, uso in P:
    f = fotos[n]
    dest = f[3:]  # sin el número
    shutil.copy(os.path.join(SRC, 'fotos', f), 'beautystore/img/' + dest)
    filas.append({'nombre': nom, 'marca': marca, 'descripcion': desc, 'precio': str(precio), 'precio mayorista': '',
                  'categoria': cat, 'foto': dest, 'mostrar': 'si', 'nota': '', 'modo de uso': uso, 'contenido': cont})

with open('BeautyStore-productos.csv', 'a', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, COLS)
    for r in filas:
        w.writerow(r)

with open('C:/Users/Tamara/Downloads/BEAUTY STORE - productos nuevos para pegar (parte 2).txt', 'w', encoding='utf-8', newline='') as fh:
    for r in filas:
        fh.write('\t'.join(r[c].replace('\t', ' ').replace('\n', ' ') for c in COLS) + '\r\n')
print(len(filas), 'productos')
