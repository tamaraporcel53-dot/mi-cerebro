import numpy as np,cv2
from PIL import Image
from warp import warp,C,W,H,M
P='C:/Users/Tamara/Documents/mi-cerebro/paginas-web/coversstore/p_'
def rp(shape,p,r):
    m=np.zeros(shape,np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],255);e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
    b=cv2.copyMakeBorder(m,r+5,r+5,r+5,r+5,cv2.BORDER_CONSTANT);return cv2.dilate(cv2.erode(b,e),e)[r+5:-r-5,r+5:-r-5]
S=(1470,740)
D={'perro':([(13,26),(716,1),(737,1456),(21,1453)],112,[(48,70),(250,70),(252,438),(52,438)],98),
'rosa':([(17,36),(705,11),(726,1438),(30,1450)],115,[(48,55),(212,55),(395,213),(175,438),(48,438)],50),
'lunares':([(15,48),(705,12),(726,1438),(23,1452)],115,[(43,68),(231,68),(412,224),(190,436),(43,436)],50),
'cool':([(21,20),(702,21),(722,1449),(21,1452)],105,[(50,68),(185,68),(421,215),(180,434),(50,434)],50),
'estrella':([(28,14),(717,17),(734,1452),(17,1452)],118,[(82,60),(440,60),(440,430),(82,430)],85),
'mono':([(24,20),(720,20),(721,1448),(24,1448)],118,[(80,79),(660,79),(660,417),(80,417)],75)}
hol={};prev=[]
for k,(o,r,h,rh) in D.items():
    a=warp(k);m=rp(S,o,r);hh=rp(S,h,rh)
    if k=='perro':cv2.circle(hh,(302,247),40,255,-1)
    hol[k]=hh;m[hh>0]=0;m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.2)
    b=cv2.convertScaleAbs(a,alpha=1.1,beta=6);cv2.imwrite(P+k+'.png',np.dstack([b,m]))
    f=(m/255.)[...,None];prev.append((b*f+np.array([110,60,160])*(1-f)).astype(np.uint8))
cv2.imwrite('prev.jpg',cv2.resize(np.hstack(prev),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA))
# abanico en capas
src=open('fin.py').read().split("m=u.copy()")[0];g={};exec(src,g)
Q,h,a=g['Q'],g['h'],g['a'];HH,WW=a.shape[:2]
def back(k):
    q=np.array(C[k][2],np.float32)*2;T=cv2.getPerspectiveTransform(q,np.array([(M,M),(M+W,M),(M+W,M+H),(M,M+H)],np.float32));return cv2.warpPerspective(hol[k],np.linalg.inv(T),(WW,HH))
full=g['u'].copy();full[h>0]=0;y,x=np.where(full>8);b=cv2.convertScaleAbs(a,alpha=1.07,beta=6)
qs=[[(96,246),(326,262),(306,388),(88,374)],[(380,133),(600,160),(583,281),(366,258)],[(634,248),(765,258),(751,382),(618,370)]]
for i in range(5):
    m=Q[i].copy();hh=g['quad'](qs[i],26) if i<3 else back(['rosa','lunares'][i-3]);m[hh>100]=0
    m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.3);L=np.dstack([b,m])[y.min():y.max()+1,x.min():x.max()+1]
    cv2.imwrite(P+f'ab{i}.png',cv2.resize(L,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA))
    yy,xx=np.where(L[...,3]>8);print(i,'centro %',round(100*xx.mean()/L.shape[1]),round(100*yy.mean()/L.shape[0]))
# logo en piezas
l=cv2.imread(P[:-2]+'logo-rosa.png',-1);n,lab,st,_=cv2.connectedComponentsWithStats((l[...,3]>60).astype(np.uint8));print(l.shape,[tuple(s) for s in st[1:] if s[4]>60])
