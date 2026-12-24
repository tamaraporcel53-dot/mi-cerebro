"""Fábrica de propuestas: arma la página de muestra de un negocio a partir de su datos.json.

Uso:  python -I fabrica/generar.py <slug>
      (desde la carpeta paginas-web; el negocio tiene que tener <slug>/datos.json y sus fotos en <slug>/img/)

Hace todo:
  1. Arma <slug>/index.html con la plantilla y el estilo elegido.
  2. Arma la página en un solo archivo (con las fotos adentro).
  3. Saca las capturas en celular y compu con Edge.
  4. Deja todo en Descargas/Propuestas/<carpeta>/ numerado, con el mensaje listo en mensaje.txt.
"""
import base64, html, json, os, re, shutil, subprocess, sys, threading, time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent          # paginas-web
FABRICA = BASE / "fabrica"
DESCARGAS = Path.home() / "Downloads" / "Propuestas"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
PUERTO = 5599

# ---------- Estilos ----------
ESTILOS = {
    "claro": dict(
        fuentes="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Jost:wght@400;500;600&display=swap",
        display='"Cormorant Garamond", Georgia, serif', texto='"Jost", "Segoe UI", sans-serif',
        peso_titulos="400", extra_titulos="", peso_logo="500", radio="24px",
        extra_btn="", extra_card="", extra_f1=""),
    "retro": dict(
        fuentes="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=DM+Serif+Display:ital@0;1&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap",
        display='"DM Serif Display", Georgia, serif', texto='"DM Sans", "Segoe UI", sans-serif',
        peso_titulos="400", extra_titulos="", peso_logo="400", radio="24px",
        extra_btn=";box-shadow:4px 4px 0 var(--texto);border-color:var(--texto)",
        extra_card=";border:2px solid var(--texto);box-shadow:6px 6px 0 var(--fondo2)", extra_f1=";border:3px solid var(--texto)"),
    "oscuro": dict(
        fuentes="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500;600&display=swap",
        display='"Playfair Display", Georgia, serif', texto='"Jost", "Segoe UI", sans-serif',
        peso_titulos="400", extra_titulos="", peso_logo="500", radio="22px",
        extra_btn="", extra_card="", extra_f1=";border:1px solid var(--primario)"),
    "moderno": dict(
        fuentes="https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,500;1,400&family=Poppins:wght@400;500;600;700&display=swap",
        display='"Poppins", "Segoe UI", sans-serif', texto='"Poppins", "Segoe UI", sans-serif',
        peso_titulos="600", extra_titulos="letter-spacing:-.02em", peso_logo="600", radio="22px",
        extra_btn="", extra_card="", extra_f1=""),
}


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mezclar(a, b, t):
    """Mezcla dos colores: t=0 da a, t=1 da b."""
    ra, rb = hex_rgb(a), hex_rgb(b)
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(ra, rb))


