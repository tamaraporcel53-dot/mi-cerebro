# Uso (desde paginas-web): python marca/armar_carrusel.py
import sys, os, subprocess
from pathlib import Path
B = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(B / 'fabrica'))
import generar as g
out = Path.home() / 'Downloads/posteos-tamy/carrusel-lunes-30'
out.mkdir(parents=True, exist_ok=True)
sv = g.servidor()
for n in range(1, 8):
    subprocess.run([g.EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
                    '--user-data-dir=' + str(Path(os.environ['TEMP']) / 'fabrica-edge'), '--virtual-time-budget=7000',
                    '--window-size=1080,1350', f'--screenshot={out / f"{n}.png"}', f'http://127.0.0.1:{g.PUERTO}/marca/carrusel.html?n={n}'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
sv.shutdown()
