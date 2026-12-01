# Descripciones completas. ELLAS = texto de Juli y Ro tal cual. Las demás: redactadas en el mismo formato con datos de fidelite.com.ar
def f(titulo, intro, puntos):
    return titulo + "\n\n" + intro + "\n\nBeneficios principales\n" + "\n".join("• " + p for p in puntos)

KER = "REESTRUCTURANTE Y ANTI-FRIZZ\n\n• Repara y fortalece la fibra capilar dañada.\n• Le devuelve su soltura y flexibilidad natural, logrando un cabello suave con brillo y vitalidad.\n• Es un producto reestructurante y anti frizz.\n• Ideal para tratar cabellos quebradizos y maltratados."
KMAS = "MÁSCARA CAPILAR KERATINA - LÍNEA REPARACIÓN\nRepara y devuelve la keratina al cabello.\n%s\n• Repara y fortalece la fibra capilar dañada.\n• Devuelve la vitalidad y el brillo.\n• Otorga suavidad al cabello."
ARS = ["Aporta hidratación profunda y nutrición intensa.", "Brillo instantáneo desde la aplicación.", "Combate el frizz y ayuda a desenredar.", "Combate el envejecimiento capilar (anti-age).", "Con filtro UV que protege del sol.", "Apto para todo tipo de cabellos."]
ARM = f("MÁSCARA CAPILAR - LÍNEA ARGÁN", "Máscara a base de aceite virgen de argán, pensada para todo tipo de cabellos. Trabaja como tratamiento anti-age: combate y retarda el envejecimiento capilar mientras hidrata en profundidad, con una textura liviana que no apelmaza.", ["Hidratación profunda y nutrición intensa.", "Devuelve la vitalidad perdida.", "Brillo instantáneo.", "Acción anti-frizz.", "Con filtro UV que protege de los rayos ultravioleta."])
CVM = f("MÁSCARA CAPILAR HIDRO-NUTRITIVA - LÍNEA CAVIAR", "Tratamiento capilar anti-age de suavidad y reparación intensivas. Su fórmula combina extracto de caviar, D-Pantenol y proteínas de trigo, seda, soja y arroz para combatir y retrasar el envejecimiento del cabello.", ["Devuelve la vitalidad perdida.", "Aporta brillo, suavidad e hidratación.", "Repara de manera intensiva.", "Con filtro UV que protege de los rayos ultravioleta."])
EXT = f("CREMA EXTRA ÁCIDA - LÍNEA COLORMASTER", "Crema con pH extra ácido y D-Pantenol, pensada para usar después de la coloración Colormaster. Restaura el cabello, sella la fibra capilar y ayuda a fijar el color.", ["Sella la fibra y fija el color.", "Hidratación profunda.", "Gran poder desenredante.", "Cabello saludable y con brillo."])
ALM = f("MÁSCARA CAPILAR ALMENDRAS - LÍNEA HIDRATACIÓN", "Máscara hidratante con aceite de almendras, un ingrediente con acción anti-age. Aporta vitaminas y una hidratación profunda, para lograr un cabello sano y fuerte.", ["Hidratación profunda.", "Aporta vitaminas.", "Fortalece el cabello.", "Con filtros UV."])
COC = f("MÁSCARA CAPILAR COCO & VAINILLA - LÍNEA RENOVACIÓN", "Máscara renovadora que remueve los residuos acumulados, reestructura el cabello y promueve su renovación. Tiene una fragancia exquisita a coco y vainilla.", ["Remueve los residuos.", "Reestructura y renueva el cabello.", "Exquisita fragancia.", "Con filtros UV."])

