# Productos nuevos del 2026-12-04 (zip "Productos nuevos (04-12-2026) - 46 productos": 11 de Rocío + 35 de Juli)
# y tinturas Fidelité Colormaster (zip "Tinturas Fidelite Colormaster (04-12-2026)": 93 tonos + 9 fantasía), cargado el 2026-12-05.
# Pedido de las chicas (vía Tamy): portada "Tinturas" con TODAS las tinturas, una tarjeta por tono.
# - Copia fotos a beautystore/img con nombre limpio, agrega filas al CSV local
# - Deja Descargas/BEAUTY STORE - productos 05-12 para importar.csv (sin encabezado) para Archivo > Importar > Añadir a la hoja actual.
# Uso: python BeautyStore-productos-0412.py <carpeta 46 productos> <carpeta tinturas>
import csv, os, re, shutil, sys, unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC, TIN = sys.argv[1], sys.argv[2]
COLS = ['nombre', 'marca', 'descripcion', 'precio', 'precio mayorista', 'categoria', 'foto', 'mostrar', 'nota', 'modo de uso', 'contenido']
def slug(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

# (n.º de foto del zip, nombre, marca, descripcion, precio, categoria, modo de uso, contenido, nota)
P = [
 (1, 'Shampoo Hair Botox 300 ml', 'Hairtherapy', 'Shampoo purificador con ácido hialurónico, abisinia y vitamina E. Elimina suavemente las impurezas del cuero cabelludo y la fibra, y deja el cabello más nutrido e hidratado.', 12900, 'Shampoo', 'Aplicar sobre el cabello húmedo y masajear suavemente hasta hacer espuma. Enjuagar con abundante agua y seguir con la Máscara Hair Botox.', '300 ml', ''),
 (2, 'Máscara Hair Botox 300 ml', 'Hairtherapy', 'Mascarilla de tratamiento con ácido hialurónico, aceite de argán y keratina. Atrae y retiene el agua para mantener el cabello hidratado; rellena la hebra capilar y deja el cabello sano, suave y brillante.', 13900, 'Máscaras y tratamientos', 'Aplicar sobre el cabello húmedo y masajear de forma uniforme. Dejar actuar unos minutos y enjuagar con abundante agua.', '300 ml', ''),
 (3, 'Máscara Absolut Repair 300 ml', 'Hairtherapy', 'Máscara de la línea Absolut Repair, para cabello dañado por tintes, procesos químicos o el calor. Se usa después del Shampoo Absolut Repair.', 13900, 'Máscaras y tratamientos', 'Aplicar sobre el cabello húmedo y masajear de forma uniforme. Dejar actuar unos minutos y enjuagar con abundante agua.', '300 ml', 'Descripción armada con la de la línea: la que mandaron mezclaba textos de otros productos. El envase de la foto dice PURE REPAIR (confirmar).'),
 (4, 'Shampoo Absolut Repair 300 ml', 'Hairtherapy', 'Repara el cabello dañado por tintes, procesos químicos o el calor. Limpia suave y efectivamente y deja el cabello nutrido, fuerte y manejable. Con aceite de argán, queratina y ácidos grasos: repara las fibras y las puntas abiertas y devuelve elasticidad, hidratación y brillo.', 12900, 'Shampoo', 'Aplicar sobre el cabello húmedo y masajear suavemente hasta hacer espuma. Enjuagar con abundante agua y seguir con la Máscara Absolut Repair.', '300 ml', 'El envase de la foto dice PURE REPAIR (confirmar).'),
 (5, 'Shampoo Bucles Repair 300 ml', 'Hairtherapy', 'Para cabellos rizados y muy secos. Limpia y humecta delicadamente con óleo de argán; con queratina hidrolizada que ayuda a disminuir el frizz y da brillo y definición a los rulos.', 12900, 'Shampoo', 'Aplicar sobre el cabello húmedo y masajear suavemente hasta hacer espuma. Enjuagar con abundante agua y seguir con la Máscara Bucles Repair.', '300 ml', ''),
 (6, 'Máscara Bucles Repair 300 ml', 'Hairtherapy', 'Crema con aceite de argán para hidratar y nutrir el cabello con ondas o bucles. Ayuda a combatir el frizz y a definir rulos duraderos, con apariencia natural y movimiento.', 13900, 'Máscaras y tratamientos', 'Aplicar sobre el cabello húmedo y masajear de forma uniforme. Dejar actuar unos minutos y enjuagar con abundante agua.', '300 ml', ''),
 (7, 'Shampoo Vitamino Care 300 ml', 'Hairtherapy', 'Cuidado del color: humecta el cabello mientras protege el color. De pH ácido 3,5, sella la cutícula y forma una capa protectora que evita el lavado del color. Para cabellos coloreados, sensibles o dañados.', 12900, 'Shampoo', 'Aplicar sobre el cabello húmedo y masajear suavemente hasta hacer espuma. Enjuagar con abundante agua y seguir con la Máscara Vitamino Care.', '300 ml', ''),
 (8, 'Máscara Vitamino Care 300 ml', 'Hairtherapy', 'Tratamiento para mantener el color del cabello teñido: protege y repara el color con una nutrición profunda, y deja el cabello suave y manejable. Dermatológicamente testeada.', 13900, 'Máscaras y tratamientos', 'Aplicar sobre el cabello húmedo y masajear de forma uniforme. Dejar actuar unos minutos y enjuagar con abundante agua.', '300 ml', ''),
 (9, 'Shampoo Reparación Molecular 300 ml', 'Hairtherapy', 'Shampoo Sealer Molecular: nutrición reestructurante. Limpia en profundidad mientras nutre y repara el cabello desde su núcleo, y fortalece la estructura del cabello.', 12900, 'Shampoo', '', '300 ml', ''),
 (10, 'Máscara Reparación Molecular 300 ml', 'Hairtherapy', 'Máscara Sealer Molecular: tratamiento intensivo para reestructurar y nutrir el cabello dañado. Repara y sella la cutícula para un cabello más fuerte, suave y luminoso.', 13900, 'Máscaras y tratamientos', '', '300 ml', ''),
 (11, 'Guante Exfoliante Fantasía E886', 'Jessamy', 'Guante exfoliante de ducha con diseños fantasía: elimina las células muertas de la piel y promueve la circulación. Modelos sujetos a stock: aclaralo en tu pedido. Medidas: 28 x 14 cm.', 2500, 'Accesorios, Guantes', '', '', ''),
 (12, 'Shampoo Hialu-C 500 ml', 'Primont', 'Shampoo con ácido hialurónico y vitamina C. Hidratación y fuerza.', 21400, 'Shampoo', '', '500 ml', ''),
 (13, 'Acondicionador Hialu-C 500 ml', 'Primont', 'Acondicionador de la línea Hialu-C, con ácido hialurónico y vitamina C. Hidratación y fuerza.', 21400, 'Acondicionador', '', '500 ml', 'No mandaron descripción: va la de la línea.'),
 (14, 'Tratamiento Hialu-C 237 ml', 'Primont', 'Con ácido hialurónico y vitamina C, para cabellos secos y con porosidad media a alta. Devuelve fuerza y elasticidad a la fibra capilar, aporta volumen y elimina el frizz.', 14500, 'Máscaras y tratamientos', 'Aplicar luego del shampoo Hialu-C, desde el cuero cabelludo a las puntas. Dejar actuar de 10 a 15 minutos y enjuagar. 1 o 2 veces por semana.', '237 ml', ''),
 (15, 'Sérum Maroc Oil 50 ml', 'Primont', 'Reparador de puntas con aceite de argán. Reduce la rotura de la fibra capilar, nutre y aporta brillo y suavidad. Sérum en aceite de fácil aplicación. Testeado dermatológicamente, hipoalergénico y libre de crueldad animal.', 11900, 'Sérum', '', '50 ml', ''),
 (16, 'Máscara Cell Células Madre 237 ml', 'Primont', 'Con células madre, para cabellos dañados. Efecto anti age, con aminoácidos y minerales: cabello más sano, suave y fuerte.', 14500, 'Máscaras y tratamientos', 'Luego de lavar con el Shampoo Células Madre, aplicar una dosis de máscara y dejar actuar de 5 a 10 minutos. Enjuagar con abundante agua.', '237 ml', ''),
 (17, 'Shampoo Cell Células Madre 500 ml', 'Primont', 'Con células madre, para cabellos dañados. Efecto anti age, con aminoácidos y minerales: cabello más sano, suave y fuerte.', 21400, 'Shampoo', 'Lavar en 2 pasos: primero una pequeña dosis con un masaje suave y enjuagar; después una cantidad mayor, masajear en profundidad y enjuagar.', '500 ml', ''),
 (18, 'Acondicionador Cell Células Madre 500 ml', 'Primont', 'Con células madre, para cabellos dañados. Efecto anti age, con aminoácidos y minerales: cabello más sano, suave y fuerte.', 21400, 'Acondicionador', 'Luego del Shampoo Células Madre, aplicar en el cabello, masajear y dejar actuar unos minutos. Enjuagar con abundante agua.', '500 ml', ''),
 (19, 'Máscara Queration 220 ml', 'Primont', 'Con queratina cuaternizada: devuelve aminoácidos y queratina al cabello, que queda más fuerte y resistente a los agentes externos. Su alta densidad protege la estructura capilar por más tiempo. Anti age.', 9050, 'Máscaras y tratamientos', '', '220 ml', ''),
 (20, 'Shampoo Queration 400 ml', 'Primont', 'Con queratina cuaternizada: devuelve la queratina y los aminoácidos que el cabello pierde con la planchita y los procesos capilares. Fortalece la estructura y aporta brillo y peinabilidad.', 11600, 'Shampoo', '', '400 ml', ''),
 (21, 'Acondicionador Queration 400 ml', 'Primont', 'Restaura la queratina perdida para una fibra más gruesa, fuerte y reparada. Fortalece la estructura capilar y suma brillo y peinabilidad. Recomendado para cabellos finos y deteriorados.', 11600, 'Acondicionador', '', '400 ml', ''),
 (22, 'Shampoo P07 con Ortiga 400 ml', 'Primont', 'Especialmente formulado para prevenir la caída. Shampoo suave de pH controlado que aporta aminoácidos de colágeno para alimentar la raíz del cabello y darle fuerza para crecer sano.', 11600, 'Shampoo', '', '400 ml', ''),
 (23, 'Ampollas P07 Caída Severa con Ortiga (caja x 12 de 10 cc)', 'Primont', 'Ampollas con ortiga para la caída severa del cabello. Caja de 12 unidades de 10 cc.', 24100, 'Ampollas', 'Aplicar después del lavado sobre el cabello húmedo, con masaje capilar. No enjuagar.', '12 x 10 cc', ''),
 (24, 'Tratamiento Súper Ácido para Cabellos Tratados 220 g', 'Primont', 'De pH ácido, para cabellos teñidos, decolorados y permanentados. Da brillo y cierra la cutícula capilar.', 7900, 'Máscaras y tratamientos', '', '220 g', 'El nombre dice 220 g y la descripción que mandaron decía 150 g: confirmar con Juli.'),
 (25, 'Acondicionador BTX 400 ml', 'Primont', 'Acondicionador de la línea BTX, para cabellos procesados.', 11400, 'Acondicionador', '', '400 ml', 'No mandaron descripción: va la de la línea.'),
 (26, 'Tratamiento Capilar BTX 220 g', 'Primont', 'Con Capilmax: nutrición de aminoácidos con acción restauradora prolongada que elimina el frizz. Ideal para mantener cabellos lacios, naturales o con procesos químicos. Aporta textura y fuerza y protege el color, con más brillo e intensidad.', 9050, 'Máscaras y tratamientos', 'Luego del Shampoo BTX, aplicar mecha a mecha sobre el cabello húmedo secado con toalla. Masajear, dejar actuar de 5 a 10 minutos y enjuagar con abundante agua tibia.', '220 g', ''),
 (27, 'Tratamiento Nutri Reparadora 220 ml', 'Primont', 'Para cabellos con color, ondulados, decolorados o castigados por el brushing y la planchita. Alto poder desenredante.', 7900, 'Máscaras y tratamientos', '', '220 ml', ''),
 (28, 'Star Flash Oro Destellos Luminosos 190 ml', 'Opción', 'Aerosol con destellos luminosos dorados, especialmente diseñado para el cabello.', 16500, 'Spray y bruma', 'Aplicar a 30 cm de distancia al hacer el peinado. Sale con el lavado.', '190 ml', ''),
 (29, 'Star Flash Plata Destellos Luminosos 190 ml', 'Opción', 'Aerosol con destellos luminosos plateados, especialmente diseñado para el cabello.', 16500, 'Spray y bruma', 'Aplicar a 30 cm de distancia al hacer el peinado. Sale con el lavado.', '190 ml', 'Mandaron la foto del ORO: va sin foto hasta que pasen la del plateado.'),
 (30, 'Shampoo Súper Ácido Regulador de pH 350 ml', 'Primont', 'Para cabellos con coloración, decolorados y secos. Ayuda a regular el pH del cabello y del cuero cabelludo después de los procesos químicos, contribuye a cerrar la cutícula y aporta brillo.', 8900, 'Shampoo', 'Con el cabello húmedo, aplicar una pequeña cantidad, masajear y enjuagar. Aplicar una segunda dosis, masajear y enjuagar con agua tibia. Seguir con el acondicionador.', '350 ml', ''),
 (31, 'Shampoo Neutro 350 ml', 'Primont', 'Apto para todo tipo de cabello. Limpia y prepara la fibra capilar para el proceso químico: alisados, permanentes o tratamientos.', 8450, 'Shampoo', '', '350 ml', ''),
 (32, 'Acondicionador Neutro 350 ml', 'Primont', 'Para todo tipo de cabello. Brinda suavidad y peinabilidad.', 8450, 'Acondicionador', '', '350 ml', ''),
 (33, 'Shampoo Uso Frecuente Cabellos Grasos', 'Primont', 'Shampoo de uso frecuente para cabellos grasos.', 9050, 'Shampoo', '', '', 'No mandaron descripción ni tamaño: confirmar ml con Juli.'),
 (34, 'Shampoo Queration 1 litro', 'Primont', 'Con queratina: fortalece la estructura y aporta brillo y peinabilidad. Devuelve la queratina y los aminoácidos que el cabello pierde con los procesos capilares.', 20850, 'Shampoo', '', '1 litro', ''),
 (35, 'Acondicionador Queration 1 litro', 'Primont', 'Restaura la queratina perdida para una fibra más gruesa, fuerte y reparada. Fortalece la estructura capilar y suma brillo y peinabilidad. Recomendado para cabellos finos y deteriorados.', 20850, 'Acondicionador', '', '1 litro', ''),
 (36, 'Shampoo Morocan Oil con Argán 300 ml', 'Hairtherapy', 'Shampoo hidratante con aceite de argán, rico en antioxidantes: renueva el cabello y lo deja más sano, brillante y disciplinado.', 12900, 'Shampoo', 'Aplicar sobre el cabello húmedo y masajear suavemente hasta hacer espuma. Enjuagar con abundante agua y seguir con la Máscara Morocan Oil.', '300 ml', ''),
 (37, 'Máscara Morocan Oil con Argán 300 ml', 'Hairtherapy', 'Mascarilla de relleno molecular con aceite de argán e ingredientes nutritivos. Acondiciona en profundidad y mejora la textura, la elasticidad, el brillo y la manejabilidad del cabello.', 13900, 'Máscaras y tratamientos', 'Aplicar sobre el cabello húmedo y masajear de forma uniforme. Dejar actuar unos minutos y enjuagar con abundante agua.', '300 ml', ''),
 (38, 'Acondicionador Instantáneo Elixir Fluid Mask', 'Hairtherapy', 'Acondicionador intensivo de acción rápida, sin enjuague, con ácido hialurónico y activador de células madre. Controla el frizz y aporta fluidez, movimiento y brillo. Multiprotector para cabello teñido, con propiedades desenredantes y nutritivas.', 10500, 'Acondicionador', 'Aplicar sobre el cabello húmedo secado con toalla. Peinar y modelar como de costumbre. No enjuagar.', '', ''),
 (39, 'Peine de Carbono con Cola P7618 Negro', 'Jessamy', 'Peine profesional de carbono con cola, color negro.', 3000, 'Accesorios, Peines', '', '', ''),
 (40, 'Peine de Carbono con Cola de Metal P7619', 'Jessamy', 'Peine profesional de carbono con cola de metal.', 4000, 'Accesorios, Peines', '', '', ''),
 (41, 'Plancha Vanta Titanium Profesional 230 °C Violeta', 'Vanta', 'Plancha profesional para el pelo con placas de titanio, hasta 230 °C. Color violeta.', 80000, 'Accesorios, Planchas', '', '', ''),
 (42, 'Secador Vanta 10000 Profesional', 'Vanta', 'Potencia 2200 W, motor AC profesional. 2 velocidades y 3 temperaturas, botón de aire frío. Incluye 2 boquillas concentradoras y 1 difusor. Cable de 2,8 m. Ideal para secados rápidos, brushing y definir rulos con el difusor.', 110000, 'Accesorios, Secadores', '', '', ''),
 (43, 'Secador Vanta 9200 Ultra Quiet', 'Vanta', 'Potencia 2200 W según fabricante. Tecnología Ultra Quiet, de bajo ruido. 2 velocidades y 3 temperaturas, botón de aire frío. Incluye 2 boquillas concentradoras (no incluye difusor). Diseño ergonómico profesional.', 89000, 'Accesorios, Secadores', '', '', ''),
 (44, 'Secador Vanta 3500 Profesional', 'Vanta', 'Potencia 1800 W. 2 velocidades y 3 temperaturas, botón de aire frío. Incluye 2 boquillas concentradoras, chica y grande (no incluye difusor). Cable reforzado de 2,5 m. Liviano, ideal para el secado diario y el brushing.', 80000, 'Accesorios, Secadores', '', '', ''),
 (45, 'Scrunchie de Satén', '', 'Scrunchie (colita) de satén. Precio por unidad.', 1500, 'Accesorios, Scrunchies', '', '', ''),
 (46, 'Esponja Exfoliante de Baño', '', 'Esponja exfoliante para baño: espalda, cuerpo y cara, con efecto masajeador.', 2000, 'Accesorios, Esponjas', '', '', ''),
]

fotos = sorted(f for f in os.listdir(SRC) if f.lower().endswith('.jpg'))
def foto_de(n):
    c = [f for f in fotos if f.startswith('%02d - ' % n)]
    return c[0] if c else None   # si hay (1), (2), (3): la (1)
filas = []
for n, nom, mar, desc, pr, cat, uso, cont, nota in P:
    f, dest = foto_de(n), ''
    if f and n != 29:
        dest = slug((mar or 'beauty-store') + ' ' + nom) + '.jpg'
        shutil.copy(os.path.join(SRC, f), 'beautystore/img/' + dest)
    filas.append(dict(zip(COLS, [nom, mar, desc, str(pr), '', cat, dest, 'si', nota, uso, cont])))

# Tinturas: una fila por tono. Los tonos salen de la lista que mandaron (en el mismo orden que las fotos numeradas)
txt = open(os.path.join(TIN, 'Tinturas - precios, tonos y descripciones.txt'), encoding='utf-8').read()
listas = re.findall(r'Tonos disponibles \(\d+\):\n(.+)', txt)
DESC_CM = 'Coloración en crema Colormaster, línea premium: alto poder cubritivo y durabilidad del color. Fórmula 4 by 4: color tratante, duradero, intenso y brillante. Cuida el cabello mientras lo tiñe. 100% efectiva sobre cabellos blancos.'
USO_CM = 'Mezclar con Revelador en Crema Colormaster en relación 1 + 1,5 (60 g de coloración + 90 ml de revelador). Hacer siempre el test de alergia 24 h antes.'
DESC_FA = 'Coloración en crema Colormaster tonos Fantasía: alto poder cubritivo y durabilidad del color. Color tratante, duradero, intenso y brillante. Coloración directa: se aplica SIN oxidante.'
USO_FA = 'Aclarar el cabello hasta un rubio muy claro (altura 9 o 10). Aplicar sobre el cabello húmedo secado con toalla, dejar actuar 30 minutos y enjuagar. Hacer siempre el test de alergia 24 h antes.'
for carpeta, tonos, base, cat, desc, uso in [
    ('Colormaster - 93 tonos', listas[0], 'Tintura Colormaster 60 g · Tono ', 'Tinturas, Colormaster', DESC_CM, USO_CM),
    ('Colormaster Fantasia - 9 tonos', listas[1], 'Tintura Colormaster Fantasía 60 g · ', 'Tinturas, Fantasía', DESC_FA, USO_FA)]:
    tonos = [t.strip() for t in tonos.split(',')]
    fs = sorted(f for f in os.listdir(os.path.join(TIN, carpeta)) if f.lower().endswith('.jpg'))
    assert len(fs) == len(tonos), (carpeta, len(fs), len(tonos))
    for t, f in zip(tonos, fs):
        quien = re.sub(r'^\d+ - (Tono )?', '', f[:-4])
        assert slug(quien) == slug(t), ('foto y tono no coinciden', f, t)
        dest = 'fidelite-' + slug(base.split('·')[0]) + '-' + slug(t) + '.jpg'
        shutil.copy(os.path.join(TIN, carpeta, f), 'beautystore/img/' + dest)
        filas.append(dict(zip(COLS, [base + t, 'Fidelité', desc, '3000', '', cat, dest, 'si', '', uso, '60 g'])))

viejas = list(csv.DictReader(open('BeautyStore-productos.csv', encoding='utf-8-sig', newline='')))
ya = {r['nombre'] for r in viejas}
nuevas = [f for f in filas if f['nombre'] not in ya]
with open('BeautyStore-productos.csv', 'a', encoding='utf-8', newline='') as fh:
    csv.DictWriter(fh, COLS).writerows(nuevas)
out = os.path.expanduser('~/Downloads/BEAUTY STORE - productos 05-12 para importar.csv')
with open(out, 'w', encoding='utf-8', newline='') as fh:
    csv.writer(fh).writerows([[f[c] for c in COLS] for f in filas])
print(len(filas), 'filas (', len(P), 'productos +', len(filas) - len(P), 'tonos );', len(nuevas), 'nuevas en el CSV local;', sum(1 for f in filas if not f['foto']), 'sin foto')
