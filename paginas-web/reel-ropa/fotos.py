import numpy as np,cv2
P='C:/Users/Tamara/Documents/mi-cerebro/paginas-web/reel-ropa/'
a=cv2.imread('img/4.png');b=cv2.imread('img/6.png')
g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),2)
s=.25;A=cv2.resize(g(a),None,fx=s,fy=s);B=cv2.resize(g(b),None,fx=s,fy=s);M=np.eye(2,3,dtype=np.float32);mk=np.full(A.shape,255,np.uint8);mk[150:,110:270]=0
cc,M=cv2.findTransformECC(A,B,M,cv2.MOTION_AFFINE,(3,200,1e-6),mk,5);M[:,2]/=s;print(cc,M)
b=cv2.warpAffine(b,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
for n,i in(('dia',a),('noche',b)):cv2.imwrite(P+n+'.jpg',cv2.resize(np.vstack([cv2.resize(i[:520],(i.shape[1],660),interpolation=cv2.INTER_CUBIC),i[520:]]),(1296,2413),interpolation=cv2.INTER_AREA),[1,94])
f=cv2.imread('img/5.png');f=cv2.resize(f,(1188,2112),interpolation=cv2.INTER_AREA).astype(np.float32);f=f*.62+255*.38*np.array([.985,.985,1.]);cv2.imwrite(P+'saten.jpg',np.clip(f,0,255).astype(np.uint8),[1,94])
cv2.imwrite('v7.jpg',np.hstack([cv2.resize(i,(700,1240)) for i in(a,b)]))
