# Genera BeautyStore-productos.csv (listo para la Hoja 1). Textos: Juli y Ro + fidelite.com.ar
import csv, os
from BeautyStore_textos import texto
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MASC="Aplicar sobre el cabello lavado y húmedo, evitando la raíz. Dejar actuar de 3 a 5 minutos y enjuagar. Frecuencia de uso recomendada: dos veces por semana."
SH="Aplicar una pequeña cantidad sobre el cabello mojado. Masajear con la yema de los dedos hasta esparcir el producto en toda la cabellera. Dejar actuar al menos 1 minuto y enjuagar con abundante agua."
AMP="Aplicar el contenido de la ampolla sobre el cabello lavado y húmedo. Esparcir, evitando la raíz. Dejar actuar mínimo 5 minutos. Enjuagar con agua tibia. Para una recuperación intensiva, aplicar dos veces por semana."
CAVM="Aplicar una pequeña cantidad sobre el cabello mojado. Masajear con la yema de los dedos hasta esparcir el producto por toda la cabellera. Dejar actuar de 3 a 5 minutos y enjuagar con abundante agua."
PEI="Aplicar la cantidad necesaria sobre el cabello húmedo. Masajear esparciendo el producto por toda la cabellera y proceder al peinado. No enjuagar. Dejar secar naturalmente o con secador de cabello."
KD="Reestructurante y anti-frizz. Repara y fortalece la fibra capilar dañada. Le devuelve su soltura y flexibilidad natural, logrando un cabello suave, con brillo y vitalidad. Ideal para cabellos quebradizos y maltratados."
KM="Repara y fortalece la fibra capilar dañada. Devuelve la vitalidad y el brillo, y otorga suavidad al cabello."
CV="Tratamiento anti-age con extracto de caviar, D-Pantenol y proteínas de trigo, seda, soja y arroz. Combate y retrasa el envejecimiento capilar. Devuelve la vitalidad perdida, con brillo, suavidad e hidratación. Con filtro UV."
AR="Para todo tipo de cabellos, a base de aceite virgen de argán. Tratamiento anti-age de hidratación profunda y nutrición intensa, con textura ligera y brillo instantáneo. Anti-frizz y con filtro UV."
ARM="Aplicar la cantidad necesaria sobre el cabello húmedo. Esparcir de manera uniforme de medios a puntas (a 1 cm de la raíz). Masajear y peinar. Dejar actuar no menos de 10 minutos. Enjuagar con abundante agua."
ARS="Tratamiento capilar anti-age con aceite virgen de argán, para todo tipo de cabellos. Combate el frizz, aporta hidratación profunda, nutrición intensa y brillo instantáneo. Gran poder desenredante. Con filtro UV."
EX="Desarrollada para usar después de la coloración Colormaster. Su pH extra ácido sella la fibra capilar y fija el color. Hidratación profunda y gran poder desenredante, para un cabello saludable y con brillo."
EXM="Aplicar la cantidad necesaria, de medios a puntas, sobre el cabello mojado. Dejar actuar de 3 a 5 minutos. Enjuagar bien."
AL="Contiene aceite de almendras. Aporta vitaminas e hidratación profunda, para un cabello sano y fuerte."
CO="Remueve los residuos y produce una renovación capilar. Reestructura el cabello. Exquisita fragancia."
SP="Spray y bruma"
S,AC,T,A,P,RP="Shampoo","Acondicionador","Máscaras y tratamientos","Ampollas","Cremas de peinar","Reparador de puntas"
# nombre, descripción, precio (None = falta), portada, foto, modo de uso, contenido
L=[
("Shampoo Cremoso Neutro Colormaster 1000 ml","Limpieza profunda para todo tipo de cabellos, especialmente cueros cabelludos sensibles. Mantiene el color.",8500,S,"shampoo-neutro-1000","Aplicar sobre el cabello húmedo y masajear hasta lograr una espuma abundante. Enjuagar con agua tibia.","1000 ml"),
("Acondicionador Cremoso Ácido Colormaster 1000 ml","Sella las cutículas y acondiciona. Mejora al instante la textura y el brillo. Suavidad y color radiante de la raíz a las puntas. Para todo tipo de cabellos. pH 4.5.",8500,AC,"colormaster-acondicionador","Aplicar sobre el cabello recién lavado con Shampoo Colormaster. Esparcir, dejar actuar 2 minutos y enjuagar.","1000 ml"),
("Shampoo Keratina 230 ml",KD,4900,S,"keratin-shampoo-250",SH,"230 ml"),
("Acondicionador Keratina 230 ml",KD,4900,AC,"keratin-acondicionador-230-ellas","Aplicar una pequeña cantidad sobre el cabello mojado. Masajear con la yema de los dedos hasta esparcir el producto de medios a puntas. Dejar actuar al menos 1 minuto y enjuagar con abundante agua.","230 ml"),
("Shampoo Keratina 900 ml",KD,14900,S,"keratin-shampoo-900",SH,"900 ml"),
("Shampoo Mythical Argán 260 ml",ARS,6900,S,"argan-shampoo-260",SH,"260 ml"),
("Acondicionador Mythical Argán 260 ml",ARS,6900,AC,"argan-acondicionador-260","Aplicar sobre el cabello recién lavado con shampoo. Esparcir por toda la cabellera evitando el cuero cabelludo. Peinar y dejar actuar al menos 3 minutos. Enjuagar.","260 ml"),
("Máscara Extra Ácida Colormaster 270 g",EX,5500,T,"colormaster-extra-acid-270",EXM,"270 g"),
("Máscara Extra Ácida Colormaster 1000 g",EX,15900,T,"colormaster-extra-acid-1000",EXM,"1000 g"),
("Máscara Keratina 270 g",KM,5500,T,"keratin-mascara-270",MASC,"270 g"),
("Máscara Keratina 1000 g",KM,15900,T,"keratin-mascara-1000",MASC,"1000 g"),
("Máscara Caviar Hidro-Nutritiva 250 ml",CV,8500,T,"caviar-mascara-chica",CAVM,"250 ml"),
("Máscara Caviar Hidro-Nutritiva 1000 ml",CV,15900,T,"caviar-mascara-1000",CAVM,"1000 ml"),
("Máscara Mythical Argán 250 ml",AR,9500,T,"argan-mascara-chica",ARM,"250 ml"),
("Máscara Mythical Argán 1000 ml",AR,15900,T,"argan-mascara-1000",ARM,"1000 ml"),
("Máscara Almendras 270 g",AL,5500,T,"almendras-mascara-270",MASC,"270 g"),
("Máscara Almendras 1000 g",AL,15900,T,"almendras-mascara-1000",MASC,"1000 g"),
("Máscara Coco & Vainilla 270 g",CO,5500,T,"coco-vainilla-mascara-270",MASC,"270 g"),
("Máscara Coco & Vainilla 1000 g",CO,15900,T,"coco-vainilla-mascara-1000",MASC,"1000 g"),
("Ampolla Complejo Nutritivo Instantáneo 15 ml","Para cabellos opacos, debilitados y quebradizos. Repara al instante gracias a la acción nutritiva e hidratante del D-Pantenol y la vitamina B6. Alto poder desenredante. Precio por unidad.",2200,A,"complejo-nutritivo","Si tiene partes blancas (congelamiento), sumergir la ampolla en agua caliente hasta que recupere su transparencia.\nMezclar los 15 ml con 60 ml de agua tibia en un bol, con pincel, hasta obtener una crema homogénea. Aplicar sobre el cabello lavado y húmedo, evitando la raíz. Dejar actuar mínimo 10 minutos con vapor o 20 minutos con gorra plástica y enjuagar. Para una recuperación intensiva, dos veces por semana.","1 ampolla de 15 ml"),
("Ampolla Keratina 15 ml","Complejo keratínico reestructurante para cabellos débiles, dañados y quebradizos. Forma un microfilm que reconstituye y protege la fibra. Brillo desde la primera aplicación. Anti-frizz. Precio por unidad.",2200,A,"ampolla-keratina",AMP,"1 ampolla de 15 ml"),
("Ampolla Semillas de Lino 15 ml","Para cabellos sensibilizados y dañados. Con ácidos grasos, ceramidas y siliconas: reestructura la fibra capilar, aporta nutrientes y cierra la cutícula. Anti-frizz. Precio por unidad.",2200,A,"ampolla-lino",AMP,"1 ampolla de 15 ml"),
("Ampolla Caviar Hidro-Nutritiva 15 ml","Con extracto de caviar, proteínas vegetales y D-Pantenol. Para cabellos débiles, opacos y ásperos. Vitalidad y brillo en una sola aplicación. Sin enjuague. Precio por unidad.",2200,A,"ampolla-caviar","Aplicar el contenido de la ampolla sobre el cabello acondicionado y húmedo. Masajear y esparcir por toda la cabellera, evitando las raíces. No enjuagar. Proceder al peinado.","1 ampolla de 15 ml"),
("Crema de Peinar Caviar Multi-Acción 230 ml","Hidrata y modela todo tipo de cabellos. "+CV,6500,P,"caviar-crema-multiaccion-230",PEI,"230 ml"),
("Crema de Peinar Caviar Rulos 230 ml","Para rulos, rizos y ondas: los define y controla, hidratados, naturales y sin frizz. Prolonga el efecto obtenido con bucleras. "+CV,6500,P,"caviar-crema-rulos-230",PEI,"230 ml"),
("Spray Kill Frizz 120 ml","Bruma capilar que otorga brillo, suavidad e hidratación profunda. Ayuda a combatir el frizz y deja el cabello suave y fácil de peinar. Ultraligera, no deja efecto oleoso.",10500,SP,"killfrizz-spray-120","Agitar antes de usar. Vaporizar a 15 cm de distancia sobre el cabello húmedo o seco, evitando el contacto con el cuero cabelludo. Peinar en forma habitual. No enjuagar.","120 ml"),
("Shampoo Kill Frizz 230 ml","Tratamiento anti-frizz. Hidrata el cuero cabelludo, repara las cutículas dañadas desde el primer lavado, y aporta brillo y suavidad. Fragancia delicada.",6900,S,"killfrizz-shampoo",SH,"230 ml"),
("Máscara Kill Frizz 250 ml","Máscara capilar ultra hidratante. Aporta nutrición y luminosidad. Repara la cutícula dañada desde la primera aplicación y ayuda a controlar el frizz.",None,T,"killfrizz-mascara","Aplicar una generosa cantidad en la palma de la mano y distribuir sobre el cabello mojado. Dejar actuar no menos de 5 minutos y enjuagar con abundante agua. Frecuencia recomendada: de 2 a 3 veces por semana.","250 ml"),
("Sérum Reparador de Puntas Semillas de Lino 30 ml","Para cabellos finos y delicados. Previene y reduce las puntas dobles y repara las ya dañadas. Con filtro UV.",12900,RP,"reparador-puntas","Colocar una pequeña cantidad en la palma de las manos y distribuir en forma uniforme sobre el cabello húmedo o seco. En seco, alisa y sella la cutícula. Para un acabado más liso, esparcir en húmedo antes del secador y después aplicar un poco en las puntas.","30 ml"),
]
# Accesorios: nombre, marca, descripción, precio, tipo, foto
CE,LI="Accesorios, Cepillos","Accesorios, Limas"
ACC=[
("Cepillo Delfín Grande J160","Jessamy","Cepillo de la línea Delfín, tamaño grande. Varios colores. Consultá los disponibles.",4500,CE,"jessamy-cepillo-delfin-j160"),
("Cepillo Neumático Metalizado C951","Jessamy","Cepillo neumático metalizado, con mango negro.",7500,CE,"jessamy-cepillo-neumatico-c951"),
("Cepillo Ultraliviano Cuadrado C2303","Jessamy","Cepillo cuadrado ultraliviano. Consultá los colores disponibles.",8500,CE,"jessamy-cepillo-ultraliviano-c2303"),
("Cepillo Tipo Spazzola Plateado C106","Jessamy","Cepillo tipo spazzola, color plateado.",7500,CE,"jessamy-cepillo-spazzola-c106"),
("Lima Recta Negra 100/180 L26","Jessamy","Lima recta negra, grano 100/180.",900,LI,"jessamy-lima-recta-negra-l26"),
("Pinza para Depilar Punta Dorada P430","XZN","Pinza para depilar con punta dorada. Industria argentina. 1 unidad.",4500,"Accesorios, Pinzas","xzn-pinza-depilar-p430"),
("Gorro Térmico Metalizado Aluminio G42","Jessamy","Gorro térmico metalizado de aluminio, con borde elastizado.",5900,"Accesorios, Gorros","jessamy-gorro-termico-g42"),
]
# Otras marcas: nombre, marca, descripción, precio, tipo, foto, modo de uso, contenido
OTR=[
("Tratamiento Acondicionador Equave 2 Phase 250 ml","Revlon","Tratamiento nutritivo en dos fases. Hidrata y nutre el cabello seco, dañado y frágil. Sin enjuague. Industria argentina.",18000,"Tratamientos","revlon-equave-2phase-250","Agitar bien antes de usar para mezclar las dos fases. Vaporizar sobre el cabello húmedo o seco y peinar. No enjuagar.","250 ml"),
("Sérum Lisso Look Lovely Color 100 ml","Revlon","Controller serum. Alisa, controla y nutre los cabellos secos, rebeldes y encrespados. Industria argentina.",23500,"Sérum","lovely-lissolook-serum-100","","100 ml"),
]
with open('BeautyStore-productos.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow("nombre,marca,descripcion,precio,precio mayorista,categoria,foto,mostrar,nota,modo de uso,contenido".split(','))
    for n,d,p,c,i,m,k in sorted(L,key=lambda x:[S,AC,T,A,P,SP,RP].index(x[3])):
        d,m=texto(n,d,m)
        i='fidelite-'+i+'.jpg'
        assert os.path.exists('beautystore/img/'+i),i
        w.writerow([n,'Fidelité',d,p or '','',c,i,'si','',m,k])
    for n,ma,d,p,c,i,m,k in OTR:
        d,m=texto(n,d,m)
        assert os.path.exists('beautystore/img/'+i+'.jpg'),i
        w.writerow([n,ma,d,p or '','',c,i+'.jpg','si','',m,k])
    for n,ma,d,p,c,i in sorted(ACC,key=lambda x:x[4]):
        assert os.path.exists('beautystore/img/'+i+'.jpg'),i
        w.writerow([n,ma,d,p or '','',c,i+'.jpg','si','','',''])
print(len(L)+len(ACC)+len(OTR),'productos')
