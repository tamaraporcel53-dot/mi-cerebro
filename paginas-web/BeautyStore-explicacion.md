# Beauty Store — cómo funciona la página (para la reunión con Juli y Ro)

Armado el 2026-11-28 a partir de la página de muestra (`beautystore/index.html`) y de lo que pidieron por audio.

---

## PARTE 1 — Para leer vos antes de ir

### La idea en una frase
Es su **vidriera online con carrito**: la clienta elige productos desde el celu, toca un botón y **el pedido les llega armado a su WhatsApp**. Ellas confirman precio, stock y entrega, y cobran como siempre (Mercado Pago).

### Lo que tenés que tener claro (y decir si preguntan)
- **La página NO cobra sola.** No hay pago con tarjeta adentro de la página. El cobro sigue siendo por Mercado Pago, como hoy.
- **No cobra comisión por venta.** No es Tienda Nube ni Mercado Libre: no se llevan un porcentaje.
- **No descuenta stock sola.** Si algo se agota, lo marcan `agotado` en la planilla y la página muestra "Sin stock".
- **Se ve perfecta en celular** (que es donde la van a abrir sus clientas) y también en compu.

### "¿Cómo cargamos nosotras los productos?" — con una planilla de Google (armado el 2026-11-28)
Ellas tienen una **planilla de Google** (como un Excel) en el celu. Cada fila es un producto: nombre, precio, foto, categoría y si está disponible. **Lo que cambian ahí aparece en la página solo**, sin pedirte nada.
- Cambiar un precio → lo cambian en la planilla.
- Producto nuevo → agregan una fila.
- Sin stock → escriben `agotado` y en la página dice "Sin stock".
- Fotos → las suben a Google Drive y pegan el link.

Paso a paso completo (para vos y para ellas): [BeautyStore-planilla-instrucciones.md](BeautyStore-planilla-instrucciones.md).

**Qué decir sobre el mantenimiento:** con la planilla no lo necesitan para productos y precios. Los $15.000/mes quedan para cambios de diseño, promos o secciones nuevas.

> Probado el 2026-11-28 con una planilla de prueba en la compu: precios, total, "Sin stock", productos ocultos, foto rota y mayorista. **Conectado y probado el 2026-11-28 con una planilla de muestra de Google** (precios de ejemplo): https://docs.google.com/spreadsheets/d/10MseOZEuF3_Z0rM1faZr2pPPbw1AUMR8x_cn3vJsMGY/edit · Falta probar las fotos de Drive. La página sigue solo en la compu.

### ⚠️ "¿Qué es el 1.er año incluido?"
Es **solo para el plan con dominio** ($190.000):
- **Dominio** = la dirección propia, tipo `beautystorelp.com.ar` *(nombre de ejemplo: hay que ver si está libre)*.
- El **primer año del dominio ya está pago** dentro de los $190.000, y queda **a nombre de ellas**.
- **Desde el 2.º año**: renovación **$15.000 por año** (si no se renueva, la dirección se pierde).
- Con el **plan simple** ($150.000) la dirección es gratis, tipo `beautystore.netlify.app`, y **no tiene costo anual**.

### Lo que ya les propusiste (para no contradecirte)
- Precios: **Simple $150.000** (link gratis) · **Con dominio $190.000**.
- Forma de pago que propusiste: **2 cuotas de $75.000** (eso es el plan Simple). La 1.ª al arrancar, con la página ya publicada (queda en tu cuenta hasta completar el pago); la 2.ª al mes.
  - Si eligen **con dominio**, serían 2 cuotas de **$95.000**. Tenelo pensado.
- Ellas dijeron que no lo hicieron antes por plata: el plan Simple es la entrada más fácil.

---

## PARTE 2 — Para mostrarles (recorrido por la página, en el celu)

Abrí la página y andá bajando en este orden:

1. **Arriba: el cartel "Abierto ahora / Cerrado"**
   Cambia solo según la hora de Argentina y su horario cortado (lunes a sábado 9 a 14 y 16 a 20). Si es domingo dice "Cerrado · abrimos el lunes a las 9".

2. **Categorías** (Capilar, Accesorios, Belleza y perfumes)
   Tocás una y te lleva directo a esos productos.

3. **"Armá tu pedido"** — lo más importante
   - Cada producto tiene foto, marca, nombre, descripción y el botón **Agregar**.
   - Abajo aparece una barrita: *"Tu pedido: 3 productos — Ver pedido"*.
   - En **Ver pedido** la clienta: ajusta cantidades (+ / −), pone su nombre, elige **Retiro en el local** o **Envío** (si es envío, pone la dirección) y deja un comentario.
   - Toca **"Enviar pedido por WhatsApp"** → se abre WhatsApp con el mensaje ya escrito, listo para mandárselo a ellas.
   - Ellas responden confirmando precio, stock y entrega, y le pasan el Mercado Pago.

4. **Test "¿Qué ampolla necesita tu pelo?"**
   La clienta elige cómo tiene el pelo (seco, áspero, con frizz, castigado, quebradizo) y la página le recomienda una ampolla (argán, caviar, lino, complejo nutritivo, keratina) con botón para agregarla al pedido. **Esto no lo tiene su Instagram**: vende solo y ahorra preguntas.

5. **Quiénes somos** — Juli & Ro, con su foto en el local.

6. **Mayorista** — para revendedoras, peluquerías y centros de estética. Hoy es un botón que pide la lista por WhatsApp.

7. **Visitanos** — dirección (Calle 149 n.º 1426, e/ 61 y 62, Los Hornos), horarios con el día de hoy marcado y botón **Cómo llegar** (abre Google Maps).

8. **Botón verde de WhatsApp** flotando siempre en la esquina.

> Hoy dice "Propuesta de diseño" arriba y el pedido no está conectado a su número todavía. Eso se completa cuando arrancamos.

---

## Lo que pidieron y cómo queda

| Pidieron | Cómo se hace |
|---|---|
| **Precio público en cada producto** | **Hecho:** el precio sale de la planilla y en el pedido se ve el total |
| **Sección mayorista: desde 60 productos, 20% menos** | **Hecho:** cuando el pedido llega a 60, todos los precios bajan 20% y el WhatsApp les llega como "pedido MAYORISTA". Si un producto tiene otro precio mayorista, lo ponen en su columna. *(Confirmar las reglas con ellas, ver abajo)* |
| **Usar sus fotos con fondo blanco** | Sí: quedan mejor que las de Instagram. Que las pasen todas juntas |

---

## Preguntas para hacerles en la reunión (anotá las respuestas)

1. **Número de WhatsApp** al que tienen que llegar los pedidos.
2. **Lista de productos**: nombre, marca, precio público, foto y categoría. ¿Cuántos son, más o menos?
3. **Mayorista**: ¿los 60 son 60 unidades sueltas o 60 de un mismo producto? ¿Se pueden mezclar? ¿El 20% es para todo o hay productos que no entran?
4. **Envíos**: ¿a qué zonas? ¿Tienen costo fijo o se cotiza por WhatsApp?
5. **¿Plan Simple (link gratis) o con dominio?** Si es con dominio, ¿qué nombre quieren?
6. **¿Cada cuánto cambian los precios?** (Con eso ves si les conviene el mantenimiento de $15.000/mes.)
7. ¿Quieren sumar **perfumes** como categoría aparte?
