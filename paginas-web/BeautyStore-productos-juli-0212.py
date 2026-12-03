# 2026-12-02: 10 productos (además se sumaron al TEST del index.html a mano) que mandó Juli por WhatsApp (zip productos-juli-2026-12-02-final.zip).
# Copia las fotos a beautystore/img, agrega las filas a BeautyStore-productos.csv y arma
# Descargas/BEAUTY STORE - productos nuevos para pegar.txt (una fila por línea, separada por tabulaciones,
# para pegar directo en la planilla de Google). Correr una sola vez.
import csv, os, shutil, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]  # carpeta productos-juli-2026-12-02 ya descomprimida
COLS = ['nombre', 'marca', 'descripcion', 'precio', 'precio mayorista', 'categoria', 'foto', 'mostrar', 'nota', 'modo de uso', 'contenido']

P = [
    # (n.º foto, nombre, marca, categoria, precio, contenido, descripcion, modo de uso)
    (1, 'Máscara Hidro-Plex 300 ml', 'Fithocolor', 'Máscaras y tratamientos', 12500, '300 ml',
     'Tratamiento Hidro-Plex de Fithocolor Profesional: fortalece, nutre y vigoriza el cabello. Con keratina, colágeno y elastina. Cruelty free.', ''),
    (2, 'Gel de Peinado Non Oil 250 ml', 'Fithocolor', 'Geles y fijación', 6900, '250 ml',
     'Gel de peinado NON OIL. Fijación fuerte y duradera sin dejar residuos ni apelmazar el cabello. Fórmula ligera y de rápido secado: da control y definición para cualquier estilo, manteniendo el cabello suave y manejable.', ''),
    (3, 'Alisado sin Formol Lumino Liss 250 g', 'Luminoliss', 'Alisados', 34000, '250 g',
     'Alisado SIN FORMOL de uso profesional, con ácido láctico, aceite de coco y keratina hidrolizada. Lacio perfecto aún en cabellos muy rebeldes, con brillo y suavidad por muchos meses. Ácido láctico: alisa y reconstruye, con efecto botox (rellenador). Aceite de coco: nutre, da movimiento, combate el frizz y mejora las puntas abiertas. Keratina hidrolizada: suaviza, fortalece y da brillo. No se recomienda en cabellos completamente canosos o blancos (la plancha a alta temperatura los amarillea).',
     'Uso profesional. Lavar 2 o 3 veces con shampoo anti-residuos, sin acondicionador. Secar al 100% y aplicar en mechas finas sin tocar el cuero cabelludo. Dejar actuar de 30 a 120 minutos con gorra térmica. Enjuagar entre un 80% y un 100%, hacer brushing y planchar (mínimo 180 °C; en cabellos gruesos hasta 240 °C). Después, usar shampoo y máscara sin sulfatos.'),
    (4, 'Máscara Botox Extreme 240 g', 'Frilayp', 'Máscaras y tratamientos', 6500, '240 g',
     'Máscara BTX Extreme: reparación intensiva para un cabello más fuerte y saludable. Reconstruye la fibra capilar y devuelve brillo, fuerza y suavidad desde la primera aplicación. Ideal para cabellos muy dañados, quebradizos o porosos; procesados con alisados, color o decoloración; o que necesitan nutrición profunda.', ''),
    (5, 'Shampoo Botox Extreme 370 ml', 'Frilayp', 'Shampoo', 6500, '370 ml',
     'Shampoo BTX Extreme: limpieza suave con poder reparador. Limpia sin resecar y prepara el cabello para el tratamiento. Para cabellos secos o deshidratados, dañados por calor o tintura, o que buscan más suavidad y control de frizz.', ''),
    (6, 'Tratamiento Silver 240 g', 'Frilayp', 'Máscaras y tratamientos', 6500, '240 g',
     'Tratamiento capilar intensivo Silver: neutraliza los tonos cálidos y refuerza los colores platinados y cenizos. Para cabellos grises y blancos.', ''),
    (7, 'Acondicionador Botox Extreme 370 ml', 'Frilayp', 'Acondicionador', 6500, '370 ml',
     'Acondicionador BTX Extreme: hidratación inmediata y brillo visible. Desenreda al instante, fortalece y suaviza la fibra capilar. Con efecto botox, ayuda a reparar y proteger el cabello sin apelmazar.', ''),
    (8, 'Body Splash Dieciocho 135 ml', 'Cher', 'Perfumes', 20900, '135 ml',
     'Body splash Floral Chipre, ideal para la rutina diaria. Notas de salida: gardenia, naranja y mandarina. Corazón: patchouli, cera de abeja y caramelo. Fondo: miel, jazmín y flor de azahar.', ''),
    (9, 'Set Dieciocho Elixir EDP 100 ml + Body Splash 50 ml', 'Cher', 'Perfumes', 55000, '100 ml + 50 ml',
     'Set de regalo: Cher Dieciocho Elixir Eau de Parfum 100 ml + Body Splash 50 ml. Fragancia intensa y sofisticada. Salida: bergamota italiana, flor de naranjo y jengibre. Corazón: genet aurea, miel y hedione. Fondo: cashmeran, bálsamo de benjuí, ambroxan y caramelo. Estela cálida, envolvente y de gran duración.', ''),
    (10, 'Protector Térmico 200 ml', 'Opción', 'Protector térmico', 9400, '200 ml',
     'Protector térmico con queratina vegetal y glicerina, para todo tipo de cabello. Protege del calor (hasta 230 °C), del sol (con filtro solar) y cuida el color. Brillo y suavidad, desenreda, controla el frizz, sella la cutícula, prolonga el brushing y retrasa las puntas abiertas.', ''),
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

with open('C:/Users/Tamara/Downloads/BEAUTY STORE - productos nuevos para pegar.txt', 'w', encoding='utf-8', newline='') as fh:
    for r in filas:
        fh.write('\t'.join(r[c].replace('\t', ' ').replace('\n', ' ') for c in COLS) + '\r\n')
print(len(filas), 'productos')
