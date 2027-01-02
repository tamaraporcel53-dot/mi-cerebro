import json
P='C:/Users/Tamara/Documents/mi-cerebro/paginas-web/reel-ropa/'
I=json.load(open('inf.json'))
# nombre, ancho en pantalla, x del gancho, encastre (pulso), salida (pulso), z
G=[('chaleco',455,268,6,11,3),('pantalon',455,806,7,11,1),('cartera',250,538,8,11,4),('vestido',520,540,13,15,2),('lentejuelas',690,540,15,17,2),('camisola',670,540,17,99,2)]
g=''.join(f'<div class="pr" id="g{i}" style="width:{w}px;height:{w*I[n]["h"]/I[n]["w"]:.0f}px;left:{x-w*I[n]["gx"]/I[n]["w"]:.1f}px;transform-origin:{w*I[n]["gx"]/I[n]["w"]:.1f}px 7px;z-index:{z}"><img src="{n}.png"></div>' for i,(n,w,x,_,_,z) in enumerate(G))
h=f'''<!DOCTYPE html><html lang="es"><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Italiana&family=Jost:wght@300;400&display=block">
<style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#EFECEC;color:#5A4E4C}}
.s{{position:absolute;inset:0;overflow:hidden}}.bg{{position:absolute;left:-54px;top:-96px;width:1188px;height:2112px;background:url(saten.jpg) 50%/cover}}
.t{{position:absolute;left:0;right:0;text-align:center;font:400 128px/1.02 "Cormorant Garamond";letter-spacing:-.012em;z-index:9;white-space:nowrap}}.t i{{font-size:1.1em}}.t b{{display:inline-block;font-weight:inherit;white-space:pre}}
#ra{{position:absolute;left:-20px;right:-20px;top:470px;height:15px;border-radius:9px;background:linear-gradient(#F9F8F8 0,#fff 18%,#BDB7B8 52%,#8F8889 78%,#C9C4C5 100%);box-shadow:0 16px 22px rgba(90,78,76,.2);transform-origin:0 50%}}
.pr{{position:absolute;top:464px}}.pr img{{width:100%;height:100%;display:block}}
.ph{{position:absolute;left:0;top:0;width:1080px;height:2011px}}.ph img{{position:absolute;inset:0;width:100%;height:100%}}
#luz{{position:absolute;top:0;bottom:0;width:260px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.92) 50%,transparent)}}
#ve{{position:absolute;inset:0;background:linear-gradient(rgba(250,248,247,.72),rgba(250,248,247,.5) 17%,transparent 26%)}}
#lo{{position:absolute;left:0;right:0;top:770px;text-align:center;font:400 232px/1 Italiana;letter-spacing:.05em;padding-left:.05em}}#lo b{{display:inline-block;font-weight:400;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 -1.5px 0 rgba(255,255,255,.95)) drop-shadow(0 5px 5px rgba(80,66,64,.38));padding:0 .01em}}
#hz{{position:absolute;top:480px;width:760px;height:800px;background:radial-gradient(closest-side,rgba(255,255,255,.85),rgba(255,255,255,.5) 35%,rgba(255,255,255,.14) 70%,transparent)}}#os{{position:absolute;inset:0;background:radial-gradient(900px 1000px at 50% 46%,rgba(184,174,174,.42),rgba(200,191,191,.3))}}
.j{{position:absolute;left:0;right:0;text-align:center;font:400 40px/1.4 Jost;letter-spacing:.22em;z-index:9}}</style>
<div class="s" id="s0"><div class="bg" id="b0"></div><div id="ra"></div>{g}
<div class="t" id="t0" style="top:740px;font-size:164px"><span>¿Qué me</span><br><span><i>pongo hoy?</i></span></div>
<div class="t" id="t1" style="top:215px"><span>Para el <i>día</i></span></div><div class="t" id="t2" style="top:215px"><span>Para la <i>noche</i></span></div></div>
<div class="s" id="s1"><div class="ph" id="ph"><img src="dia.jpg"><img src="noche.jpg" id="no"></div><div id="ve"></div><div id="luz"></div><div class="t" id="t3" style="top:190px;font-size:116px"><span>Un solo local,</span><br><span><i>todos tus looks</i></span></div></div>
<div class="s" id="s2"><div class="bg" id="b2"></div><div id="os"></div><div id="hz"></div><div id="lo">{''.join(f'<b>{c}</b>' for c in 'NÁCAR')}</div><div class="j" id="t4" style="top:1030px"><span>INDUMENTARIA</span></div><div class="j" id="t5" style="top:1690px;font-size:27px;letter-spacing:.08em"><span>Marca inventada, de ejemplo</span></div></div>
<div class="s" id="s3"><div class="bg" id="b3"></div><div class="t" id="t6" style="top:600px;font-size:142px"><span>¿Y si fuera</span><br><span><i>tu negocio?</i></span></div><div class="j" id="t7" style="top:1010px;font-size:46px;letter-spacing:.02em"><span>Hago historias, publicaciones y videos</span><br><span>para tu Instagram, todos los meses</span></div><div class="j" id="t8" style="top:1230px;font-size:46px;letter-spacing:.02em"><span>Escribime VIDEO por mensaje</span><br><span>@tamara.porcell</span></div></div>
<script>
const $=i=>document.getElementById(i),c=x=>Math.min(1,Math.max(0,x)),eo=x=>1-Math.pow(1-c(x),4),io=x=>{{x=c(x);return x<.5?4*x**3:1-Math.pow(-2*x+2,3)/2}},B=n=>.46+.48*n,G={json.dumps(G)};
const TX=[[0,.25,B(4)-.15,.04],[1,B(4)+.35,B(11)-.25,.035],[2,B(11)+.15,B(19),.035],[3,B(19)+.1,99,.03],[4,B(27)+1.35,99,.035],[5,B(27)+1.9,99,.012],[6,B(35)+.1,99,.035],[7,B(35)+.95,99,.012],[8,B(35)+1.9,99,.014]],L=[];
TX.forEach(([k,a,f,st])=>{{let t=a;const w=n=>[...n.childNodes].forEach(x=>{{if(x.nodeType==3){{const r=document.createDocumentFragment();[...x.textContent].forEach(ch=>{{const b=document.createElement('b');b.textContent=ch;r.append(b);b.style.cssText='display:inline-block;white-space:pre;font-weight:inherit';L.push([b,t,f]);if(ch.trim())t+=st}});x.replaceWith(r)}}else w(x)}});[...$('t'+k).children].forEach(s=>{{if(s.tagName=='SPAN'){{w(s);t+=.06}}}})}});
window.EV=G.map(g=>['percha',B(g[3])]).concat([22,24,26].map(n=>['brillo',B(n)]),[['luz',B(27)+.95]]);
window.seek=t=>{{const S=[0,B(19),B(27),B(35)];
S.forEach((a,i)=>{{const e=$('s'+i),k=i?io((t-a+.4)/.8):1;e.style.display=k>0&&t<(S[i+1]??99)+.45?'':'none';if(i==1)e.style.clipPath=`inset(0 0 0 ${{(1-k)*100}}%)`;else if(i>1)e.style.opacity=k}});
[['b0',0],['b2',B(27)],['b3',B(35)]].forEach(([b,a])=>$(b).style.transform=`translateX(${{22*Math.sin((t-a)*.45)}}px) scale(${{1.03+.006*(t-a)}})`);
const r=io((t-B(4)+.35)/.95);let dip=0;
G.forEach(([n,w,x,z0,o0,zi],i)=>{{const z=B(z0),o=B(o0),e=$('g'+i),D=.92,q=c((t-z+D)/D),u=t-z,out=o0>90?0:io((t-o+.62+(o0==11?i*.06:0))/.85);e.style.display=t<z-D||out>=1?'none':'';
const dx=(1-(1-Math.pow(1-q,3)))*1150-1350*out,dy=q<.8?-30:-30*(1-Math.pow((q-.8)/.2,2)),v=out>0&&out<1?Math.sin(Math.PI*out):0;
const th=u<0?-19*(1-q):4.1*Math.sin(5.6*u)*Math.exp(-1.25*u);e.style.transform=`translate(${{dx}}px,${{dy}}px) rotate(${{th-13*v}}deg)`;
const l=1-q;e.firstChild.style.filter=`drop-shadow(${{10+18*l}}px ${{26+20*l}}px ${{24+14*l}}px rgba(84,70,68,.3))`;if(u>0)dip+=5*Math.exp(-7*u)*Math.cos(18*u)}});
$('ra').style.transform=`translateY(${{dip}}px) scaleX(${{r}})`;
const C=[22,24,26].map(B);let n=0;C.forEach((a,i)=>{{const k=io((t-a+.2)/.42);if(k>0)n=i%2?1-k:k}});
const j=C.findIndex(a=>t<a+.25),a=C[j<0?2:j],k=io((t-a+.2)/.42),idx=j<0?2:j;$('no').style.clipPath=idx%2?`inset(0 0 0 ${{0+100*k}}%)`:`inset(0 ${{100-100*k}}% 0 0)`;if(t<C[0]-.2)$('no').style.clipPath='inset(0 100% 0 0)';if(idx%2&&k<=0)$('no').style.clipPath='none';if(idx%2&&k>=1)$('no').style.clipPath='inset(0 0 0 100%)';if(!(idx%2)&&k>=1)$('no').style.clipPath='none';if(idx==2&&k<=0)$('no').style.clipPath='inset(0 100% 0 0)';
$('luz').style.transform=`translateX(${{-130+1080*k}}px)`;$('luz').style.opacity=Math.sin(Math.PI*c(k));
const p=t-B(19),pu=C.reduce((s,a)=>s+(t>a?Math.exp(-6*(t-a))*.014:0),0);$('ph').style.transform=`scale(${{1.002+.009*Math.max(0,p)+pu}})`;$('ph').style.transformOrigin='50% 27%';
for(const [b,a,f] of L){{const p=eo((t-a)/.6),o=c((t-f)/.3);b.style.opacity=p*(1-o);b.style.transform=`translateY(${{(1-p)*38-26*o}}px)`;b.style.filter=(p<1&&p>0)||(o>0&&o<1)?`blur(${{(1-p)*9+7*o}}px)`:'none'}}
const U=t-B(27),sw=io((U-.95)/1.5),X=-40+180*sw,on=c((U-.95)/.2)*c((2.5-U)/.3);[...$('lo').children].forEach((b,i)=>{{const p=eo((U-.1-i*.11)/.95),x=(X-i*20)*5;b.style.opacity=p;b.style.transform=`translateY(${{(1-p)*80}}px) scale(${{1+.18*(1-p)}})`;b.style.backgroundImage=`linear-gradient(100deg,#6B5E5C ${{x-90}}%,#8B7F7E ${{x-40}}%,#FFFFFF ${{x}}%,#9C9191 ${{x+45}}%,#8A7E7D ${{x+90}}%)`}});
$('lo').style.transform=`scale(${{1+.007*Math.max(0,U)}})`;$('hz').style.opacity=on*.9;$('hz').style.transform=`translateX(${{-380+11*X}}px)`}};
seek(0)</script></html>'''
open(P+'reel.html','w',encoding='utf8').write(h)
