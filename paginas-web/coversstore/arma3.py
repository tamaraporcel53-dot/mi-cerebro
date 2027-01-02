import sys,cv2,numpy as np
P=sys.argv[1]
l=cv2.imread(P+'/logo-rosa.png',-1);n,lab,st,_=cv2.connectedComponentsWithStats((l[...,3]>60).astype(np.uint8))
ids=sorted([i for i in range(1,n) if st[i][4]>10000],key=lambda i:st[i][0]);sm=[i for i in range(1,n) if 1000<st[i][4]<10000]
k=np.ones((7,7),np.uint8)
for j,g in enumerate([[i] for i in ids]+[sm]):
    m=cv2.dilate(np.isin(lab,g).astype(np.uint8),k);o=l.copy();o[...,3]=o[...,3]*m;cv2.imwrite(f'{P}/lg{j}.png',o)
s=open(P+'/reel-letras.html',encoding='utf8').read();css=s[:s.index('</style>')]
L=lambda x,y,r=68:f'<circle cx="{x}" cy="{y}" r="{r}" fill="#CFC3C9"/><circle cx="{x}" cy="{y}" r="{r-8}" fill="#17131A"/><circle cx="{x}" cy="{y}" r="{r-26}" fill="url(#ln)"/><circle cx="{x-16}" cy="{y-18}" r="9" fill="#fff" opacity=".55"/>'
f=lambda x,y,r=24,c="#FFF6E2":f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#CDBFC6" stroke-width="3"/>'
cam={'pro':'<rect x="60" y="42" width="402" height="408" rx="104" fill="#E9DFE4" stroke="#CDBFC6" stroke-width="3"/>'+L(172,158)+L(172,334)+L(334,246)+f(352,122,22)+f(352,372,20,'#2A232B'),
'max':'<rect x="44" y="50" width="652" height="392" rx="104" fill="#E9DFE4" stroke="#CDBFC6" stroke-width="3"/>'+L(176,160)+L(176,334)+L(330,247)+f(590,150)+f(590,345,22,'#2A232B'),
'dos':'<rect x="58" y="76" width="184" height="356" rx="92" fill="#E9DFE4" stroke="#CDBFC6" stroke-width="3"/>'+L(150,168,70)+L(150,340,70)+f(302,247,25)}
def ph(c):return f'<svg class="tel" viewBox="0 0 740 1470" width="740" height="1470"><defs><linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFBFC"/><stop offset=".55" stop-color="#EFE5EA"/><stop offset="1" stop-color="#D9CAD2"/></linearGradient><radialGradient id="ln"><stop offset="0" stop-color="#4A4F8A"/><stop offset=".6" stop-color="#241F3A"/><stop offset="1" stop-color="#0C0A12"/></radialGradient></defs><rect x="38" y="34" width="664" height="1402" rx="104" fill="#BDAEB6"/><rect x="44" y="40" width="652" height="1390" rx="99" fill="url(#bd)"/>{cam[c]}</svg>'.replace('"bd"','"bd'+c+'"').replace('#bd)','#bd'+c+')').replace('"ln"','"ln'+c+'"').replace('#ln)','#ln'+c+')')
fu=lambda k:f'<div class="fu" id="f_{k}"><img src="p_{k}.png"><div class="br" style="-webkit-mask:url(p_{k}.png) 0 0/100% 100%;mask:url(p_{k}.png) 0 0/100% 100%"></div></div>'
css=css.replace('#hz{','.h{z-index:5}.dev{position:absolute;left:170px;top:445px;width:740px;height:1470px}.tel{position:absolute;inset:0;filter:drop-shadow(0 40px 45px rgba(40,2,18,.4))}.fu,.br{position:absolute;inset:0}.fu img{width:740px;height:1470px}#ab{position:absolute;left:110px;top:640px;width:860px;height:1035px}#ab img{width:860px;height:1035px}#lp{position:absolute;left:230px;top:610px;width:620px;height:355px}#lp div{position:absolute;inset:0}#lp b{position:absolute;inset:0;background:#B57A90}\n#hz{')
pcs=''.join(f'<div class="pc" style="filter:drop-shadow(0 -1.5px 0 rgba(255,240,245,.55)) drop-shadow(0 3px 2px rgba(20,0,8,.75))"><b style="-webkit-mask:url(lg{i}.png) 0 0/100% 100%;mask:url(lg{i}.png) 0 0/100% 100%"></b></div>' for i in range(7))
h=lambda a,b,st='top:190px':f'<div class="h" style="{st}"><span>{a}</span><br><span><i>{b}</i></span></div>'
body=f'''</style>
<div class="s v" id="s1"><div class="h" style="top:740px;font-size:150px"><span>Tu iPhone</span><br><span>también</span><br><span><i>se viste</i></span></div></div>
<div class="s r" id="s2">{h('Un día,','estrellas')}<div class="dev" id="d1">{ph('pro')}{fu('estrella')}</div></div>
<div class="s v" id="s3">{h('Otro día,','moños')}<div class="dev" id="d2">{ph('max')}{fu('mono')}</div></div>
<div class="s r" id="s4">{h('Y otro día,','lo que quieras')}<div class="dev" id="d3">{ph('dos')}{fu('perro')}{fu('rosa')}{fu('cool')}</div></div>
<div class="s v" id="s5"><div class="ar"></div>{h('El outfit que tu','iPhone necesita','top:230px')}<div id="ab">{''.join(f'<img id="a{i}" src="p_ab{i}.png">' for i in range(5))}</div></div>
<div class="s" id="s6"><div id="hz"></div><div id="lp">{pcs}</div><div id="lw"><div id="lg2"><div class="mk" id="g2"></div></div><div id="lr"><div class="mk" id="lb"></div></div><div class="mk" id="g1"></div></div><div class="h" style="top:1030px;font-size:76px"><span><i>Elegí el tuyo</i></span><br><span>en la tienda online</span><br><span class="j" style="margin-top:34px">Envíos a todo el país</span></div></div>
'''
js='''<script>
const $=i=>document.getElementById(i),c=(x)=>Math.min(1,Math.max(0,x)),eo=x=>1-Math.pow(1-c(x),4),io=x=>{x=c(x);return x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2};
const B=n=>.44+.46875*n,T=[0,B(4),B(9),B(14),B(23),B(32)],L=[];window.EV=[];
T.forEach((a,i)=>{let t=a+[.2,.1,.1,.1,.1,1.95][i];document.querySelectorAll('#s'+(i+1)+' .h > span').forEach(sp=>{const box=sp.querySelector('i')||sp,tx=box.textContent;box.textContent='';const st=sp.classList.contains('j')?.014:.034;
 [...tx].forEach(ch=>{const b=document.createElement('b');b.textContent=ch;box.append(b);L.push([b,t]);if(ch.trim())t+=st});t+=.07})});
// funda, equipo, momento del encastre, salida, dirección
const F=[['estrella','d1',B(7),99,1],['mono','d2',B(12),99,-1],['perro','d3',B(17),B(19)-.62,1],['rosa','d3',B(19),B(21)-.62,-1],['cool','d3',B(21),99,1]],A=[3,4,0,1,2].map((k,n)=>[k,B(25+n)]);
F.forEach(f=>EV.push(['clic',f[2]]));A.forEach(f=>EV.push(['clic2',f[1]]));EV.push(['luz',T[5]+1.25]);
const alt=(t,z,D)=>{const q=c((t-z+D)/D);return q<.68?1-.84*(1-Math.pow(1-q/.68,3)):.16*(1-Math.pow((q-.68)/.32,3))},reb=u=>u>0?Math.exp(-8*u)*Math.sin(26*u):0;
window.seek=t=>{T.forEach((a,i)=>{const s=$('s'+(i+1)),k=i?io((t-a+.35)/.7):1;s.style.visibility=k>0&&t<(T[i+1]??99)+.4?'visible':'hidden';s.style.clipPath=`inset(${(1-k)*100}% 0 0 0)`;s.style.display=s.style.visibility=='visible'?'':'none'});
['d1','d2','d3'].forEach((d,i)=>{const l=t-T[i+1],p=eo((l+.3)/1),r=F.filter(f=>f[1]==d).reduce((s,f)=>s+reb(t-f[2]),0);$(d).style.transform=`translateY(${(1-p)*900}px) rotate(${(i%2?4:-4)*(1-.18*Math.max(0,l))}deg) scale(${.775-.022*r})`});
F.forEach(([k,d,z,out,g])=>{const e=$('f_'+k),h=alt(t,z,.95),u=t-z,o=io((t-out)/.5);e.style.display=t<z-.95||o>=1?'none':'';
e.style.opacity=c((t-z+.95)/.12);
e.style.transform=`translate(${g*260*h-g*1300*o}px,${-120*h-60*o}px) perspective(2200px) scale(${1+.24*h+.1*o}) rotateX(${-34*h}deg) rotateY(${g*30*h-g*26*o}deg) rotate(${g*9*h-g*12*o}deg)`;
const H=Math.max(h,o);e.firstChild.style.filter=`drop-shadow(${-g*40*H}px ${6+110*H}px ${8+55*H}px rgba(40,2,18,${.42-.14*H}))`;
const x=-30+165*io((u-.02)/.85),on=u>0&&u<.95?.62:0;e.lastChild.style.background=`linear-gradient(112deg,transparent ${x-13}%,rgba(255,255,255,${on}) ${x}%,transparent ${x+13}%)`});
$('ab').style.transform=`scale(${.985+.012*Math.max(0,t-T[4])})`;
const V=[[-.5,.9,18,42],[.1,1,51,31],[.5,.9,83,40],[-.2,-1,33,72],[.3,-1,64,62]];
A.forEach(([k,z])=>{const e=$('a'+k),f=k>2,h=alt(t,z,f?.62:.55),[dx,dy,ox,oy]=V[k],r=reb(t-z);e.style.display=t<z-(f?.62:.55)?'none':'';e.style.opacity=f?c((t-z+.62)/.16):1;e.style.transformOrigin=`${ox}% ${oy}%`;
e.style.transform=f?`translate(${160*dx*h}px,${-230*h}px) scale(${1+.3*h-.02*r}) rotate(${(k==3?-9:9)*h}deg)`:`translate(${75*h}px,${360*h}px) scale(${1-.06*h-.012*r})`;e.style.filter=`drop-shadow(0 ${14+(f?70*h:0)}px ${16+(f?40*h:0)}px rgba(40,2,18,.38))`;});
for(const [b,a] of L){const p=eo((t-a)/.5);b.style.opacity=p;b.style.transform=`translateY(${(1-p)*34}px)`;b.style.filter=p<1&&p>0?`blur(${(1-p)*9}px)`:'none'}
const u=t-T[5],w=u-1.2,sw=io(w/1.6),x=-35+170*sw,on=c(w/.25)*c((1.9-w)/.4),post=eo((w-1)/1),z=1+.006*Math.max(0,u-1);
document.querySelectorAll('.pc').forEach((e,n)=>{if(n<6){const p=eo((u-.05-n*.085)/.75);e.style.opacity=p;e.style.transform=`translateY(${(1-p)*90}px) scale(${1+.25*(1-p)})`}else{const p=io((u-.5)/.7);e.style.clipPath=`inset(-5% ${100-(22+80*p)}% -5% 0)`;e.style.opacity=c((u-.5)/.1)}});
$('lp').style.display=w<0?'':'none';$('lw').style.display=w>=0?'':'none';$('lp').style.transform=$('lw').style.transform=`scale(${z})`;
$('lb').style.background=`linear-gradient(100deg,#FBE4EB ${x-14}%,#FFFFFF ${x}%,#B57A90 ${x+22}%)`;
$('g1').style.background=`linear-gradient(100deg,transparent ${x-9}%,rgba(255,255,255,${on}) ${x}%,transparent ${x+9}%)`;
$('g2').style.background=`linear-gradient(100deg,rgba(255,196,214,${.45*post}) ${x-30}%,rgba(255,226,236,${on}) ${x}%,transparent ${x+18}%)`;
$('hz').style.opacity=on;$('hz').style.transform=`translateX(${230+6.2*x-260}px)`}
seek(0)</script></html>'''
open(P+'/reel-encastre.html','w',encoding='utf8').write(css+body+js)
open('rec3.mjs','w').write(open('rec2.mjs').read().replace('18.4*F','19.7*F'))
