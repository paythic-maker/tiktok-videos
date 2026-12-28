import numpy as np,wave
R=44100;D=31.5;m=np.zeros(int(R*(D+3)));rg=np.random.default_rng(2)
def add(t,s,g): i=int(t*R);s=s[:len(m)-i];m[i:i+len(s)]+=g*s
T=lambda d:np.arange(int(d*R))/R
def bass(f,d): t=T(d);return np.tanh(2*sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,6)))*np.exp(-t/.22)*np.minimum(1,t/.005)
def kick(): t=T(.3);return np.sin(2*np.pi*(46*t+6*(1-np.exp(-t*32))))*np.exp(-t/.1)
def hat(): t=T(.05);n=rg.standard_normal(len(t));return np.diff(n,prepend=0)*np.exp(-t/.012)
def boom(): t=T(1.4);return np.sin(2*np.pi*(40*t+10*(1-np.exp(-t*12))))*np.exp(-t/.4)
def bell(f): t=T(1);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.01*f*t))*np.exp(-t/.2)*np.minimum(1,t/.003)
def whoosh(d=.45):
    t=T(d);n=np.convolve(rg.standard_normal(len(t)),np.ones(12)/12,'same');return n*np.sin(np.pi*t/d)**2
def alarm(): t=T(.5);return np.sign(np.sin(2*np.pi*(620+180*np.sin(2*np.pi*4*t))*t))*np.exp(-t/.25)*.5
def key(): t=T(.03);return rg.standard_normal(len(t))*np.exp(-t/.005)
SC=[0,3.4,7.4,11,14.2,16.9,19.6,22.3,25,27.8]
b=60/112
k=0;t=0
root=[55,55,43.65,49]
while t<D-1.5:
    f=root[(k//8)%4]*(1 if t<14.2 else 1.189)
    add(t,bass(f,.4),.16);add(t+b/2,bass(f*(2 if k%4==3 else 1),.3),.11)
    if t>3.3: add(t,kick(),.5);add(t+b/2,hat(),.07);add(t+b/4,hat(),.03);add(t+3*b/4,hat(),.03)
    k+=1;t+=b
for c in SC[1:]: add(c-.25,whoosh(),.35);add(c,boom(),.4)
for i in range(20): add(.25+i/22,key(),.16)
add(1.6,boom(),.7);add(1.6,alarm(),.16)
for i in range(23): add(3.4+i*.1,bell(1500+i*25)[:1800],.05)
add(5.7,boom(),.8);add(5.7,alarm(),.2)
for i,c in enumerate(SC[4:9]): add(c+.05,bell(523.25*2**([0,3,5,7,10][i]/12)),.14);add(c+1.2,bell(1046.5*2**([0,3,5,7,10][i]/12)),.07)
for f in(523.25,622.25,784,1046.5): add(27.9,bell(f),.08)
n=int(R*D);m=m[:n]*np.minimum(1,(D-np.arange(n)/R)/1.2);m=np.tanh(m*1.2);m*=.84/abs(m).max()
w=wave.open('a.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((m*32767).astype('<i2').tobytes())
