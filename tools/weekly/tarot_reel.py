# KYLAA tarot pick reel. python3 tarot_reel.py week.json out/TAROT.mp4
# KYLAA moves -> viewer has time to pick -> smoke cut -> "did you pick one?" -> gold cards turn -> answer is in the comments.
import sys,json,math,random,subprocess,os,wave
from datetime import date,timedelta
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__));J=json.load(open(sys.argv[1]));OUT=sys.argv[2]
W,H,FPS=1080,1920,24;MON=date.fromisoformat(J['monday']);SUN=MON+timedelta(days=6);RANGE=f"{MON:%b} {MON.day} – {SUN:%b} {SUN.day}"
ids=J['tarot']
F=lambda z:ImageFont.truetype(D+'/fonts/CrimsonText-Regular.ttf',z)
T1,T2,FL,T3,DUR=7.6,10.0,.85,14.0,18.0
rng=np.random.default_rng(5)
ph=Image.open(D+'/photos/'+J['photos']['tarot']['file']).convert('RGB').resize((W,H),Image.LANCZOS);IM=np.array(ph)
M=J['photos']['tarot']['motion'];BAD=J['photos']['tarot']['badges']
yy,xx=np.mgrid[:H,:W].astype(np.float32)
def g(cx,cy,sx,sy):return np.exp(-(((xx-cx)/sx)**2+((yy-cy)/sy)**2)/2)
def ss(a,b,v):v=np.clip((v-a)/(b-a),0,1);return v*v*(3-2*v)
hx,hy=M['head'];nx,ny=M['neck']
HEAD=(1-ss(ny-70,ny+60,yy))*np.exp(-np.clip(np.abs(xx-hx)-190,0,None)**2/(2*120**2))*ss(hy-420,hy-230,yy)
HAIR=sum(np.exp(-((xx-x)/70)**2/2)*ss(y0,y1,yy)*(1-ss(y1+150,y1+420,yy)) for x,y0,y1 in M['hair']);HAIR=np.clip(HAIR,0,1).astype(np.float32)
BODY=np.exp(-np.clip(np.abs(xx-hx)-260,0,None)**2/(2*110**2))*ss(ny-60,ny+120,yy)*(1-ss(1290,1480,yy))
LIFT=[g(x,y-20,50,88)*(1-.0) for x,y in BAD]
def warp(t):
    a=math.radians(1.7)*math.sin(.75*t+.3);dx=9*math.sin(.6*t);dy=5*math.sin(.9*t+1)
    u=np.zeros((H,W),np.float32);v=np.zeros((H,W),np.float32)
    rx,ry=xx-nx,yy-ny;u+=HEAD*(-a*ry+dx);v+=HEAD*(a*rx+dy)
    s=np.sin(1.5*t-yy*.0065);u+=HAIR*13*s;v+=HAIR*2*s
    b=math.sin(1.35*t);v+=BODY*(-5*b);u+=BODY*3*math.sin(.6*t-.5)
    for i,L in enumerate(LIFT):v+=L*-15*max(0,math.sin(2*math.pi*(t-1-i*.75)/3.2))**2
    mx,my=xx-u,yy-v
    # blink and gaze act on the photo's own coordinates
    bl=max(math.exp(-((t-c)/.075)**2) for c in(1.55,3.9,4.25,6.3));gz=ss(2.3,2.7,np.float32(t))-ss(3.7,3.95,np.float32(t))
    for ex,ey,hw,up,lo,an in M['eyes']:
        c,s_=math.cos(an),math.sin(an);X=(mx-ex)*c+(my-ey)*s_;Y=-(mx-ex)*s_+(my-ey)*c;w=np.clip(1-(X/hw)**2,0,None);k=w>0
        if gz>0:q=np.exp(-(X/15)**2-(Y/13)**2);Y=Y-5*gz*q
        yu=-up*np.sqrt(w);yl=lo*np.sqrt(w);yb=yu-9;n=yu+bl*.9*(yl-yu)*w**.15;Y2=Y.copy()
        m1=k&(Y>=yb)&(Y<n);Y2[m1]=(yb+(Y-yb)*(yu-yb)/np.maximum(n-yb,1e-3))[m1]
        m2=k&(Y>=n)&(Y<=yl);Y2[m2]=(yu+(Y-n)*(yl-yu)/np.maximum(yl-n,1e-3))[m2]
        R=k&(Y>yb-2)&(Y<yl+2);mx=np.where(R,ex+X*c-Y2*s_,mx);my=np.where(R,ey+X*s_+Y2*c,my)
    return mx.astype(np.float32),my.astype(np.float32)
