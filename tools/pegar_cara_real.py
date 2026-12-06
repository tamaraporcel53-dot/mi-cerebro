import cv2, numpy as np, sys
S=sys.argv[1]
src=cv2.imread(S+'/ref4.jpg'); dst=cv2.imread(S+'/selfie-edit.png'); H,W=dst.shape[:2]
M=np.array([[1.851,0.079,-27.512],[-0.079,1.851,42.266]])
m=np.zeros(src.shape[:2],np.float32)
cv2.ellipse(m,(462,445),(150,185),0,0,360,1,-1)   # face only: forehead under bangs to chin, inside the hair
mw=cv2.warpAffine(m,M,(W,H)); mw=cv2.GaussianBlur(mw,(0,0),18)[...,None]
warp=cv2.warpAffine(src,M,(W,H))
lab_w=cv2.cvtColor(warp,cv2.COLOR_BGR2LAB).astype(np.float32); lab_d=cv2.cvtColor(dst,cv2.COLOR_BGR2LAB).astype(np.float32)
sel=mw[...,0]>0.8
for c,k in ((0,0.8),(1,0.5),(2,0.5)):
    lab_w[...,c]+=k*(lab_d[...,c][sel].mean()-lab_w[...,c][sel].mean())
warp=cv2.cvtColor(np.clip(lab_w,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
out=(warp*mw+dst*(1-mw)).astype(np.uint8)
cv2.imwrite(S+'/final3.png',out)
cv2.imwrite(S+'/check3.jpg',np.hstack([out[250:1500,350:1450],cv2.resize(src[120:720,190:720],(1100,1250))]))