def luminancia(h):
    r, g, b = [c / 255 for c in hex_rgb(h)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def e(t):
    return html.escape(str(t or ""), quote=True)


def con_em(t):
    """Texto seguro donde *palabras* se ven en cursiva destacada."""
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


def img_tag(foto, alt="", extra=""):
    return f'<img src="img/{e(foto)}" alt="{e(alt)}" loading="lazy"{extra}>' if foto else ""


# ---------- Armado de la página ----------
def armar(d):
    est = ESTILOS[d.get("estilo", "claro")]
    c = d["colores"]
    oscuro_fondo = luminancia(c["fondo"]) < 0.2
    sobre = "#FFFFFF" if luminancia(c["primario"]) < 0.45 else "#1A1A1A"
    texto = c.get("texto") or ("#F3EEE8" if oscuro_fondo else "#2A2024")
    nombre = d["nombre"]
    secciones_menu = [("servicios", "Servicios")]

    # Hero
    estado = ('<span class="estado" id="estado"><i></i><span id="estado-txt">Pedí tu turno</span></span>'
              if d.get("horario") else "")
    h = d["hero"]
    foto2 = f'<div class="f f2">{img_tag(h.get("foto2"), h.get("foto2_alt", ""))}</div>' if h.get("foto2") else ""
    dato = ""
    if h.get("dato"):
        dato = f'<div class="dato"><b>{e(h["dato"][0])}</b>{e(h["dato"][1])}</div>'
    chips = "".join(f"<li>{e(x)}</li>" for x in h.get("chips", []))

    # Servicios
    servs = []
    opciones = []
    for s in d["servicios"]:
        lis = "".join(f"<li>{e(x)}</li>" for x in s.get("chips", []))
        precio = (f'<div class="precio"><span>{e(s.get("precio_detalle", "desde"))}</span><b>{e(s["precio"])}</b></div>'
                  if s.get("precio") else "")
        pos = f' style="object-position:{e(s["posicion"])}"' if s.get("posicion") else ""
        figura = f"<figure>{img_tag(s.get('foto'), s['nombre'], pos)}</figure>" if s.get("foto") else ""
        servs.append(
            f'<article class="serv">{figura}<div class="info"><h3>{e(s["nombre"])}</h3><p>{e(s.get("texto"))}</p>'
            f'<ul>{lis}</ul>{precio}<a class="btn btn-sm" href="#reservar" data-servicio="{e(s["nombre"])}">Reservar</a></div></article>')
        opciones.append(f"<option>{e(s['nombre'])}</option>")
    opciones.append("<option>Quiero que me asesoren</option>")
    precios_nota = f'<p class="lead" style="margin-top:22px;font-size:14px">{e(d["nota_precios"])}</p>' if d.get("nota_precios") else ""

    # Antes y después
    sec_ad = ""
    if d.get("antes_despues"):
        secciones_menu.append(("antes-despues", "Antes y después"))
        sec_ad = f"""<section class="alt" id="antes-despues"><div class="wrap ad-grid">
  <div><span class="eyebrow">Transformaciones</span><h2>{con_em(d.get('antes_despues_titulo', 'Mirá el *cambio*'))}</h2>
  <p class="lead" style="margin-top:14px">Así llegaron y así se fueron.</p><div class="miniaturas" id="miniaturas"></div></div>
  <div><div class="par" id="par"><div class="cara antes" id="c-antes" role="img" aria-label="Antes"><span class="et">Antes</span></div>
  <div class="cara despues" id="c-despues" role="img" aria-label="Después"><span class="et">Después</span></div></div>
  <div class="navpar"><button type="button" id="prev" aria-label="Anterior">←</button><span id="contador"></span><button type="button" id="next" aria-label="Siguiente">→</button></div></div>
</div></section>"""

    # Galería
    sec_gal = ""
    if d.get("galeria"):
        secciones_menu.append(("trabajos", "Trabajos"))
        fotos = "".join(f"<div>{img_tag(f, 'Trabajo de ' + nombre)}</div>" for f in d["galeria"])
        ig = f'<div style="display:flex;justify-content:center;margin-top:22px"><a class="btn" href="https://www.instagram.com/{e(d["instagram"])}/" target="_blank" rel="noopener">Ver más en @{e(d["instagram"])}</a></div>' if d.get("instagram") else ""
        sec_gal = f"""<section id="trabajos"><div class="wrap"><div class="head"><div><span class="eyebrow">Trabajos</span><h2>{con_em(d.get('galeria_titulo', 'Nuestros *trabajos*'))}</h2></div></div>
<div class="galeria">{fotos}</div>{ig}</div></section>"""

    # Sobre
    sec_sobre = ""
    if d.get("sobre"):
        so = d["sobre"]
        secciones_menu.append(("nosotros", so.get("menu", "Nosotros")))
        ps = "".join(f"<p>{e(p)}</p>" for p in so.get("textos", []))
        datos = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in so.get("datos", []))
        datos = f'<div class="datos">{datos}</div>' if datos else ""
        foto_sobre = f"<div class='foto'>{img_tag(so['foto'], nombre)}</div>" if so.get("foto") else ""
        sec_sobre = f"""<section class="sobre" id="nosotros"><div class="wrap{" sobre-grid" if foto_sobre else ""}">
{foto_sobre}
<div><span class="eyebrow">{e(so.get('eyebrow', 'Nosotros'))}</span><h2 style="margin-bottom:18px">{con_em(so.get('titulo'))}</h2>{ps}{datos}</div>
</div></section>"""
    secciones_menu.append(("visitanos", "Contacto"))

    # Visitanos
    paneles = []
    filas = "".join(f"<li><span>{e(a)}</span><b>{e(b)}</b></li>" for a, b in d.get("datos_contacto", []))
    boton_mapa = (f'<a class="btn btn-sm" href="https://www.google.com/maps/search/?api=1&amp;query={e(d["mapa"])}" target="_blank" rel="noopener">Cómo llegar</a>'
                  if d.get("mapa") else "")
    paneles.append(f'<div class="panel"><h3>Dónde estamos</h3><ul class="lista">{filas}</ul>{boton_mapa}</div>')
    if d.get("horario_texto"):
        hs = "".join(f'<li data-dias="{e(dias)}"><span>{e(a)}</span><b>{e(b)}</b></li>' for a, b, dias in d["horario_texto"])
        paneles.append(f'<div class="panel"><h3>Horarios</h3><ul class="lista">{hs}</ul><a class="btn btn-lleno btn-sm" href="#reservar">{e(d.get("texto_reservar", "Pedir turno"))}</a></div>')
    if d.get("foto_local"):
        paneles.append(f'<div class="panel" style="padding:0;overflow:hidden;min-height:260px">{img_tag(d["foto_local"], "El local", " style=\"width:100%;height:100%;object-fit:cover\"")}</div>')

    menu = "".join(f'<li><a href="#{a}">{e(b)}</a></li>' for a, b in secciones_menu)
    es_dm = d.get("reserva") == "dm"
    config = {
        "whatsapp": d.get("whatsapp", ""), "instagram": d.get("instagram", ""),
        "reserva": d.get("reserva", "whatsapp"), "saludo": d.get("saludo", f"¡Hola {nombre}!"),
        "horario": d.get("horario"), "antes_despues": d.get("antes_despues", []),
    }
    reemplazos = {
        "TITULO": e(nombre), "DESCRIPCION": e(d.get("descripcion", "")), "NOMBRE": e(nombre),
        "SUBTITULO": e(d.get("subtitulo", "")), "NOTA_PROPUESTA": e(d.get("nota_propuesta", "Con fotos de su Instagram · Precios y datos se completan con ustedes")),
        "FUENTES": est["fuentes"], "F_DISPLAY": est["display"], "F_TEXTO": est["texto"],
        "PESO_TITULOS": est["peso_titulos"], "EXTRA_TITULOS": est["extra_titulos"], "PESO_LOGO": est["peso_logo"],
        "RADIO": est["radio"], "EXTRA_BTN": est["extra_btn"], "EXTRA_CARD": est["extra_card"], "EXTRA_F1": est["extra_f1"],
        "C_PRIMARIO": c["primario"], "C_OSCURO": c["oscuro"], "C_FONDO": c["fondo"], "C_FONDO2": c["fondo2"], "C_TEXTO": texto,
        "C_SUAVE": mezclar(texto, c["fondo"], .38), "C_LINEA": mezclar(c["fondo2"], texto, .12), "C_SOBRE_PRIMARIO": sobre,
        "HEADER_BG": ("rgba(%d,%d,%d,.93)" % hex_rgb(c["fondo"])), "ESQUEMA": "dark" if oscuro_fondo else "light",
        "LOGO_IMG": f'<img src="img/{e(d["logo"])}" alt="">' if d.get("logo") else "",
        "MENU": menu, "TEXTO_RESERVAR": e(d.get("texto_reservar", "Pedir turno")),
        "ESTADO": estado, "HERO_ANTETITULO": e(h.get("antetitulo", "")), "HERO_TITULO": con_em(h["titulo"]),
        "HERO_TEXTO": e(h.get("texto")), "HERO_CHIPS": chips, "HERO_FOTO": e(h["foto"]), "HERO_FOTO_ALT": e(h.get("foto_alt", nombre)),
        "HERO_FOTO2": foto2, "HERO_DATO": dato,
        "SERVICIOS_TITULO": con_em(d.get("servicios_titulo", "Elegí tu *momento*")),
        "SERVICIOS_TEXTO": e(d.get("servicios_texto", "Elegí lo que necesitás y reservá en un minuto.")),
        "SERVICIOS": "".join(servs), "PRECIOS_NOTA": precios_nota,
        "SECCION_ANTES_DESPUES": sec_ad, "SECCION_GALERIA": sec_gal, "SECCION_SOBRE": sec_sobre,
        "VISITA_TITULO": con_em(d.get("visita_titulo", "Te *esperamos*")), "PANELES_VISITA": "".join(paneles),
        "RESERVA_TITULO": con_em(d.get("reserva_titulo", "Pedí tu *turno*")),
        "RESERVA_TEXTO": e(d.get("reserva_texto", "Completá estos datos y el pedido llega armado. Te confirmamos el horario." if not es_dm else
                                  "Completá estos datos: te armamos el mensaje y lo mandás por mensaje directo.")),
        "OPCIONES": "".join(opciones),
        "TEXTO_ENVIAR": "Copiar y abrir mensaje directo" if es_dm else "Enviar por WhatsApp",
        "PIE": e(d.get("pie", "")), "CONFIG_JS": json.dumps(config, ensure_ascii=False),
    }
    plantilla = (FABRICA / "plantilla.html").read_text(encoding="utf-8")
    pagina = re.sub(r"\{\{([A-Z0-9_]+)\}\}", lambda m: reemplazos[m.group(1)], plantilla)
    return pagina


