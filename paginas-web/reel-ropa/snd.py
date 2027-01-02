import json,numpy as np,wave
R=48000;D=21.6;o=np.zeros((int(R*(D+4)),2));rg=np.random.default_rng(7)
def put(t,s,g,pan=0):
    i=int(max(0,t)*R);o[i:i+len(s),0]+=s*g*(1-max(0,pan));o[i:i+len(s),1]+=s*g*(1+min(0,pan))
def aire(d,f):
    n=int(R*d);w=np.fft.irfft(np.fft.rfft(rg.normal(size=n))*np.exp(-((np.log(np.fft.rfftfreq(n,1/R)+1)-np.log(f))/.6)**2),n);return w/abs(w).max()*np.sin(np.pi*np.arange(n)/n)**2
for n,t in json.load(open('q1/ev.json')):
    if n=='percha':
        put(t-.62,aire(.75,1500),.11,.25);x=np.arange(int(R*.5))/R
        for f,g,d in((1760,1,17),(2637,.55,22),(3951,.25,30)):put(t-.01,np.sin(2*np.pi*f*x)*np.exp(-x*d)*np.minimum(1,x*900),.05*g)
        put(t-.01,np.sin(2*np.pi*190*x)*np.exp(-x*30)*np.minimum(1,x*900),.12)
    elif n=='brillo':put(t-.3,aire(.7,3200),.13)
    else:
        x=np.arange(int(R*3.2))/R
        for j,f in enumerate([1046.5,1318.5,1568,2093,2637,3136,4186]):
            y=np.clip(x-.13*j,0,None);put(t,np.sin(2*np.pi*f*y)*np.exp(-y*1.9)*np.minimum(1,y*45),.055,.6*(j/3-1))
        for f in(261.6,392,523.25):put(t,np.sin(2*np.pi*f*x)*np.minimum(1,x/.5)*np.exp(-x*1.1),.05)
o=o[:int(R*D)];e=np.zeros_like(o)
for d,g in((.09,.16),(.2,.08)):
    n=int(d*R);e[n:]+=o[:-n,::-1]*g
o+=e;print('pico',abs(o).max());o/=max(1,abs(o).max()/.95)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
