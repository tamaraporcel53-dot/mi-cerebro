"""Baja las fotos de un Instagram y arma una hoja para elegirlas.

Uso:  python -I fabrica/descargar.py <slug> <archivo_urls.txt>
      El archivo tiene una línea por foto: "<nombre> <url>" (perfil, p11, v12...), tal como lo devuelve
      el script del navegador que figura en fabrica/LEEME.md.

Deja las fotos en paginas-web/<slug>/img/ y la hoja en %TEMP%/hoja-<slug>.png (fotos con su nombre encima).
Las que vienen vacías o rotas se borran solas.
"""
import os, subprocess, sys, urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def main():
    slug, lista = sys.argv[1], Path(sys.argv[2])
    destino = BASE / slug / "img"
    destino.mkdir(parents=True, exist_ok=True)
    bajadas = []
    for linea in lista.read_text(encoding="utf-8").splitlines():
        if not linea.strip():
            continue
        nombre, url = linea.split(None, 1)
        archivo = destino / f"{nombre}.jpg"
        pedido = urllib.request.Request(url.strip(), headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(pedido, timeout=30) as r:
                datos = r.read()
        except Exception as err:
            print("No se pudo bajar", nombre, err)
            continue
        # una foto real pesa más de unos KB y empieza como JPEG
        if len(datos) < 3000 or not datos.startswith(b"\xff\xd8"):
            print("Descartada (vacía o rota):", nombre)
            continue
        archivo.write_bytes(datos)
        bajadas.append(archivo.name)
    print(f"Bajadas {len(bajadas)} fotos en {destino}")

    filas = "".join(f'<div><img src="img/{n}"><b>{n[:-4]}</b></div>' for n in sorted(bajadas))
    hoja = BASE / slug / "hoja.html"
    hoja.write_text('<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{margin:0;background:#fff;display:grid;'
                    'grid-template-columns:repeat(5,1fr);gap:6px;padding:6px;font:16px sans-serif}div{position:relative}'
                    'img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}b{position:absolute;top:4px;left:4px;'
                    f'background:#000;color:#fff;padding:2px 6px}}</style></head><body>{filas}</body></html>', encoding="utf-8")
    salida = Path(os.environ.get("TEMP", ".")) / f"hoja-{slug}.png"
    perfil = Path(os.environ.get("TEMP", ".")) / "fabrica-edge"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    f"--user-data-dir={perfil}", "--virtual-time-budget=3000", "--window-size=1400,1100",
                    f"--screenshot={salida}", hoja.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    hoja.unlink()
    print("Hoja para elegir:", salida)


if __name__ == "__main__":
    main()
