# Pone pantalla-tu-negocio.png (1440x820) en la pantalla verde de foto-compu-tamy.png
import numpy as np
from PIL import Image,ImageFilter
im=Image.open('foto-compu-tamy.png').convert('RGB');k=1080/im.width
im=im.resize((1080,round(im.height*k)),Image.LANCZOS)
sc=Image.open('pantalla-tu-negocio.png').convert('RGB');w,h=sc.size
dst=[(151*k,629*k),(627*k,628*k),(632.5*k,909*k),(144.5*k,909*k)];src=[(0,0),(w,0),(w,h),(0,h)]
A=[];B=[]
for (x,y),(u,v) in zip(dst,src):
    A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
c=np.linalg.solve(np.array(A),np.array(B))
lay=sc.filter(ImageFilter.GaussianBlur(.8)).transform(im.size,Image.PERSPECTIVE,c,Image.BICUBIC)
a=np.asarray(im).astype(float); mx=np.maximum(a[...,0],a[...,2])
m=np.clip((a[...,1]-mx)/110,0,1)[...,None]
g=a.copy(); g[...,1]=np.minimum(a[...,1],mx)
out=g*(1-m)+np.asarray(lay).astype(float)*np.array([.965,.955,.94])*m
Image.fromarray(out.clip(0,255).astype('uint8')).save('foto-compu-tamy-pagina.jpg',quality=95)
s=open('historia-27.html',encoding='utf-8').read()
s=s.replace('foto-historia-27.jpg','foto-compu-tamy-pagina.jpg').replace('</style>','.top{top:180px}.box{top:240px}</style>')
open('historia-29.html','w',encoding='utf-8').write(s)
