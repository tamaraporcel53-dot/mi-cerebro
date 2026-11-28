# Fábrica de propuestas (armada el 2026-11-28)

Objetivo de Tamy: **10 propuestas por día** de páginas web para negocios de belleza.
Cada propuesta = página de muestra con las fotos reales del Instagram del negocio + 4 capturas de celular + archivo único + mensaje.

## Paso a paso (lo hace el agente)

1. **Mirar el Instagram** en el navegador (`https://www.instagram.com/<usuario>/`) y sacar datos con este script:
   ```js
   ({desc:(document.querySelector('meta[name=description]')||{}).content,
     links:[...document.querySelectorAll('header a')].map(a=>a.innerText.replace(/\n/g,' ')+' -> '+a.href.slice(0,140))})
   ```
   - Si la bio dice "turnos por @otra_cuenta", el negocio es esa otra cuenta (pasó con Lovey y Mumy).
   - Si el link de la bio es un linktree, abrirlo: ahí suele estar el WhatsApp.
2. **Sacar las direcciones de las fotos** (en la misma pestaña):
   ```js
   [...document.querySelectorAll('img')].filter(i=>/cdninstagram|fbcdn/.test(i.currentSrc||i.src)).map((i,k)=>[k,i]).filter(([k,i])=>k===0||/^(Photo|Video)/.test(i.alt)).map(([k,i])=>(k===0?'perfil':(i.alt.startsWith('Video')?'v':'p')+String(k).padStart(2,'0'))+' '+(i.currentSrc||i.src)).join('\n')
   ```
   Guardar el resultado en un .txt en el scratchpad. (Instagram bloquea mandarlas directo desde la página.)
3. **Bajar las fotos:** `python -I fabrica/descargar.py <slug> <archivo.txt>` (desde `paginas-web`).
   Deja las fotos en `<slug>/img/` y una hoja para mirarlas en `%TEMP%/hoja-<slug>.png`. Mirar la hoja y elegir.
4. **Escribir `<slug>/datos.json`** (ver ejemplo abajo).
5. **Generar:** `python -I fabrica/generar.py <slug>` → arma la página, el archivo único y las capturas en
   `Descargas/Propuestas/<carpeta>/` (1-inicio, 2-servicios, 3-…, 4-turno, compu aparte, mensaje.txt).
6. **Mirar 1 o 2 capturas** antes de mandárselas a Tamy. Anotar el negocio en `clientes-la-plata.md`.

## Reglas que salieron de la práctica

- **Fotos reales del Instagram, nunca dibujos** (Tamy lo pidió explícitamente con Malena).
- **Antes y después: caras completas, lado a lado**, nunca la cara partida a la mitad (pedido de Tamy con Mumy).
  Las fotos de Instagram con antes/después vienen como collage: el antes a la izquierda y el después a la derecha. La plantilla las separa sola.
- **Nada inventado:** ni reseñas, ni precios que no figuran, ni seguidores falsos. Si un precio es de un posteo viejo, "consultá vigencia".
- **No usar fotos con marca de agua de otra cuenta** (TikTok de otra persona) ni capturas de video con bordes negros.
- **Si el negocio ya tiene web**, la propuesta es de *mejora*: revisar qué le falta (precios, horarios, velocidad en celular, Google).
- Siempre agregar **algo que no tengan** en su Instagram (test, calculadora, promo del día, zonas, etc.). La plantilla trae lo básico; lo especial se agrega a mano en `<slug>/index.html` cuando vale la pena.
- Mensaje: cercano y profesional, corto si la cuenta es grande. A cuentas grandes, al Instagram del **negocio**, no al personal.

## Estilos disponibles (`"estilo"`)

| Estilo | Para quién | Letras |
|---|---|---|
| `claro` | salones elegantes, uñas, pestañas | Cormorant Garamond + Jost |
| `retro` | marcas juveniles, colores fuertes | DM Serif Display + DM Sans, bordes y sombras marcadas |
| `oscuro` | tiendas y marcas de lujo, negro y dorado | Playfair Display + Jost |
| `moderno` | estética médica, clínicas | Poppins + Lora |

Los colores salen de `"colores"`: `primario` (botones y acentos), `oscuro` (barra de arriba y pie), `fondo`, `fondo2` (bandas alternadas). Si `fondo` es oscuro, la página se arma en modo oscuro sola.

## Ejemplo de datos.json

```json
{
  "nombre": "Nombre del negocio",
  "carpeta": "Nombre para la carpeta en Descargas",
  "subtitulo": "Nails & Lashes",
  "instagram": "usuario_sin_arroba",
  "estilo": "claro",
  "colores": {"primario": "#B76E79", "oscuro": "#8E4C58", "fondo": "#FFFFFF", "fondo2": "#FBEAEC"},
  "logo": "perfil.jpg",
  "descripcion": "Una línea para Google.",
  "hero": {"antetitulo": "Nails & Lashes", "titulo": "Uñas y pestañas que *hablan por vos*",
           "texto": "Una o dos líneas.", "foto": "p16.jpg", "foto2": "p10.jpg",
           "chips": ["Kapping", "Semis"], "dato": ["+1.200", "publicaciones"]},
  "servicios_titulo": "Elegí tu *momento*",
  "servicios": [{"nombre": "Kapping", "texto": "…", "foto": "p05.jpg", "chips": ["…"], "precio": "$ 16.000"}],
  "nota_precios": "Precios en efectivo…",
  "antes_despues": ["p11.jpg", "p14.jpg"],
  "galeria": ["p07.jpg", "p09.jpg", "p12.jpg"],
  "sobre": {"titulo": "Hola, soy *Male*", "textos": ["…"], "foto": "p16.jpg", "datos": [["+8", "años"]]},
  "datos_contacto": [["Dirección", "Calle 15 n.º 1196"], ["Instagram", "@usuario"]],
  "mapa": "Calle 15 1196, La Plata",
  "horario": {"1": [[9, 13], [16, 20]], "2": [[9, 20]], "6": [[9, 14]]},
  "horario_texto": [["Lunes a viernes", "9 a 20 h", "1,2,3,4,5"], ["Sábados", "9 a 14 h", "6"], ["Domingos", "Cerrado", "0"]],
  "foto_local": "v07.jpg",
  "reserva": "whatsapp",
  "whatsapp": "",
  "saludo": "¡Hola Male!",
  "pie": "Una línea con dirección y redes",
  "mensaje": "El mensaje para que Tamy le mande"
}
```

- `*palabras*` en títulos → cursiva destacada.
- `horario`: 0 = domingo … 6 = sábado; horas con decimales (8.5 = 8:30). Si falta, no aparece el cartel "abierto ahora".
- `reserva`: `"whatsapp"` (manda al número; vacío = WhatsApp deja elegir el chat) o `"dm"` (arma el mensaje y abre el directo de Instagram).
- Secciones opcionales: `antes_despues`, `galeria`, `sobre`, `foto_local`. Si no están, no aparecen.