def archivo_unico(pagina, carpeta_img):
    datos = {f.name: "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode()
             for f in carpeta_img.glob("*.jpg")}
    out = re.sub(r'img/([A-Za-z0-9_.-]+\.jpg)', lambda m: datos.get(m.group(1), m.group(0)), pagina)
    # las fotos de antes y después las arma el script: les paso un mapa
    out = out.replace("var CONFIG=", "var IMGS_UNICO=" + json.dumps(datos) + ";\nvar CONFIG=", 1)
    out = out.replace("(function(){\n  var $=", "CONFIG.imgs=IMGS_UNICO;\n(function(){\n  var $=", 1)
    return out


# ---------- Capturas ----------
def servidor():
    manejador = partial(type("Silencioso", (SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=str(BASE))
    srv = ThreadingHTTPServer(("127.0.0.1", PUERTO), manejador)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def captura(destino, slug, modo, sec=None, y=0):
    tam = "520,880" if modo == "tel" else "1366,860"
    url = f"http://127.0.0.1:{PUERTO}/captura.html?pag={slug}&modo={modo}" + (f"&sec={sec}" if sec else "") + (f"&y={y}" if y else "")
    perfil = Path(os.environ.get("TEMP", ".")) / "fabrica-edge"
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    f"--user-data-dir={perfil}", "--virtual-time-budget=6000", "--force-device-scale-factor=2",
                    f"--window-size={tam}", f"--screenshot={destino}", url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)


def main():
    slug = sys.argv[1]
    carpeta = BASE / slug
    d = json.loads((carpeta / "datos.json").read_text(encoding="utf-8"))
    pagina = armar(d)
    (carpeta / "index.html").write_text(pagina, encoding="utf-8")
    unico = archivo_unico(pagina, carpeta / "img")

    salida = DESCARGAS / d.get("carpeta", d["nombre"])
    (salida / "compu (por si la piden)").mkdir(parents=True, exist_ok=True)
    nombre_archivo = re.sub(r"[^A-Za-z0-9]+", "", d["nombre"]) or slug
    (salida / f"pagina-completa-{nombre_archivo}.html").write_text(unico, encoding="utf-8")
    if d.get("mensaje"):
        (salida / "mensaje.txt").write_text(d["mensaje"], encoding="utf-8")

    tercera = "antes-despues" if d.get("antes_despues") else ("trabajos" if d.get("galeria") else ("nosotros" if d.get("sobre") else "visitanos"))
    tomas = [("1-inicio.png", "tel", None, 0), ("2-servicios.png", "tel", "servicios", 0),
             (f"3-{tercera}.png", "tel", tercera, 0), ("4-turno.png", "tel", "reservar", 0),
             ("compu (por si la piden)/compu.png", "compu", None, 0)]
    srv = servidor()
    try:
        for archivo, modo, sec, y in tomas:
            captura(str(salida / archivo), slug, modo, sec, y)
    finally:
        srv.shutdown()
    print("Listo:", salida)
    for f in sorted(salida.rglob("*")):
        if f.is_file():
            print("  ", f.relative_to(salida), f"{f.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
