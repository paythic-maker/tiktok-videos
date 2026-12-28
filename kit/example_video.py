import cairocffi as c, math, sys, subprocess, random, numpy as np
W,H,FPS,DUR=1080,1920,30,27.0
K=[(0,0),(3.2,0),(4.6,7),(6.4,7),(7.1,10),(8.7,10),(9.5,14),(11.1,14),(12.2,23),(14.0,23),(14.8,27),(16.5,27),(17.2,30),(19.0,30),(21.0,42),(27,42)]
def fold(t):
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b:
            u=(t-a)/(b-a); u=u*u*(3-2*u); return x+(y-x)*u
    return 42
cl=lambda x,a=0,b=1:max(a,min(b,x))
ez=lambda x:1-(1-cl(x))**3
G=1390; CX=330; OX=690
SKY=[(0,(20,92,190),(52,142,226)),(14,(20,92,190),(52,142,226)),(24,(12,52,130),(30,104,196)),(28,(6,20,66),(20,62,140)),(31,(4,8,30),(8,24,70)),(42,(3,4,16),(6,10,34))]
random.seed(4); ST=[(random.random()*W,random.random()*H,random.random()*2+.8) for _ in range(170)]
def sky(f):
    for a,b in zip(SKY,SKY[1:]):
        if f<=b[0]:
            u=(f-a[0])/(b[0]-a[0]); return [tuple((p+(q-p)*u)/255 for p,q in zip(a[i],b[i])) for i in(1,2)]
    return [tuple(p/255 for p in SKY[-1][i]) for i in(1,2)]
def txt(x,s,cx,y,size,a=1,col=(1,1,1),face='Poppins',maxw=880):
    x.select_font_face(face,c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD); x.set_font_size(size)
    e=x.text_extents(s)
    if e[2]>maxw: size*=maxw/e[2]; x.set_font_size(size); e=x.text_extents(s)
    x.set_source_rgba(*col,a); x.move_to(cx-e[2]/2-e[0],y); x.show_text(s); x.new_path()
def rr(x,a,b,w,h,r):
    r=min(r,w/2,h/2); x.new_path()
    for px,py,s in((a+w-r,b+r,-.5),(a+w-r,b+h-r,0),(a+r,b+h-r,.5),(a+r,b+r,1)): x.arc(px,py,r,s*math.pi,(s+.5)*math.pi)
    x.close_path()
YEL=(1,.82,.25)
def hum(n):
    m=1e-4*2**n
    if m<.01: return f"{m*1000:.1f} mm"
    if m<1: return f"{m*100:.1f} cm"
    if m<1000: return f"{m:.1f} m" if m<10 else f"{m:.0f} m"
    k=m/1000
    return f"{k:.1f} km" if k<100 else f"{k:,.0f} km"
def objs(x,f,S):
    def al(h): return cl((1.75-h*S/760)/.35)*cl((h*S-14)/40)
    P=lambda h:h*S
    a=al(.008)*cl((f-4)/2)*cl((10-f)/1)
    if a>0:
        h=P(.008); rr(x,OX-190,G-h,1000,h,h*.3); x.set_source_rgba(.13,.15,.22,a); x.fill()
        x.set_source_rgba(.55,.62,.75,a); x.rectangle(OX-190+h*.3,G-h*.93,1000,h*.07); x.fill()
        rr(x,OX-60,G-h*.62,170,h*.24,h*.12); x.set_source_rgba(.45,.52,.66,a); x.fill()
    a=al(.095)*cl((f-8)/1)*cl((13.6-f)/.8)
    if a>0:
        h=P(.095); w=h*.62
        x.set_source_rgba(1,.45,.35,a); x.set_line_width(h*.09); x.new_path(); x.arc(OX+w*.46,G-h*.5,h*.2,-1.5,1.5); x.stroke()
        rr(x,OX-w/2,G-h,w,h,h*.09); x.fill()
    a=al(1.7)*cl((f-11.5)/1)
    if a>0:
        h=P(1.7); x.set_source_rgba(1,.82,.25,a)
        x.arc(OX,G-h*.93,h*.07,0,7); x.fill(); rr(x,OX-h*.12,G-h*.84,h*.24,h*.4,h*.06); x.fill()
        rr(x,OX-h*.115,G-h*.5,h*.1,h*.5,h*.04); x.fill(); rr(x,OX+h*.015,G-h*.5,h*.1,h*.5,h*.04); x.fill()
        for s in(-1,1): rr(x,OX+s*h*.165-h*.03,G-h*.83,h*.06,h*.38,h*.03); x.fill()
    a=al(828)*cl((f-19)/1.5)
    if a>0:
        h=P(828); x.set_source_rgba(.80,.88,.96,a)
        for w,t in((.25,.22),(.2,.38),(.15,.54),(.1,.68),(.055,.8),(.022,.92),(.008,1)): x.rectangle(OX-w*h/2,G-h*t,w*h,h*t)
        x.fill()
    a=al(8849)*cl((f-24.2)/1)
    if a>0:
        h=P(8849); B=[(-.62,0),(-.36,.42),(-.26,.38),(0,1),(.16,.66),(.24,.7),(.6,0)]
        x.set_source_rgba(.42,.50,.62,a)
        for u,v in B: x.line_to(OX+u*h,G-v*h)
        x.close_path(); x.fill(); x.set_source_rgba(1,1,1,a)
        for u,v in((0,1),(-.13,.69),(-.07,.73),(-.02,.64),(.05,.74),(.10,.68),(.133,.72)): x.line_to(OX+u*h,G-v*h)
        x.close_path(); x.fill()
    a=al(1e5)*cl((f-28.4)/.8)
    if a>0:
        y=G-P(1e5); x.set_source_rgba(.45,.9,1,a); x.set_line_width(5); x.set_dash([22,16]); x.move_to(90,y); x.line_to(940,y); x.stroke(); x.set_dash([])
        if f<30.6: txt(x,"SPACE STARTS HERE",OX+15,y+58,40,a*cl((30.6-f)/.5),(.45,.9,1),maxw=440)
    a=cl((f-39.6)/1.2)
    if a>0:
        y=G-P(3.844e8); r=105; x.set_source_rgba(.86,.86,.83,a); x.arc(OX,y,r,0,7); x.fill()
        x.set_source_rgba(.70,.70,.68,a)
        for u,v,q in((-.35,-.3,.22),(.3,.1,.28),(-.2,.45,.16),(.35,-.5,.12),(-.6,.15,.1)): x.arc(OX+u*r,y+v*r,q*r,0,7); x.fill()
        txt(x,"THE MOON",OX,y+165,42,a,maxw=400); txt(x,"384,400 km away",OX,y+212,32,a,(.8,.85,.95),'Inter',400)
        txt(x,"(Moon and Earth drawn larger)",OX,y+256,24,a*.85,(.7,.76,.88),'Inter',400)
