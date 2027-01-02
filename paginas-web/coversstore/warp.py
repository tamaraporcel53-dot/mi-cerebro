import numpy as np,cv2
from PIL import Image
W,H,M=700,1430,20
C={'perro':('i02.webp',750,[(652,567),(712,800),(243,930),(183,693)]),
'rosa':('i03.webp',900,[(110,584),(377,538),(485,1094),(209,1149)]),
'lunares':('i03.webp',900,[(374,481),(638,438),(751,988),(481,1041)]),
'cool':('i13.webp',600,[(165,168),(402,165),(428,655),(177,658)]),
'estrella':('i06.webp',600,[(190,185),(431,190),(434,667),(190,666)]),
'mono':('i08.webp',600,[(145,94),(452,95),(469,736),(144,736)])}
def warp(k):
    f,w,q=C[k];a=np.array(Image.open(f).convert('RGB'))[:,:,::-1].copy();s=a.shape[1]/w
    T=cv2.getPerspectiveTransform((np.array(q,np.float32)*s).astype(np.float32),np.array([(M,M),(M+W,M),(M+W,M+H),(M,M+H)],np.float32))
    return cv2.warpPerspective(a,T,(W+2*M,H+2*M),flags=cv2.INTER_CUBIC)
if __name__=='__main__':
    o=[]
    for k in C:
        b=warp(k);cv2.imwrite(f'w_{k}.png',b)
        for v in range(0,740,100):cv2.line(b,(v,0),(v,1470),(0,255,0),1)
        for v in range(0,1470,100):cv2.line(b,(0,v),(740,v),(0,255,0),1);cv2.putText(b,str(v),(2,v+18),0,.7,(0,0,255),2)
        o.append(b)
    cv2.imwrite('grid1.jpg',np.hstack(o[:3]));cv2.imwrite('grid2.jpg',np.hstack(o[3:]))
