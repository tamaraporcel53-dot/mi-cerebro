# Beauty Store — cómo cargar productos con la planilla

Armado el 2026-11-28. La página lee los productos de una **planilla de Google**. Lo que cambian en la planilla aparece en la página solo, sin tocar nada más.

---

## PARTE 1 — La armás vos una sola vez (Tamy)

1. Entrá a **sheets.google.com** con una cuenta de Google y creá una **hoja en blanco**. Ponele de nombre "Productos Beauty Store".
2. **Archivo → Importar → Subir** → elegí `BeautyStore-planilla-modelo.csv` (está en la carpeta `paginas-web`).
   En "Ubicación" elegí **"Reemplazar hoja de cálculo"** → Importar datos. Quedan los 8 productos de muestra.
3. **Archivo → Compartir → Publicar en la web**:
   - En la primera lista elegí la hoja (no "Todo el documento").
   - En la segunda elegí **"Valores separados por comas (.csv)"**.
   - Tocá **Publicar** y copiá el link que aparece (empieza con `https://docs.google.com/spreadsheets/d/e/...`).
4. **Pasame ese link.** Lo pego en la página (en `PLANILLA`) y lo pruebo.
5. **Compartí la planilla con Juli y Ro** (botón verde "Compartir" → sus mails → **Editor**). Así la editan desde la app de Google Sheets en el celu.

> ⚠️ Lo que está "publicado en la web" lo puede ver cualquiera que tenga el link. Pongan solo lo que va en la página (nada de costos ni datos de clientas).

---

## PARTE 2 — Para Juli y Ro (cómo se usa)

Una fila = un producto. Las columnas:

| Columna | Qué va | Ejemplo |
|---|---|---|
| **nombre** | Nombre del producto (obligatorio) | Ampolla de Argán |
| **marca** | La línea chiquita de arriba (marca o tipo) | Primont |
| **descripcion** | Una frase corta. En el celu no se ve, solo en la compu | Hidratación profunda y brillo |
| **precio** | Precio público, solo el número | 12500 |
| **precio mayorista** | Opcional. Si lo dejan vacío, se calcula solo con 20% menos | 9500 |
| **categoria** | Una o varias, separadas por coma. Con eso se arman los botones para filtrar | Capilar, Ampollas |
| **foto** | El link de la foto (ver abajo) | |
| **mostrar** | `si` (o vacío) = se ve · `agotado` = se ve con "Sin stock" y no se puede pedir · `no` = no aparece | si |

**Para cambiar un precio:** lo cambian en la columna y listo.
**Producto nuevo:** agregan una fila abajo.
**Se quedaron sin stock:** ponen `agotado` en "mostrar". Cuando vuelve, ponen `si`.
**Sacar un producto:** ponen `no` (mejor que borrar la fila, así lo recuperan después).

### Las fotos
1. Suban la foto a **Google Drive**.
2. Tocá los tres puntos de la foto → **Compartir** → en "Acceso general" elegí **"Cualquier persona con el enlace"**.
3. **Copiar vínculo** y pegarlo en la columna **foto**.

Si la foto no carga (por ejemplo, porque no está compartida), en su lugar aparece el logo de Beauty Store. Mejor fotos **cuadradas con fondo blanco**.

### ¿Cuánto tarda en verse?
En las pruebas del 2026-11-28 apareció a los 47 segundos, volvió a verse el precio viejo unos 2 minutos, y desde los 4 a 5 minutos quedó fijo el nuevo. Contar **unos 5 minutos** (una sola medición). Si no ven el cambio, esperen un rato y recarguen la página.

---

## Qué hace la página con esto

- Muestra el **precio** en cada producto. Si no tiene precio, dice "Consultá precio".
- En el pedido muestra el **precio de cada producto y el total**.
- **Mayorista automático:** cuando el pedido llega a **60 productos**, todos los precios bajan un **20%** y el WhatsApp les llega como "pedido MAYORISTA". Antes de llegar, le avisa a la clienta cuántos le faltan. *(60 y 20% están para confirmar con ellas: se cambian en un minuto.)*
- El mensaje de WhatsApp les llega con cantidades, precios y total.
- Si la planilla no carga (sin internet, link mal), la página muestra los productos de muestra y no se rompe.
