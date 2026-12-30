# Capturas en celu/compu + archivo único de la muestra de The One Color. Uso: python -I theonecolor/armar.py
import base64,json,os,re,subprocess,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
B=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(B/'fabrica'));import generar as g
D=B/'theonecolor';s=(D/'index.html').read_text(encoding='utf-8');out=g.DESCARGAS/'The One Color Tendencias';out.mkdir(parents=True,exist_ok=True)
b=lambda f,t:f'data:{t};base64,'+base64.b64encode((D/'img'/f).read_bytes()).decode()
v={p.stem:b(p.name,'video/mp4') for p in (D/'img').glob('*.mp4')}
u=s;im={p.stem:b(p.name,'image/jpeg') for p in (D/'img').glob('*-[ad].jpg')}|{n:b(n+'.jpg','image/jpeg') for n in('beige','chocolate','negro')}
u=re.sub(r'src="img/([\w-]+)\.mp4"',lambda m:f'data-src="{m[1]}"',u)
u=re.sub(r'img/([\w-]+\.jpg)',lambda m:b(m[1],'image/jpeg'),u)
u=u.replace('<script>\n(function(){','<script>window.IMGS='+json.dumps(im)+';window.VIDS='+json.dumps(v)+';document.querySelectorAll("video[data-src]").forEach(function(x){x.src=VIDS[x.dataset.src];x.play().catch(function(){})});</script><script>\n(function(){',1)
(out/'PAGINA DE MUESTRA - The One Color.html').write_text(u,encoding='utf-8')
def cap(t):
    i,(f,m,sec)=t;url=f'http://127.0.0.1:{g.PUERTO}/captura.html?pag=theonecolor&fondo=EBDADF&modo={m}'+(f'&sec={sec}' if sec else '')
    subprocess.run([g.EDGE,'--headless','--disable-gpu','--hide-scrollbars','--no-first-run',f"--user-data-dir={os.environ['TEMP']}/one-{i}",'--virtual-time-budget=5000','--force-device-scale-factor=2','--window-size='+('520,880' if m=='tel' else '1366,860'),f"--screenshot={out/(f+'.png')}",url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
sv=g.servidor()
L=[('1-inicio','tel',None),('2-servicios','tel','servicios'),('3-elegi-tu-tono','tel','tono'),('4-videos','tel','videos'),('5-contame-de-tu-pelo','tel','turno'),('compu','compu',None)]
with ThreadPoolExecutor(1) as ex:list(ex.map(cap,enumerate(L)))
sv.shutdown()
for f in sorted(out.iterdir()):print(f.name,f.stat().st_size//1024,'KB')
