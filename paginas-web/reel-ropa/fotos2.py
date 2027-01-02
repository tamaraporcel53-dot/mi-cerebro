import numpy as np,cv2
P='C:/Users/Tamara/Documents/mi-cerebro/paginas-web/reel-ropa/'
a=cv2.imread('img/4.png');b=cv2.imread('img/7.png');h=cv2.imread('img/8.png');print(h.shape)
g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),2)
s=.25;A=cv2.resize(g(a),None,fx=s,fy=s);B=cv2.resize(g(b),None,fx=s,fy=s);M=np.eye(2,3,dtype=np.float32);mk=np.full(A.shape,255,np.uint8);mk[150:,110:270]=0
cc,M=cv2.findTransformECC(A,B,M,cv2.MOTION_AFFINE,(3,200,1e-6),mk,5);M[:,2]/=s;print(cc)
b=cv2.warpAffine(b,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(P+'salir.jpg',cv2.resize(np.vstack([cv2.resize(b[:520],(b.shape[1],660),interpolation=cv2.INTER_CUBIC),b[520:]]),(1296,2413),interpolation=cv2.INTER_AREA),[1,94])
cv2.imwrite(P+'giro.jpg',cv2.resize(np.vstack([cv2.resize(h[:500],(h.shape[1],680),interpolation=cv2.INTER_CUBIC),h[500:]]),(1296,2447),interpolation=cv2.INTER_AREA),[1,94])
# detalles: (archivo, centro x, centro y, ancho)
d6=cv2.imread('img/6.png')
def det(n,im,cx,cy,w):
    H=int(w*16/9);x=int(np.clip(cx-w/2,0,im.shape[1]-w));y=int(np.clip(cy-H/2,0,im.shape[0]-H));c=cv2.resize(im[y:y+H,x:x+w],(1188,2112),interpolation=cv2.INTER_LANCZOS4);c=cv2.addWeighted(c,1.45,cv2.GaussianBlur(c,(0,0),3),-.45,0);cv2.imwrite(P+n+'.jpg',c,[1,93]);return cv2.resize(c,(450,800))
L=[cv2.resize(h,(450,800)),det('d1',b,690,1250,360),det('d2',d6,690,1010,520),det('d3',cv2.imread(P+'chaleco.png')[...,:3],560,1120,560),det('d4',d6,900,1290,400)]
cv2.imwrite('v9.jpg',np.hstack(L))
