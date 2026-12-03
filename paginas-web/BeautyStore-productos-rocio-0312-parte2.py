# Parte 2 de Rocío (y Juli el n.º 12), 2026-12-03 desde las 17:47 (doc "Productos Rocío – 03/12").
# Sin fotos: se ve el logo hasta que manden foto. Sin precio = "Consultá precio" en la página.
# Agrega las filas al CSV local y deja Descargas/BEAUTY STORE - productos nuevos 2 para pegar.tsv (desde la fila 81).
import csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
COLS = ['nombre', 'marca', 'descripcion', 'precio', 'precio mayorista', 'categoria', 'foto', 'mostrar', 'nota', 'modo de uso', 'contenido']
LIBRE = '• Libre de parabenos.\n• Producto vegano.\n• Libre de crueldad.'
P = [
 ('Shampoo BTX 400 ml', 'Primont', 'Sella y restaura la cutícula capilar. Su combinado de aminoácidos reconstituye la corteza del cabello.\nAcción antioxidante: evita la pérdida de color y lo mantiene intenso y brillante. Libre de parabenos.\nRecomendado para cabellos procesados.', '11600', 'Shampoo', '', '400 ml'),
 ('Shampoo Maroc Oil con Aceite de Argán 400 ml', 'Primont', 'Con aceite de argán: brillo intenso y extrema suavidad. Su fórmula rica en vitamina E funciona como antioxidante.\n• Componentes naturales para un cabello sano, fuerte y suave.\n• Ayuda a cerrar las puntas y reduce la rotura.\n• Fortalece el cabello.\n• Protege contra las agresiones externas.', '11600', 'Shampoo', '', '400 ml'),
 ('Acondicionador Maroc Oil con Aceite de Argán 400 ml', 'Primont', 'Acondicionador nutritivo con aceite puro de argán: fortalece, nutre y revitaliza. Rico en vitamina E, antioxidante e hidratante.\nAyuda a cerrar las puntas y reduce la rotura, para un cabello sano, fuerte, suave y con brillo.', '11609', 'Acondicionador', '', '400 ml'),
 ('Shampoo Color Plex N° 0 250 ml', 'Primont', 'Con extracto de quinoa: reduce el quiebre y deja el cabello más brillante y saludable.\nNutre y repara el cabello dañado y las puntas abiertas, y elimina el frizz.', '', 'Shampoo', '', '250 ml'),
 ('Acondicionador Color Plex Bond Maintenance N° 4 250 ml', 'Primont', 'Acondicionador reparador y nutritivo. Repara el cabello dañado y las puntas abiertas y elimina el frizz. Con extracto de quinoa para reducir el quiebre.\n' + LIBRE, '', 'Acondicionador', 'Aplicar después del lavado, de medios a puntas. Dejar actuar 2 minutos y enjuagar.', '250 ml'),
 ('Máscara Color Plex Bond Intense Repair Paso 5 250 ml', 'Primont', 'Máscara reparadora altamente concentrada con tecnología plex. Con aminoácidos y extracto de quinoa: sella la cutícula, evita el quiebre y elimina el frizz.\n' + LIBRE + '\nCambió de packaging: se envía según disponibilidad.', '', 'Máscaras y tratamientos', 'Aplicar luego del lavado, de raíz a puntas. Dejar actuar de 10 a 15 minutos y enjuagar. De 1 a 3 veces por semana según el daño del cabello.', '250 ml'),
 ('Cera Wax Top Finish 50 g', 'Primont', 'Cera para modelar y peinar con efecto mojado. Resalta los detalles del peinado; ideal para cortes con contraste y definición. Fijación 2: control suave y flexible. Dermatológicamente testeada.\nCambió de packaging: se envía según disponibilidad.', '10000', 'Fijación y peinado', '', '50 g'),
 ('Destellos Gold 180 ml', 'Primont', 'Destellos luminosos color dorado, ideales para eventos especiales.', '', 'Spray y bruma', 'Aplicar a 30 cm de distancia una vez terminado el peinado. Sale fácil con el lavado.', '180 ml'),
 ('Destellos Silver 180 ml', 'Primont', 'Destellos luminosos color plateado, ideales para eventos especiales.', '', 'Spray y bruma', 'Aplicar a 30 cm de distancia una vez terminado el peinado. Sale fácil con el lavado.', '180 ml'),
 ('Desenredante Instantáneo Top Finish 250 ml', 'Primont', 'Tratamiento disciplinante: aporta suavidad y brillo y facilita el peinado con acción desenredante inmediata. Ideal antes del brushing, el peinado o el corte.', '', 'Tratamientos', '', '250 ml'),
 ('Protector Térmico Top Finish 250 ml', 'Primont', 'Protege el cabello del calor de secadores, rizadores y planchita. Con provitamina B: nutre e hidrata, y deja el cabello dócil y brillante.', '', 'Protector térmico', 'Lavar con shampoo y acondicionador y secar con toalla. Aplicar el protector y seguir con el secado y peinado habitual.', '250 ml'),
 ('Revelador en Crema Colormaster 90 ml (vol. 20 y 30)', 'Fidelité', 'Revelador en crema volumen 20 y 30, para mezclar únicamente con la Coloración en Crema Colormaster. Aplicación localizada y controlable, viscosidad óptima, evita el resecamiento.', '2500', 'Coloración', 'Mezclar sólo con Coloración en Crema Colormaster, relación 1 + 1,5: 60 g de coloración + 90 ml de revelador. Usar balanza.', '90 ml'),
]
filas = [dict(zip(COLS, [n, m, d, pr, '', c, '', 'si', '', u, ct])) for n, m, d, pr, c, u, ct in P]
viejas = list(csv.DictReader(open('BeautyStore-productos.csv', encoding='utf-8-sig', newline='')))
ya = {r['nombre'] for r in viejas}
nuevas = [f for f in filas if f['nombre'] not in ya]
with open('BeautyStore-productos.csv', 'a', encoding='utf-8', newline='') as fh:
    csv.DictWriter(fh, COLS).writerows(nuevas)
N, TAB = '\n', '\t'
q = lambda s: '"' + s.replace('"', '""') + '"' if N in s else s
out = os.path.expanduser('~/Downloads/BEAUTY STORE - productos nuevos 2 para pegar.tsv')
open(out, 'w', encoding='utf-8', newline='').write('\r\n'.join(TAB.join(q(f[c]) for c in COLS) for f in filas))
print(len(nuevas), 'agregadas al CSV;', len(filas), 'filas para pegar;', sum(1 for f in filas if not f['precio']), 'sin precio')
