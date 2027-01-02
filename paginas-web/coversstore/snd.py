import json,numpy as np,wave,time,os
R=48000;D=18.4;o=np.zeros((int(R*(D+2)),2));rg=np.random.default_rng(4)
def put(t,s,g,pan=0):
    i=int(t*R);o[i:i+len(s),0]+=s*g*(1-max(0,pan));o[i:i+len(s),1]+=s*g*(1+min(0,pan))
ev=json.load(open('ev.json'));pen=[1046.5,1174.7,1318.5,1568,1760];k=0
for n,t in ev:
    if n=='letra':
        x=np.arange(int(R*.16))/R;f=pen[[0,2,1,3,2,4,3,1][k%8]]*1.5
        s=(np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*60))*np.exp(-x*38)
        c=rg.normal(size=len(x));c=np.diff(c,prepend=0)*np.exp(-x*420)*.5
        put(t+.03,(s+c)*np.minimum(1,x*1500),.15,.45*np.sin(k*1.7));k+=1
    elif n=='paso':
        x=np.arange(int(R*.75))/R;w=np.fft.irfft(np.fft.rfft(rg.normal(size=len(x)))*(lambda q:np.exp(-((np.log(q+1)-np.log(1900))/.75)**2))(np.fft.rfftfreq(len(x),1/R)),len(x));w/=abs(w).max()
        put(t-.05,w*np.sin(np.pi*np.clip(x/.75,0,1))**2.2,.2)
    else:
        x=np.arange(int(R*3.2))/R
        for j,f in enumerate([2093,2637,3136,3951,4186,5274,6272]):
            a=.13*j;y=np.clip(x-a,0,None);put(t+.0,np.where(x>=a,np.sin(2*np.pi*f*y)*np.exp(-y*2.1)*np.minimum(1,y*60),0),.05,.6*(j/3-1))
        for f in(523.25,783.99,1046.5):put(t+.1,np.sin(2*np.pi*f*x)*np.minimum(1,x/.5)*np.exp(-x*1.1),.05)
o=o[:int(R*D)];e=np.zeros_like(o)
for d,g in((.11,.22),(.23,.12)):
    n=int(d*R);e[n:]+=o[:-n,::-1]*g
o+=e;print('letras',k,'pico',abs(o).max());o/=max(1,abs(o).max()/.95)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