# light and smoke
def noise(n,sc):
    a=np.zeros((H//4,W//4),np.float32)
    for k in range(4):s=sc//2**k;a+=cv2.resize(rng.random((H//4//s+3,W//4//s+3)).astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_CUBIC)/2**k
    a=(a-a.min())/(a.max()-a.min());return np.concatenate([a,a[::-1]],0)
N1,N2=noise(0,60),noise(1,44)
q=np.mgrid[:H//4,:W//4].astype(np.float32);SM=np.clip((q[0]-250)/230,0,1)*.9+np.exp(-(q[1]/60)**2)*.5+np.exp(-((q[1]-W/4)/60)**2)*.5
def smoke(f,t,amp,col=(150,110,235)):
    h=H//4;o1=int(t*26)%(2*h);o2=int(t*41)%(2*h);a=np.roll(N1,-o1,0)[:h]*np.roll(N2,-o2,0)[:h];a=np.clip((a-.2)*2.6,0,1)*np.clip(SM+amp-1,0,1.6)*amp
    a=cv2.resize(a,(W,H));return cv2.add(f,(a[...,None]*np.array(col,np.float32)*.42).clip(0,255).astype(np.uint8))
def small(cx,cy,rx,ry,col):y,x=np.mgrid[:H//4,:W//4]*4.;return cv2.resize((np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))[...,None]*np.array(col)).astype(np.uint8),(W,H))
FLM=[small(x,y,120,150,(230,140,60)) for x,y in M['flames']];ORB=small(*M['orb'],120,120,(120,90,230));MOON=small(*M['moon'],330,330,(90,90,190))
P=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(14,46),rng.uniform(0,6.3),rng.uniform(1.5,4.5),rng.uniform(1,3)) for _ in range(85)]
def dust(f,t):
    for x,y,v,p,r,w in P:
        X=x+26*math.sin(.5*t+p);Y=(y-v*t)%H;a=.35+.65*max(0,math.sin(w*t+p));c=tuple(int(k*a) for k in((232,255,120) if r<2.2 else (205,180,255)))
        n=int(r*5)|1;X0,Y0=int(X)-n,int(Y)-n
        if X0<0 or Y0<0 or X0+2*n+1>W or Y0+2*n+1>H:continue
        k=SPR.setdefault(n,np.exp(-((np.mgrid[-n:n+1,-n:n+1]**2).sum(0))/(n*n*.09)));z=f[Y0:Y0+2*n+1,X0:X0+2*n+1];z[:]=cv2.add(z,(k[...,None]*np.array(c)).astype(np.uint8))
SPR={}
LG=Image.open(D+'/logo.png').convert('RGBA');LG=LG.crop(LG.getbbox());LG=LG.resize((290,round(LG.height*290/LG.width)),Image.LANCZOS)
_t={}
def text(k,L):
    if k in _t:return _t[k]
    a=Image.new('L',(W,H),0);d=ImageDraw.Draw(a)
    for y,s,z in L:
        f=F(z)
        while f.getlength(s)>940:z-=2;f=F(z)
        d.text((540,y),s,font=f,fill=255,anchor='mm')
    sh=np.clip(np.array(a.filter(ImageFilter.GaussianBlur(14))).astype(np.float32)*2.4,0,235)/255;_t[k]=(np.array(a).astype(np.float32)/255,sh);return _t[k]
def lay(f,k,L,o):
    if o<=0:return f
    a,sh=text(k,L);y1=min(H,max(y for y,_,_ in L)+110);y0=max(0,min(y for y,_,_ in L)-110);r=f[y0:y1].astype(np.float32);s=(sh[y0:y1]*o)[...,None];b=(a[y0:y1]*o)[...,None]
    r=r*(1-s)+np.array([16,5,40])*s;f[y0:y1]=(r*(1-b)+255*b).astype(np.uint8);return f
def fade(t,a,b,d=.45):return float(min(1,max(0,(t-a)/d),1)*min(1,max(0,(b-t)/d)))
def pil(f,im,x,y):p=Image.fromarray(f);p.paste(im,(int(x),int(y)),im);return np.array(p)
def badge(i,s,a):
    r=int(34*s);l=Image.new('RGBA',(r*2+10,)*2);d=ImageDraw.Draw(l);d.ellipse((5,5,r*2+5,r*2+5),fill=(28,10,66,int(215*a)),outline=(232,255,0,int(255*a)),width=3);d.text((r+5,r+3),str(i+1),font=F(int(50*s)),fill=(255,255,255,int(255*a)),anchor='mm');return l
def scene1(t):
    mx,my=warp(t);z=1+.10*(t/T1);cx,cy=540,760;mx=cx+(mx-cx);my=cy+(my-cy)
    f=cv2.remap(IM,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    for i,q in enumerate(FLM):f=cv2.add(f,cv2.convertScaleAbs(q,alpha=max(0,.26+.17*math.sin(t*9.1+i*2)*math.sin(t*5.7+i)+.06*math.sin(t*17+i))))
    f=cv2.add(f,cv2.convertScaleAbs(ORB,alpha=.5+.4*math.sin(t*1.7)));f=cv2.add(f,cv2.convertScaleAbs(MOON,alpha=.3+.18*math.sin(t*.9)))
    A=np.float32([[z,0,cx*(1-z)+6*math.sin(.5*t)],[0,z,cy*(1-z)]]);f=cv2.warpAffine(f,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    f=smoke(f,t,.75);dust(f,t);f=pil(f,LG,W-340,58)
    f=lay(f,'a',[(170,'your tarot · '+RANGE,42),(246,J['tarot_hook'][0],78),(330,J['tarot_hook'][1],78)],fade(t,-1,3.0));f=lay(f,'b',[(210,'take your time.',78),(300,'pick 1, 2, 3 or 4.',78)],fade(t,3.1,T1+1))
    for i,(x,y) in enumerate(BAD):
        k=max(0,math.sin(2*math.pi*(t-1-i*.75)/3.2))**2;x=cx+(x-cx)*z+6*math.sin(.5*t);y=cy+(y-15*k-cy)*z;b=badge(i,1.05+.28*k,min(1,max(0,(t-.4-i*.15)/.4)));f=pil(f,b,x-b.width/2,y-b.height/2)
    return f
BG=cv2.GaussianBlur(cv2.resize(IM[900:1920,220:794],(W,H),interpolation=cv2.INTER_CUBIC),(0,0),26);BG=(BG*np.array([.50,.40,.62])).astype(np.uint8)
CW,CH=300,600;POS=[(352,706),(728,706),(352,1342),(728,1342)]
def cardimg(n):
    m=Image.open(f'{D}/tarot_cards/{n:02d}.jpg').convert('RGB');w,h=m.size;m=m.crop((int(w*.018),int(h*.012),int(w*.982),int(h*.988))).resize((CW,CH),Image.LANCZOS);return edge(m)
def edge(m):
    a=Image.new('L',(CW*2,CH*2),0);ImageDraw.Draw(a).rounded_rectangle((0,0,CW*2-1,CH*2-1),36,fill=255);m=m.convert('RGBA');m.putalpha(a.resize((CW,CH),Image.LANCZOS));return m
def backimg():
    S=2;c=Image.new('RGB',(CW*S,CH*S));d=ImageDraw.Draw(c);w,h=CW*S,CH*S
    for y in range(h):t=y/h;d.line((0,y,w,y),fill=(int(34+40*t),int(10+18*t),int(92+80*t)))
    G=(214,184,110);d.rounded_rectangle((18,18,w-18,h-18),30,outline=G,width=4);d.rounded_rectangle((34,34,w-34,h-34),22,outline=G,width=2);cx,cy=w/2,h/2
    for r in(210,196,120,112):d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=G,width=3)
    for i in range(32):
        a=i*math.pi/16;r=196 if i%2 else 172;d.line((cx+120*math.cos(a),cy+120*math.sin(a),cx+r*math.cos(a),cy+r*math.sin(a)),fill=G,width=3)
    d.ellipse((cx-70,cy-70,cx+70,cy+70),fill=G);d.ellipse((cx-38,cy-82,cx+94,cy+50),fill=(52,18,130))
    for sx,sy in((.5,.17),(.5,.83),(.2,.1),(.8,.1),(.2,.9),(.8,.9)):
        x,y=w*sx,h*sy;r=20;d.polygon([(x,y-r),(x+5,y-5),(x+r,y),(x+5,y+5),(x,y+r),(x-5,y+5),(x-r,y),(x-5,y-5)],fill=G)
    return edge(c.resize((CW,CH),Image.LANCZOS))
BK=backimg();FR=[cardimg(n) for n in ids];HALO=small(540,960,1,1,(0,0,0))
def halo(f,x,y,a):
    s=np.zeros((H//8,W//8),np.float32);cv2.rectangle(s,(int((x-CW/2)/8),int((y-CH/2)/8)),(int((x+CW/2)/8),int((y+CH/2)/8)),1.,-1);s=cv2.resize(cv2.GaussianBlur(s,(0,0),6),(W,H));return cv2.add(f,(s[...,None]*np.array([235,180,90])*a).clip(0,255).astype(np.uint8))
def scene2(t):
    f=smoke(BG.copy(),t+9,.8);u=t-T1
    for i,(x,y) in enumerate(POS):
        y+=7*math.sin(1.5*t+i*1.4);x+=4*math.sin(1.1*t+i);e=min(1,max(0,(u-.1*i)/.6));e=1-(1-e)**3;p=min(1,max(0,(t-T2-i*FL)/.7));p=p*p*(3-2*p);c=math.cos(math.pi*p);im=FR[i] if c<0 else BK
        f=halo(f,x,y,(.10+.45*math.sin(math.pi*p)+(.22 if p==1 else 0)*(1+.3*math.sin(2*t+i)))*e);w=max(4,int(CW*abs(c)));h=int(CH*(1+.05*math.sin(math.pi*p)));q=im.resize((w,h),Image.LANCZOS)
        if e<1:q.putalpha(q.split()[3].point(lambda v:int(v*e)))
        f=pil(f,q,x-w/2,y-h/2+(1-e)*60);b=badge(i,.95,e);f=pil(f,b,x-CW/2-b.width/2+18,y-CH/2-b.height/2+18)
    dust(f,t);f=lay(f,'c',[(230,'did you pick one?',88)],fade(t,T1+.35,T2+.1));f=lay(f,'d',[(230,'here is your card.',88)],fade(t,T2+.3,T3-.1));f=lay(f,'e',[(190,'your answer is',80),(276,'in the comments.',80)],fade(t,T3,DUR+1));return pil(f,LG,W-340,58)
def sound():
    sr=44100;n=int(DUR*sr);t=np.arange(n)/sr;o=np.zeros(n)
    for f,a in((73.42,.05),(110,.05),(146.83,.04),(174.61,.028),(220,.02)):o+=a*np.sin(2*np.pi*f*t+.8*np.sin(2*np.pi*.11*t+f))*(.65+.35*np.sin(2*np.pi*.09*t+f))
    def bell(at,f,v,d=2.6):
        i=int(at*sr);q=np.arange(min(n-i,int(3*sr)))/sr
        for k,a in((1,1),(2.01,.35),(2.76,.3),(5.4,.12)):o[i:i+len(q)]+=v*a*np.sin(2*np.pi*f*k*q)*np.exp(-q*(d+k*.7))*np.minimum(1,q/.004)
    for k,f in enumerate((587.33,698.46,880,783.99,698.46,587.33,440)):bell(.4+k*.98,f,.045)
    r=rng.normal(size=n);e=np.exp(-((t-T1)/.38)**2);lp=np.convolve(r,np.ones(60)/60,'same');o+=lp*e*1.1
    for i,f in enumerate((587.33,698.46,880,1174.66)):bell(T2+i*FL+.35,f,.12,1.6)
    bell(T3+.1,440,.1,1.2);o*=np.minimum(1,np.minimum(t/.5,(DUR-t)/1.0));w=int(.23*sr);
    for k in(1,2,3):o[w*k:]+=.0*o[:n-w*k]
    L=o+.28*np.roll(o,int(.031*sr));R=o+.28*np.roll(o,int(.043*sr));s=np.stack([L,R],1);s=s/np.abs(s).max()*.75;p='/tmp/_tarot.wav';h=wave.open(p,'wb');h.setnchannels(2);h.setsampwidth(2);h.setframerate(sr);h.writeframes((s*32767).astype('<i2').tobytes());h.close();return p
def frame(t):
    X=.55
    if t<T1-X/2:return scene1(t)
    if t>T1+X/2:return scene2(t)
    k=(t-T1+X/2)/X;k=k*k*(3-2*k);f=cv2.addWeighted(scene1(t),1-k,scene2(t),k,0);return smoke(f,t,.8+.75*math.sin(math.pi*k),(175,140,245))
if __name__=='__main__':
    if len(sys.argv)>3:
        for s in sys.argv[3].split(','):Image.fromarray(frame(float(s))).save(f'{OUT}_{s}.png')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',sound(),'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();assert p.wait()==0
