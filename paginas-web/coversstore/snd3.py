import json,numpy as np,wave
R=48000;D=19.7;o=np.zeros((int(R*(D+4)),2));rg=np.random.default_rng(4)
def put(t,s,g,pan=0):
    i=int(t*R);o[i:i+len(s),0]+=s*g*(1-max(0,pan));o[i:i+len(s),1]+=s*g*(1+min(0,pan))
ev=json.load(open('v4/ev.json'))
for n,t in ev:
    if n.startswith('clic'):
        x=np.arange(int(R*.3))/R;g=1 if n=='clic' else .6
        low=np.sin(2*np.pi*(150*x+18*(1-np.exp(-x*30))/30*10))*np.exp(-x*26)
        wd=(np.sin(2*np.pi*620*x)+.6*np.sin(2*np.pi*1480*x))*np.exp(-x*75)
        c=np.convolve(rg.normal(size=len(x)),np.ones(6)/6,'same')*np.exp(-x*260)
        put(t-.004,(low*.5+wd*.42+c*.5)*np.minimum(1,x*2500),.34*g)
        put(t-.045,(wd*.3+c*.3)*np.minimum(1,x*2500),.16*g)
    else:
        x=np.arange(int(R*3.2))/R
        for j,f in enumerate([1046.5,1318.5,1568,2093,2637,3136,4186]):
            y=np.clip(x-.14*j,0,None);put(t,np.sin(2*np.pi*f*y)*np.exp(-y*1.9)*np.minimum(1,y*45),.055,.6*(j/3-1))
        for f in(261.6,392,523.25):put(t,np.sin(2*np.pi*f*x)*np.minimum(1,x/.5)*np.exp(-x*1.1),.05)
o=o[:int(R*D)];e=np.zeros_like(o)
for d,g in((.09,.14),(.19,.07)):
    n=int(d*R);e[n:]+=o[:-n,::-1]*g
o+=e;print(ev,'pico',abs(o).max());o/=max(1,abs(o).max()/.95)
w=wave.open('sfx3.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