T = {
# --- ELLAS ---
"Tratamiento Acondicionador Equave": ("""El Tratamiento Acondicionador Equave 2 Phase es la solución ideal para revitalizar cabellos secos, dañados y frágiles. Gracias a su fórmula bifásica innovadora, actúa simultáneamente sobre la cutícula y la corteza del cabello, proporcionando una hidratación profunda y nutrición que devuelve la salud y vitalidad a tu melena.

Este acondicionador no necesita enjuague, lo que facilita su uso diario y maximiza sus beneficios. Es especialmente recomendado para cabellos sensibilizados por procesos químicos como la permanente o la coloración, gracias a su pH 2.5 que protege y fija el color, además de definir el rizo.

Beneficios principales
• Hidrata y nutre intensamente el cabello seco y dañado.
• Aporta suavidad, brillo y volumen para un acabado espectacular.
• Fija el color y ayuda a mantener la definición del rizo.
• Fórmula sin enjuague que facilita su aplicación y potencia el cuidado.
• Ideal para cabellos sensibilizados y tratados químicamente.

Dale a tu cabello el cuidado profesional que merece con el Tratamiento Acondicionador Equave 2 Phase de Revlon, y luce una melena radiante y llena de vida todos los días.""",
 "Agita bien el producto para mezclar sus dos fases. Aplica sobre el cabello húmedo, distribuyendo uniformemente, sin enjuagar. Peina como de costumbre y disfruta de un cabello suelto, suave y con un brillo saludable."),
"Crema de Peinar Caviar Multi": ("""CREMA DE PEINADO - LÍNEA PREMIUM CAVIAR
Multi-Acción. Para todo tipo de cabellos.

HIDRATA Y MODELA TODO TIPO DE CABELLOS
• Es un tratamiento anti-age que combate y retarda el envejecimiento capilar.
• Contiene extracto de caviar, D-Pantenol y proteínas de trigo, seda, soja y arroz.
• Devuelve la vitalidad perdida otorgando brillo, suavidad e hidratación.
• Posee filtros UV que lo protegen de los rayos ultravioleta.

PROPIEDADES DEL EXTRACTO DE CAVIAR
• Antioxidante
• Protege y nutre""", None),
"Crema de Peinar Caviar Rulos": ("""CREMA DE PEINADO - LÍNEA PREMIUM CAVIAR
Para cabellos con rulos, rizos y ondas.

DEFINE Y CONTROLA LOS RIZOS
• Es un tratamiento anti-age que combate y retarda el envejecimiento capilar.
• Prolonga el efecto obtenido con bucleras.
• Rizos hidratados, naturales y sin frizz.
• Contiene extracto de caviar, D-Pantenol y proteínas de trigo, seda, soja y arroz.
• Devuelve la vitalidad perdida otorgando brillo, suavidad e hidratación.
• Posee filtros UV que lo protegen de los rayos ultravioleta.""", None),
"Ampolla Keratina": ("""COMPLEJO KERATÍNICO REESTRUCTURANTE (1 unidad)

RECUPERA LA KERATINA NATURAL
• Exclusiva fórmula desarrollada a base de Keratina.
• Para cabellos débiles, dañados y quebradizos.
• Forma un microfilm que reconstituye y protege la fibra, reparando el deterioro.
• Brillo y salud para el cabello desde la primer aplicación.
• Anti-Frizz.""", None),
"Shampoo Keratina": ("SHAMPOO KERATINA RESTAURADOR - LÍNEA TRATAMIENTOS REPARACIÓN\n\n" + KER, None),
"Acondicionador Keratina": ("ACONDICIONADOR KERATINA RESTAURADOR - LÍNEA TRATAMIENTOS REPARACIÓN\n\n" + KER, None),
"Máscara Keratina 270": (KMAS % "", None),
"Máscara Keratina 1000": (KMAS % "Presentación: Pote 1000 gr.\n", None),
# --- Redactadas con los datos del fabricante ---
"Shampoo Cremoso Neutro": (f("SHAMPOO CREMOSO NEUTRO - LÍNEA COLORMASTER", "Shampoo de limpieza profunda que respeta el color. Es apto para todo tipo de cabellos y está especialmente indicado para cueros cabelludos sensibles.", ["Limpia en profundidad.", "Ayuda a mantener el color.", "Cuida los cueros cabelludos sensibles.", "Para todo tipo de cabellos."]), None),
"Acondicionador Cremoso": (f("ACONDICIONADOR CREMOSO ÁCIDO - LÍNEA COLORMASTER", "Acondicionador con pH 4.5 que sella las cutículas y acondiciona. Complementa al Shampoo Colormaster y mejora al instante la textura del cabello.", ["Sella las cutículas.", "Aporta brillo y suavidad.", "Color radiante de la raíz a las puntas.", "Para todo tipo de cabellos."]), None),
"Shampoo Mythical": (f("SHAMPOO MYTHICAL - LÍNEA ARGÁN", "Shampoo anti-age con aceite virgen de argán que revitaliza y embellece el cabello. Limpia mientras nutre en profundidad.", ARS), None),
"Acondicionador Mythical": (f("ACONDICIONADOR MYTHICAL - LÍNEA ARGÁN", "Acondicionador anti-age con aceite virgen de argán. Acondiciona, desenreda y realza el brillo natural del cabello.", ARS), None),
"Máscara Extra": (EXT, None),
"Máscara Mythical": (ARM, None),
"Máscara Caviar": (CVM, None),
"Máscara Almendras": (ALM, None),
"Máscara Coco": (COC, None),
"Ampolla Complejo": (f("COMPLEJO NUTRITIVO INSTANTÁNEO (1 unidad)", "Tratamiento intensivo de nutrición a base de vitaminas y D-Pantenol, para cabellos opacos, debilitados y quebradizos, expuestos a agresiones. Restaura la fibra capilar al instante.", ["Nutre e hidrata con D-Pantenol y vitamina B6.", "Repara el daño al instante.", "Cabello sano y luminoso.", "Alto poder desenredante."]), None),
"Ampolla Semillas": (f("TRATAMIENTO REESTRUCTURANTE SEMILLAS DE LINO (1 unidad)", "Fórmula a base de extracto de semillas de lino para cabellos sensibilizados y dañados. Contiene ácidos grasos, ceramidas y siliconas.", ["Reestructura la fibra capilar.", "Aporta nutrientes esenciales.", "Cierra la cutícula.", "Anti-frizz."]), None),
"Ampolla Caviar": (f("COMPLEJO HIDRO-NUTRITIVO CAVIAR SIN ENJUAGUE (1 unidad)", "Tratamiento intensivo anti-age a base de extracto de caviar, D-Pantenol y proteínas de arroz, trigo, seda y soja, para cabellos débiles, opacos y ásperos. Ideal para realzar el cabello en una ocasión especial.", ["Reestructura el cabello al instante.", "Vitalidad y brillo en una sola aplicación.", "No necesita enjuague."]), None),
"Sérum Reparador": (f("REPARADOR DE PUNTAS CON SEMILLAS DE LINO - DENSIDAD MEDIA", "Sérum desarrollado para cabellos finos y delicados. Previene y reduce la formación de puntas dobles y repara al instante las que ya están dañadas.", ["Repara las puntas dañadas.", "Brillo instantáneo.", "Acción anti-frizz y anti-age.", "Con filtro UV."]), None),
"Spray Kill Frizz": (f("LOCIÓN CAPILAR KILL FRIZZ - TU CABELLO BAJO CONTROL", "Bruma capilar delicada que aporta brillo, suavidad e hidratación profunda. Es ultraligera, no deja efecto oleoso, y su fragancia de notas florales y frutales perdura en el cabello.", ["Ayuda a combatir el frizz.", "Deja el cabello suave y fácil de peinar.", "Brillo e hidratación.", "No necesita enjuague."]), None),
"Shampoo Kill": (f("SHAMPOO KILL FRIZZ - TU CABELLO BAJO CONTROL", "Shampoo de tratamiento anti-frizz con una fragancia delicada que perdura sutilmente. Hidrata el cuero cabelludo y cuida la cutícula desde el primer lavado.", ["Repara las cutículas dañadas.", "Hidrata el cuero cabelludo.", "Aporta brillo y suavidad.", "Ayuda a combatir el frizz."]), None),
"Máscara Kill": (f("MÁSCARA CAPILAR KILL FRIZZ - TU CABELLO BAJO CONTROL", "Máscara ultra hidratante que aporta nutrición y luminosidad, y ayuda a disciplinar cada fibra del cabello.", ["Controla el frizz.", "Repara la cutícula dañada desde la primera aplicación.", "Nutrición y luminosidad."]), None),
}
def texto(nombre, desc, modo):
    for k, (d, m) in T.items():
        if nombre.startswith(k):
            return d, m or modo
    return desc, modo
