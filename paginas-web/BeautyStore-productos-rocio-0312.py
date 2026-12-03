# 2026-12-03: 23 productos nuevos que mandó Rocío por WhatsApp (zip "rocio productos actualizado 10.59.zip", 24 productos;
# el n.º 2, Opción Protector Térmico 200 ml, YA estaba: solo cambia el precio 9400 -> 9500).
# Mismo método que BeautyStore-productos-juli-0212.py. Copia las fotos a beautystore/img, agrega las filas a
# BeautyStore-productos.csv, actualiza el precio del protector y arma
# Descargas/BEAUTY STORE - productos Rocio 3-12 para pegar.txt (una fila por línea, separada por tabulaciones).
# Correr una sola vez.
import csv, os, shutil, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]  # carpeta "rocio productos" ya descomprimida
COLS = ['nombre', 'marca', 'descripcion', 'precio', 'precio mayorista', 'categoria', 'foto', 'mostrar', 'nota', 'modo de uso', 'contenido']

P = [
    # (n.º foto, nombre, marca, categoria, precio ('' = Consultá precio), contenido, descripcion, modo de uso)
    (1, 'Plancha Cerámica Tourmaline D207', 'Duga', 'Accesorios, Planchas', 79500, '',
     'Plancha de placa cerámica con tecnología turmalina, ideal para alisar incluso con el cabello húmedo. 70 W de potencia, 5 niveles de temperatura (de 150 °C a 230 °C) con indicador LCD, calienta en menos de 1 minuto. Cable giratorio 360° de 150 cm. 220-240 V. Medidas: 28 x 5 x 3,5 cm; peso 428 g.',
     'Enchufar la plancha, elegir el nivel de temperatura y pasar mechón por mechón entre las placas.'),
    (3, 'Máscara Roja 300 g', 'Opción', 'Máscaras y tratamientos', 13600, '300 g',
     'Máscara con pigmento rojo: potencia los tonos rojizos mientras nutre el cabello. Aporta brillo y vitalidad al color y ayuda a mantenerlo entre coloraciones, dejando el pelo suave y flexible. Ideal para cabellos teñidos o naturales en tonos cobre, rojo o caoba.', ''),
    (4, 'Spray Fijador Firme 500 cc', 'Opción', 'Fijación y peinado', 13500, '500 cc',
     'Spray fijador con válvula fase vapor. Arma y mantiene el peinado con naturalidad, con una película fina y pareja que lo protege de la humedad. Da brillo y suavidad, y seca al instante.', ''),
    (5, 'Spray Mousse Modelador Capilar 420 cc', 'Opción', 'Fijación y peinado', 12500, '420 cc',
     'Espuma modeladora acondicionadora con siliconas, para todas las técnicas de peinado. Da duración, volumen y brillo; se distribuye en forma pareja, desenreda, fija y facilita el secado.', ''),
    (6, 'Laca Fijador Extra Firme 420 cc', 'Opción', 'Fijación y peinado', 13500, '420 cc',
     'Laca extra firme que no apelmaza: fijación direccional y brillo durante todo el día. Forma una película que protege el peinado, no queda pegajosa y se saca fácil con el cepillado.', ''),
    (7, 'Cera Pomada Mate Línea Navajas 90 g', 'Opción', 'Fijación y peinado', 10900, '90 g',
     'Pomada para peinar de acabado mate, de la Línea Navajas de Opción. Industria argentina.', ''),
    (8, 'Reparador Capilar BB Hair 10 en 1 225 ml', 'Opción', 'Tratamientos', 10500, '225 ml',
     'Reparador capilar con 10 beneficios en uno: prolonga el alisado, sella la cutícula, protege del sol, repara la fibra día a día, aporta fuerza y resistencia, nutre, hidrata en profundidad, repone queratina, disciplina y da brillo y suavidad.', ''),
    (9, 'Perfume Her Choice EDP 100 ml', 'La Rive', 'Perfumes', 44000, '100 ml',
     'Eau de parfum femenina, elegante y radiante. Salida: flor de azahar, bergamota, frutos rojos y manzana. Corazón: nardo, jazmín de la India y magnolia. Fondo: vainilla, almizcle blanco y madera de cedro.', ''),
    (10, 'Crema de Manos y Cuerpo Pieles Dañadas 100 ml', 'Evo Ordeñe', 'Cuidado corporal', 4900, '100 ml',
     'Crema para manos y cuerpo recomendada para pieles dañadas, por su alto poder regenerativo. Con triglicérido caprílico cáprico, vitamina A y aloe vera.', ''),
    (11, 'Desodorante Aerosol Active Emotion 150 ml', 'Rexona', 'Desodorantes', 3500, '150 ml',
     'Antitranspirante en aerosol con tecnología MotionSense: microcápsulas que se activan con el movimiento y liberan protección contra el mal olor y frescura. Dermatológicamente probado.', ''),
    (12, 'Desodorante Roll-On Invisible Dry 50 g', 'Dove', 'Desodorantes', 3800, '50 g',
     'Antitranspirante roll-on que no deja manchas blancas en la ropa. Con ¼ de crema humectante que cuida la piel de las axilas, sin alcohol para ayudar a reducir la irritación. Hasta 48 horas de protección.', ''),
    (13, 'Crema Humectante Nutritiva 50 g', "Pond's", 'Cuidado facial', 3900, '50 g',
     'Crema facial humectante nutritiva: hidrata, evita la resequedad y deja la piel suave y tersa. Con humectantes botánicos y extractos naturales con propiedades emolientes y antioxidantes.', ''),
    (14, 'Guantes de Nitrilo Reforzado Negro (el par)', 'Mediglove', 'Accesorios, Guantes', 1000, '1 par',
     'Guantes de nitrilo reforzado color negro, sin polvo y sin látex. Largo: 240 mm. Precio por par.', ''),
    (15, 'Máscara Reparadora Trufa Negra 250 g', 'Primont Signature', 'Máscaras y tratamientos', 30000, '250 g',
     'Tratamiento capilar a base de trufa negra para cabello teñido o tratado químicamente. Revitaliza y repara el cabello desde adentro hacia afuera, protege el color. Ideal para cabello frágil.',
     'Después del shampoo, aplicar de medios a puntas. Dejar actuar 10 a 15 minutos y enjuagar.'),
    (16, 'Acondicionador Trufa Negra 300 ml', 'Primont Signature', 'Acondicionador', '', '300 ml',
     'Acondicionador protector del color a base de trufa negra, para cabello teñido. Preserva el color por más tiempo, repara en profundidad y deja el cabello radiante y revitalizado.',
     'Después del shampoo, aplicar de medios a puntas. Dejar actuar 2 minutos y enjuagar.'),
    (17, 'Cápsula Bio Molecular Trufa Negra (8 pods)', 'Primont Signature', 'Máscaras y tratamientos', 26300, '8 cápsulas de 12 g',
     'Tratamiento capilar en cápsulas a base de trufa negra: reparación intensiva en solo 5 minutos. Sus microcápsulas se activan con el uso, protegen el color y reparan el cabello de raíces a puntas.',
     'Después del shampoo, aplicar de medios a puntas. Dejar actuar 5 minutos y enjuagar.'),
    (18, 'Bruma Capilar Anti Frizz Trufa Negra 200 ml', 'Primont Signature', 'Spray y bruma', 25400, '200 ml',
     'Bruma reparadora sin enjuague con tecnología antifrizz y antihumedad. Fórmula súper liviana que mantiene el cabello sedoso y sin frizz.',
     'Con el cabello húmedo y dividido en secciones, rociar en forma pareja cada mechón. Peinar o cepillar. No enjuagar.'),
    (19, 'Shampoo Trufa Negra 300 ml', 'Primont Signature', 'Shampoo', '', '300 ml',
     'Shampoo protector del color a base de trufa negra, para cabello teñido. Preserva el color por más tiempo y deja el cabello revitalizado.',
     'Aplicar sobre el cabello mojado, masajear de raíz a puntas y enjuagar.'),
    (20, 'Kit Travel Trufa Negra', 'Primont Signature', 'Kits', 46300, 'Shampoo 100 ml + Acondicionador 100 ml + 2 cápsulas de 12 g',
     'Kit de viaje para cabello teñido, en tamaños para llevar en la cartera: Shampoo y Acondicionador protectores del color de 100 ml, y 2 Cápsulas Bio Molecular de 12 g (reparación intensiva en 5 minutos). A base de trufa negra.', ''),
    (21, 'Crema de Peinar WakeUp Anti Frizz 300 ml', 'Primont', 'Cremas de peinar', 15900, '300 ml',
     'Crema de peinar sin enjuague que nutre, protege y controla el frizz. Crea una barrera contra el calor y la humedad, y deja el pelo suave y definido sin sensación pesada. Perfume a melón y durazno.',
     'Aplicar un poco en la palma y distribuir de medios a puntas, con el pelo húmedo o seco. No enjuagar.'),
    (22, 'Crema de Peinado Bio Balance Rulos 250 g', 'Primont', 'Cremas de peinar', 10600, '250 g',
     'Crema de peinado para pelo con rulos. Vegana, hecha a base de elementos naturales de origen vegetal.', ''),
    (23, 'All in One Rulos Acondicionador sin Enjuague 140 g', 'Primont', 'Tratamientos', 13100, '140 g',
     'Acondicionador sin enjuague para rulos, con 10 beneficios en uno: elimina el frizz, protege del calor, desenreda, protege el color y de los rayos UV, mantiene el peinado, sella la cutícula, da cuerpo y volumen, previene las puntas abiertas y aporta brillo.',
     'Después del lavado. En cabello seco: rociar en las palmas y pasar los dedos de medios a puntas. En cabello húmedo: aplicar a unos 20 cm, desenredar con peine y secar como siempre.'),
    (24, 'All in One Brillo Acondicionador sin Enjuague 140 g', 'Primont', 'Tratamientos', 13100, '140 g',
     'Tratamiento acondicionador sin enjuague con 10 beneficios: repara el cabello seco, dañado y teñido, da brillo y controla el frizz, protege del calor y del sol (filtros UVA y UVB), suaviza, facilita el brushing y la plancha, desenreda, mantiene el peinado, previene las puntas abiertas y da cuerpo. Sin parabenos, no testeado en animales.', ''),
]

