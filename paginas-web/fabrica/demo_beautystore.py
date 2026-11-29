# Arma BeautyStore-demo-sin-internet.html: fotos, letras y planilla guardadas adentro.
import re,base64,json,urllib.request,html
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
b64=lambda b:base64.b64encode(b).decode()
s=open('beautystore/index.html',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
u=re.search(r'PLANILLA="([^"]+)"',s).group(1)
datos=get(u).decode('utf-8'); assert datos.startswith('nombre,')
r(u,'demo')
i=s.index('    fetch(PLANILLA'); j=s.index('.then(function(t){',i)
s=s[:i]+'    Promise.resolve('+json.dumps(datos,ensure_ascii=False)+')'+s[j:]
# letras
for tag in re.findall(r'<link[^>]+fonts\.[^>]+>',s):
    h=html.unescape(re.search(r'href="([^"]+)"',tag).group(1))
    css=''
    if 'css' in h:
        css=get(h).decode()
        css=''.join(b for n,b in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})',css,re.S) if n=='latin')
        css='<style>'+re.sub(r'url\((https[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+b64(get(m.group(1)))+')',css)+'</style>'
    s=s.replace(tag,css)
# fotos: las del HTML y las que arma el script
fotos={n:'data:image/jpeg;base64,'+b64(open('beautystore/img/'+n,'rb').read()) for n in set(re.findall(r'img/([\w-]+\.jpg)',s+' '+' '.join('img/'+x for x in re.findall(r'[\w-]+\.jpg',datos))))}
r('return f?"img/"+f:"img/perfil.jpg";','return FOTOS[f]||FOTOS["perfil.jpg"];')
r('this.src="img/perfil.jpg"','this.src=FOTOS["perfil.jpg"]')
s=re.sub(r'img/([\w-]+\.jpg)',lambda m:fotos[m.group(1)],s)
r('  var CAT={},','  var FOTOS='+json.dumps(fotos)+';\n  var CAT={},')
# WhatsApp no abre sin internet: muestra el mensaje ahi mismo
r('  pintar();\n\n  /* Tarjeta de puntos */','''  $("#enviar").addEventListener("click",function(e){if(e.defaultPrevented)return;e.preventDefault();var m=$("#demo-msg");m.textContent="ASÍ LES LLEGA POR WHATSAPP:"+String.fromCharCode(10,10)+decodeURIComponent(this.href.split("text=")[1]);m.hidden=false;m.scrollIntoView()});
  pintar();

  /* Tarjeta de puntos */''')
r('<p class="nota-p">','<pre id="demo-msg" hidden style="white-space:pre-wrap;font:15px/1.5 sans-serif;background:#E4F7DA;color:#111;border-radius:12px;padding:16px;margin-top:16px"></pre><p class="nota-p">')
s=re.sub(r'(<div class="propuesta">).*?</div>',r'\1<b>MUESTRA</b> · Los precios son de ejemplo</div>',s,count=1)
open('BeautyStore-demo-sin-internet.html','w',encoding='utf-8').write(s)
print(len(s),sorted(fotos)); 
print('externos:',set(re.findall(r'(?:src|href)="(https?://[^"]{0,60})|url\((https?[^)]{0,60})',s)), 'img/ sueltos:',len(re.findall(r'["\'(]img/\w',s)))