CAP=[(4.6,6.4,"Already thicker than a phone"),(7.1,8.7,"Taller than a coffee mug"),(9.5,11.1,"Nearly as tall as a person"),(12.2,14.0,"Taller than the Burj Khalifa"),(14.8,16.5,"Higher than Mount Everest"),(17.2,19.0,"You just reached space"),(21.0,23.2,"PAST THE MOON")]
def frame(t):
    s=c.ImageSurface(c.FORMAT_RGB24,W,H); x=c.Context(s); f=fold(t)
    a,b=sky(f); g=c.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); x.set_source(g); x.paint()
    sa=cl((f-25.5)/4)
    if sa>0:
        for i,(u,v,r) in enumerate(ST):
            x.set_source_rgba(1,1,1,sa*(.55+.35*math.sin(t*2+i))); x.arc(u,v,r,0,7); x.fill()
    px=8+752*(lambda u:u*u*(3-2*u))(cl(f/9)); S=px/(1e-4*2**f)
    objs(x,f,S)
    ga=cl((34-f)/3)
    if ga>0: x.set_source_rgba(.10,.30,.22,ga); x.rectangle(0,G,W,H-G); x.fill()
    ea=cl((f-33)/3)
    if ea>0:
        x.set_source_rgba(.16,.45,.85,ea); x.new_path(); x.arc(CX,G+95,100,0,7); x.fill()
        x.save(); x.new_path(); x.arc(CX,G+95,100,0,7); x.clip(); x.set_source_rgba(.25,.68,.40,ea)
        for u,v,q in((-45,50,42),(-20,95,30),(50,110,46),(35,60,18)): x.arc(CX+u,G+v,q,0,7); x.fill()
        x.restore()
    # paper stack
    w=230-60*cl(f/10)-70*cl((f-32)/8); top=G-px
    x.set_source_rgb(.99,.97,.92); x.rectangle(CX-w/2,top,w,px); x.fill()
    x.set_source_rgba(.45,.42,.38,.35); x.set_line_width(1.5); y=G-12+.5
    while y>top+4: x.move_to(CX-w/2,y); x.line_to(CX+w/2,y); y-=12
    x.stroke(); x.set_source_rgba(.4,.36,.3,.18); x.rectangle(CX+w/2-26,top,26,px); x.fill()
    # text
    if t<3.3:
        o=cl((3.3-t)/.25); p=1+.05*(1-ez(t/.35))
        txt(x,"Fold a paper",500,400,120*p,o); txt(x,"42 TIMES",500,570,178*p,o,YEL)
        q=ez((t-1.15)/.3)*o; txt(x,"and it reaches",500,760,92,q); txt(x,"the MOON.",500,880,120,q)
        txt(x,"Watch.",OX,1220,72,ez((t-2.2)/.25)*o,YEL)
    elif t<23.3:
        o=cl((t-3.3)/.2)*cl((23.3-t)/.2); n=int(f+1e-6)
        txt(x,f"FOLD {n}",500,330,88,o,YEL)
        txt(x,hum(n),500,480,150,o)
    for A,B,m in CAP:
        o=cl((t-A+.1)/.18)*cl((B-t)/.15)
        if o>0: txt(x,m,500 if f<33 else 690,1510 if f<33 else 1545,64 if f<33 else 66,o,YEL if f>41 else (1,1,1),maxw=800 if f<33 else 480)
    if t>=23.3:
        o=ez((t-23.3)/.3)
        txt(x,"The catch?",500,280,76,o,YEL); txt(x,"Most sheets stop",500,390,88,ez((t-23.6)/.3)); txt(x,"at about 7 folds.",500,490,88,ez((t-23.6)/.3))
        txt(x,"Try it. How many",690,1500,58,ez((t-24.8)/.3),maxw=480); txt(x,"can you get?",690,1568,58,ez((t-24.8)/.3),maxw=480)
    return s
def raw(s):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); return a[:,:,2::-1].tobytes()
if __name__!="__main__": pass
elif sys.argv[1]=='s':
    for t in map(float,sys.argv[2:]): frame(t).write_to_png(f"s{t}.png")
else:
    p=subprocess.Popen("ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p tmp.mp4".split(),stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(raw(frame(i/FPS)))
    p.stdin.close(); assert p.wait()==0
    subprocess.check_call(['mv','tmp.mp4','video.mp4'])
