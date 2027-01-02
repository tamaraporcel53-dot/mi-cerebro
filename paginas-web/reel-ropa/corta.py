import numpy as np,cv2,json
P='C:/Users/Tamara/Documents/mi-cerebro/paginas-web/reel-ropa/'
def key(f):
    a=cv2.imread(f).astype(np.float32);bg=np.median(np.concatenate([a[:60].reshape(-1,3),a[-60:].reshape(-1,3)]),0)
    k=a[...,1]-np.maximum(a[...,0],a[...,2]);kb=bg[1]-max(bg[0],bg[2]);al=1-np.clip((k-10)/(kb*.86-10),0,1)
    al=np.clip((al-.06)/.9,0,1);m=al[...,None];c=np.where(m>.02,(a-(1-m)*bg)/np.maximum(m,.02),a);c=np.clip(c,0,255)
    lim=(c[...,0]+c[...,2])/2+.5;c[...,1]=np.minimum(c[...,1],lim);return c,al
inf={}
def sale(n,c,al,x0=0,x1=None,hueco=True):
    c=c[:,x0:x1].copy();al=al[:,x0:x1].copy();l,lab,st,_=cv2.connectedComponentsWithStats((al>.25).astype(np.uint8))
    keep=np.isin(lab,[i for i in range(1,l) if st[i][4]>1500]).astype(np.uint8);al*=cv2.dilate(keep,np.ones((5,5),np.uint8))
    y,x=np.where(al>.1);y0,y1,xa,xb=y.min(),y.max()+1,x.min(),x.max()+1;o=np.dstack([c,al*255])[y0:y1,xa:xb].astype(np.uint8)
    top=np.where(al[y0:y0+14]>.5);inf[n]={'w':int(xb-xa),'h':int(y1-y0),'gx':float(top[1].mean()-xa)};cv2.imwrite(P+n+'.png',o)
c,a=key('img/1.png');sale('chaleco',c,a)
c,a=key('img/2.png');sale('pantalon',c,a,0,850);sale('vestido',c,a,850,1500);sale('lentejuelas',c,a,1500)
c,a=key('img/3.png');sale('camisola',c,a,0,810);sale('cartera',c,a,830,1500);sale('sandalias',c,a,1550)
json.dump(inf,open('inf.json','w'));print(inf)
L=[]
for n in inf:
    i=cv2.imread(P+n+'.png',-1).astype(np.float32);s=560/max(i.shape[:2]);i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);b=np.full((580,440,3),(226,222,236),np.float32)
    h,w=i.shape[:2];w=min(w,440);m=i[:,:w,3:]/255;b[10:10+h,:w]=i[:,:w,:3]*m+b[10:10+h,:w]*(1-m);L.append(b)
cv2.imwrite('v4.jpg',np.hstack(L))