fotos = {int(f[:2]): f for f in os.listdir(os.path.join(SRC, 'fotos'))}
filas = []
for n, nom, marca, cat, precio, cont, desc, uso in P:
    f = fotos[n]
    dest = f[3:]  # sin el número
    shutil.copy(os.path.join(SRC, 'fotos', f), 'beautystore/img/' + dest)
    filas.append({'nombre': nom, 'marca': marca, 'descripcion': desc, 'precio': str(precio), 'precio mayorista': '',
                  'categoria': cat, 'foto': dest, 'mostrar': 'si', 'nota': '', 'modo de uso': uso, 'contenido': cont})

# Precio nuevo del protector Opción (dato de Rocío 2026-12-03 reemplaza al de Juli 2026-12-02)
with open('BeautyStore-productos.csv', encoding='utf-8', newline='') as fh:
    viejas = list(csv.DictReader(fh))
cambio = 0
for r in viejas:
    if r['marca'] == 'Opción' and r['nombre'] == 'Protector Térmico 200 ml':
        r['precio'] = '9500'; cambio += 1
with open('BeautyStore-productos.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, COLS)
    w.writeheader()
    for r in viejas + filas:
        w.writerow({c: r.get(c, '') for c in COLS})

with open('C:/Users/Tamara/Downloads/BEAUTY STORE - productos Rocio 3-12 para pegar.txt', 'w', encoding='utf-8', newline='') as fh:
    for r in filas:
        fh.write('\t'.join(r[c].replace('\t', ' ').replace('\n', ' ') for c in COLS) + '\r\n')
print(len(filas), 'productos nuevos; protector actualizado:', cambio, '; total', len(viejas) + len(filas))
