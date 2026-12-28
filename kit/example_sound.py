import numpy as np, wave
from example_video import fold
R=44100;D=27.0;N=int(R*D);m=np.zeros(N+R*3);rg=np.random.default_rng(1)
def add(t,s,g): i=int(t*R); s=s[:len(m)-i]; m[i:i+len(s)]+=g*s
def tone(f,d,dec): t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t/dec)*np.minimum(1,t/.004)
def boom(): t=np.arange(int(1.2*R))/R; return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*14))))*np.exp(-t/.35)
def kick(): t=np.arange(int(.25*R))/R; return np.sin(2*np.pi*(50*t+5*(1-np.exp(-t*30))))*np.exp(-t/.08)
mid=lambda n:440*2**((n-69)/12)
CH=[(57,60,64,69),(53,57,60,65),(48,52,55,60),(55,59,62,67)]
b=.5
for k in range(int(D/b)):
    t=k*b;c=CH[(k//4)%4]
    if t>25.5: break
    if t>=3 and k%2==0 and t<23.2: add(t,kick(),.5)
    for j in range(2): add(t+j*b/2,tone(mid(c[(2*k+j)%4]+12),.5,.16),.10)
    if k%4==0:
        for n in c:
            tt=np.arange(int(2.3*R))/R; add(t,np.sin(2*np.pi*mid(n)*tt)*np.sin(np.pi*tt/2.3)**.7,.05)
        add(t,tone(mid(c[0]-12),1.9,.8),.14)
sc=[0,2,4,7,9]
last=0
for i in range(int(D*200)):
    f=int(fold(i/200)+1e-6)
    if f>last: last=f; add(i/200,tone(mid(60+12*((f//2)//5)//1*1+sc[(f//2)%5] if f<34 else 96+sc[f%5]-12),.3,.07),.16)
for t in(1.15,4.6,7.1,9.5,12.2,14.8,17.2,21.0,23.3): add(t,boom(),.55 if t!=21 else .9)
for n in(69,72,76,81): add(21,tone(mid(n),2.5,.9),.12)
m=m[:N]; m*=np.minimum(1,(D-np.arange(N)/R)/1.2); m=np.tanh(m*1.1); m*=.85/abs(m).max()
w=wave.open('a.wav','wb'); w.setparams((1,2,R,0,'NONE','')); w.writeframes((m*32767).astype('<i2').tobytes())
