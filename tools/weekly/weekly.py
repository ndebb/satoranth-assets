# KPOP WITCH weekly fortune: python3 weekly.py week.json outdir
# Makes ANIMALS_1..4.jpg, SIGNS_1..4.jpg (1080x1440) and TAROT.mp4 (1080x1920).
# Best days are computed: Moon sign (ephem, ET) for signs, day branch harmony for animals.
import sys,json,math,random,subprocess,os
from datetime import date,datetime,timedelta
from zoneinfo import ZoneInfo
import ephem,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
D=os.path.dirname(os.path.abspath(__file__));J=json.load(open(sys.argv[1]));O=sys.argv[2];os.makedirs(O,exist_ok=True)
MON=date.fromisoformat(J['monday']);assert MON.weekday()==0
W,H=1080,1440;YEL=(232,255,0);WHITE=(255,)*3;LAV=(214,196,255);INK=(26,8,58)
CJKF='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
_c={}
def F(p,z,i=0):return _c.setdefault((p,z,i),ImageFont.truetype(p,z,index=i))
A=lambda z:F(D+'/fonts/Anton-Regular.ttf',z);RG=lambda z:F(D+'/fonts/Inter-Regular.otf',z);B=lambda z:F(D+'/fonts/Inter-Bold.otf',z);CJ=lambda z:F(CJKF,z,1)
def SY():
    p=subprocess.run(['fc-match','-f','%{file}',':charset=2648'],capture_output=True,text=True).stdout;return p
SYF=SY()
def fit(f,t,w,z):
    while f(z).getlength(t)>w:z-=2
    return f(z)
def wrap(t,f,w):
    L=['']
    for x in t.split():
        n=(L[-1]+' '+x).strip()
        if f.getlength(n)>w:L.append(x)
        else:L[-1]=n
    return L
LG=Image.open(D+'/logo.png').convert('RGBA');LG=LG.crop(LG.getbbox());LG=LG.resize((300,round(LG.height*300/LG.width)),Image.LANCZOS)
DAYS=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
SUN=MON+timedelta(days=6);RANGE=f"{MON:%b} {MON.day} – {SUN:%b} {SUN.day}".upper()
# --- facts
SG='ARIES TAURUS GEMINI CANCER LEO VIRGO LIBRA SCORPIO SAGITTARIUS CAPRICORN AQUARIUS PISCES'.split()
SN=['양자리 · おひつじ座 · 白羊座','황소자리 · おうし座 · 金牛座','쌍둥이자리 · ふたご座 · 双子座','게자리 · かに座 · 巨蟹座','사자자리 · しし座 · 狮子座','처녀자리 · おとめ座 · 处女座','천칭자리 · てんびん座 · 天秤座','전갈자리 · さそり座 · 天蝎座','사수자리 · いて座 · 射手座','염소자리 · やぎ座 · 摩羯座','물병자리 · みずがめ座 · 水瓶座','물고기자리 · うお座 · 双鱼座']
SD=['MAR 21 – APR 19','APR 20 – MAY 20','MAY 21 – JUN 20','JUN 21 – JUL 22','JUL 23 – AUG 22','AUG 23 – SEP 22','SEP 23 – OCT 22','OCT 23 – NOV 21','NOV 22 – DEC 21','DEC 22 – JAN 19','JAN 20 – FEB 18','FEB 19 – MAR 20']
def moon(t):
    t=ephem.Date(t.astimezone(ZoneInfo('UTC')).replace(tzinfo=None));m=ephem.Moon(t);return int(math.degrees(ephem.Ecliptic(ephem.Equatorial(m.g_ra,m.g_dec,epoch=t),epoch=t).lon)//30)
def signdays():
    ny=ZoneInfo('America/New_York');s=[[moon(datetime(*(MON+timedelta(days=d)).timetuple()[:3],h,tzinfo=ny)) for h in(9,15,21)] for d in range(7)];o={}
    for i in range(12):
        fam={i%4,};day=[d for d in range(7) if sum(x%4 in fam for x in s[d])>=2]
        if not day:
            part=[(d,k) for d in range(7) for k in range(3) if s[d][k]%4 in fam]
            o[i]=(DAYS[part[0][0]]+[' morning',' afternoon',' night'][part[0][1]]) if part else None
        else:o[i]=' + '.join(DAYS[d] for d in day[:3])
    return o
AN='RAT OX TIGER RABBIT DRAGON SNAKE HORSE GOAT MONKEY ROOSTER DOG PIG'.split()
AC=['쥐띠 · 子 · 鼠','소띠 · 丑 · 牛','호랑이띠 · 寅 · 虎','토끼띠 · 卯 · 兔','용띠 · 辰 · 龙','뱀띠 · 巳 · 蛇','말띠 · 午 · 马','양띠 · 未 · 羊','원숭이띠 · 申 · 猴','닭띠 · 酉 · 鸡','개띠 · 戌 · 狗','돼지띠 · 亥 · 猪']
def animaldays():
    b=[(9+(MON+timedelta(days=d)-date(2026,12,25)).days)%12 for d in range(7)];o={}
    for i in range(12):
        h=(1-i)%12;tr=[(i+4)%12,(i+8)%12]
        c=[d for d in range(7) if b[d]==h] or [d for d in range(7) if b[d] in tr] or [d for d in range(7) if b[d]==i]
        o[i]=DAYS[c[0]]
    return o
def years(i):y=1972+i;return ' · '.join(str(y+12*k) for k in range(4))
# --- drawing
def circle(c,cx,cy,R,al=1.):
    S=2;L=Image.new('L',(c.width*S,c.height*S),0);d=ImageDraw.Draw(L);P=lambda a,r:((cx+r*math.cos(a))*S,(cy+r*math.sin(a))*S);v=int(225*al)
    for r,w in((R,5),(R*.93,2),(R*.74,3),(R*.70,2)):d.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),outline=v,width=w)
    for i in range(72):d.line([P(i*math.pi/36,R*.93),P(i*math.pi/36,R*(.97 if i%6 else 1))],fill=v,width=3)
    for i in range(12):
        x,y=P(i*math.pi/6+.26,R*.835);d.text((x,y),chr(0x2648+i),font=F(SYF,int(R*.15*S)),fill=v,anchor='mm')
    for k in(0,1):d.polygon([P(-math.pi/2+k*math.pi/3+j*2*math.pi/3,R*.7) for j in range(3)],outline=int(v*.55),width=3)
    L=L.resize(c.size,Image.LANCZOS);c.paste((150,80,255),mask=L.filter(ImageFilter.GaussianBlur(16)).point(lambda x:min(255,x*2)));c.paste(YEL,mask=L)
def strip(d):d.rectangle((0,H-12,W//2,H),fill=YEL);d.rectangle((W//2,H-12,W,H),fill=(150,80,255))
def bg():
    c=Image.new('RGB',(W,H));d=ImageDraw.Draw(c)
    for y in range(H):t=y/H;d.line((0,y,W,y),fill=(int(28+62*t),int(9+20*t),int(66+108*t)))
    x=Image.new('RGB',(W,H));circle(x,W-120,1230,430,.55);return Image.blend(c,ImageChops.screen(c,x),.22)
def crop(f,cx,cy,z,r=W/H):
    m=Image.open(D+'/photos/'+f).convert('RGB');w=int(min(m.width,m.height*r)/z);h=int(w/r);x=int(max(0,min(m.width-w,cx*m.width-w/2)));y=int(max(0,min(m.height-h,cy*(m.height-h))));return m.crop((x,y,x+w,y+h)).resize((W,round(W/r)),Image.LANCZOS)
def cover(o,p,t1,cjk,h1,h2,who,cc):
    c=crop(p['file'],p.get('cx',.5),p.get('cy',0),p.get('z',1));a=Image.new('L',(1,H));g=Image.new('RGB',(W,H));q=ImageDraw.Draw(g)
    for y in range(H):
        a.putpixel((0,y),int(248*max(0,min(1,(y-760)/150))));t=max(0,min(1,(y-650)/790));q.line((0,y,W,y),fill=(int(96-62*t),int(34-22*t),int(190-112*t)))
    c.paste(g,mask=a.resize((W,H)));circle(c,*cc,150,.95);c.paste(LG,(W-340,44),LG);d=ImageDraw.Draw(c)
    s=Image.new('L',(W,H),0);f=fit(A,t1,W-120,210);ImageDraw.Draw(s).text((58,985),t1,font=f,fill=210,anchor='ls');c.paste(INK,mask=s.filter(ImageFilter.GaussianBlur(14)));d.text((58,985),t1,font=f,fill=YEL,anchor='ls')
    d.text((60,1012),cjk,font=fit(CJ,cjk,W-120,44),fill=WHITE,anchor='lt');d.text((60,1082),'THIS WEEK · '+RANGE,font=B(38),fill=LAV,anchor='lt')
    f=fit(A,h1,W-120,68);d.text((60,1148),h1,font=f,fill=WHITE,anchor='lt');f=fit(A,h2,W-164,68);w=f.getlength(h2);d.rectangle((60,1236,104+w,1322),fill=YEL);d.text((82,1279),h2,font=f,fill=INK,anchor='lm')
    d.text((60,1360),f'read by {who}, your AI witch',font=B(32),fill=LAV,anchor='lm');d.text((60,1402),'This post is for information only.',font=RG(24),fill=LAV,anchor='lm');strip(d);c.save(o,quality=93)
def four(o,t,rows,note):
    c=bg();c.paste(LG,(W-340,44),LG);d=ImageDraw.Draw(c);d.text((60,60),t,font=fit(A,t,600,84),fill=YEL,anchor='lt');d.text((60,166),RANGE,font=B(34),fill=WHITE,anchor='lt')
    for k,(n,cj,sub,tx,best) in enumerate(rows):
        y=232+k*284;d.rounded_rectangle((60,y,W-60,y+268),28,fill=(58,24,126));d.rectangle((60,y+30,70,y+238),fill=YEL)
        f=A(72);d.text((100,y+58),n,font=f,fill=YEL,anchor='lm');x=100+f.getlength(n)+26;d.text((x,y+44),cj,font=fit(CJ,cj,W-96-x,30),fill=WHITE,anchor='lm');d.text((x,y+80),sub,font=fit(B,sub,W-96-x,26),fill=LAV,anchor='lm')
        f=RG(40);L=wrap(tx,f,W-200);assert len(L)<=2,(n,L)
        for i,l in enumerate(L):d.text((100,y+110+i*50),l,font=f,fill=WHITE,anchor='lt')
        if best:
            b='BEST DAY  '+best.upper();w=B(26).getlength(b);d.rounded_rectangle((100,y+214,100+w+32,y+254),20,fill=YEL);d.text((116,y+234),b,font=B(26),fill=INK,anchor='lm')
    d.text((60,1396),note,font=fit(RG,note,W-120,26),fill=LAV,anchor='lm');strip(d);c.save(o,quality=93)
ad,sd=animaldays(),signdays();P=J['photos']
cover(f'{O}/ANIMALS_1.jpg',P['animals'],'12 ANIMALS','띠별 운세 · 十二支 · 十二生肖',*J['animals_hook'],'NAMO',J.get('animals_circle',(905,370)))
for p in range(3):four(f'{O}/ANIMALS_{p+2}.jpg','YOUR ANIMAL',[(AN[i],AC[i],years(i),J['animals'][AN[i]],ad[i]) for i in range(p*4,p*4+4)],'Born in January or early February? You may be the animal before.')
cover(f'{O}/SIGNS_1.jpg',P['signs'],'12 SIGNS','별자리 운세 · 星座占い · 星座运势',*J['signs_hook'],'KIFF',J.get('signs_circle',(905,370)))
for p in range(3):four(f'{O}/SIGNS_{p+2}.jpg','YOUR SIGN',[(SG[i],SN[i],SD[i],J['signs'][SG[i]],sd[i]) for i in range(p*4,p*4+4)],'Best day = the Moon is in a sign of your element (New York time).')
# --- tarot reel
TA=[('THE FOOL','say yes to','something new.'),('THE MAGICIAN','you have enough','to start now.'),('THE HIGH PRIESTESS','stop asking.','you already know.'),('THE EMPRESS','rest first.','good things grow.'),('THE EMPEROR','one clear rule','saves your week.'),('THE HIEROPHANT','ask someone who','did it before.'),('THE LOVERS','choose.','don’t wait to be chosen.'),('THE CHARIOT','pick one way','and go.'),('STRENGTH','stay soft.','that’s your power.'),('THE HERMIT','one quiet night','will help you.'),('WHEEL OF FORTUNE','the plan changes.','let it.'),('JUSTICE','say it honestly.','keep it kind.'),('THE HANGED MAN','wait a little.','look again.'),('DEATH','one old thing ends.','make room.'),('TEMPERANCE','not too much.','not too little.'),('THE DEVIL','put the phone down.','you know who.'),('THE TOWER','a surprise comes.','it clears the air.'),('THE STAR','you’re healing.','keep going.'),('THE MOON','don’t guess.','ask them.'),('THE SUN','let people see','you happy.'),('JUDGEMENT','forgive the old you.','start again.'),('THE WORLD','finish it.','then celebrate.')]
RO='0 I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI'.split()
pick=J.get('tarot') or random.SystemRandom().sample([i for i in range(22) if i not in J.get('tarot_last',[])],4)
VW,VH,FPS=1080,1920,24;base=crop(P['tarot']['file'],.5,0,1,VW/VH);BAD=P['tarot']['badges']
sh=Image.new('L',(1,VH));[sh.putpixel((0,y),int(max(0,150*(1-y/620)))) for y in range(VH)];base.paste((20,6,50),mask=sh.resize((VW,VH)))
base.paste(LG,(VW-350,60),LG)
SF=lambda z:F(D+'/fonts/CrimsonText-Regular.ttf',z)
def soft(c,x,y,t,f,fill=WHITE):
    s=Image.new('L',c.size,0);ImageDraw.Draw(s).text((x,y),t,font=f,fill=255,anchor='mm');c.paste((18,6,44),mask=s.filter(ImageFilter.GaussianBlur(12)).point(lambda v:min(255,int(v*2.2))));ImageDraw.Draw(c).text((x,y),t,font=f,fill=fill,anchor='mm')
def words(c,k,a,b,s=None): # owner rule: soft white serif on videos, never over the face
    soft(c,540,182,k,SF(40),LAV);soft(c,540,252,a,fit(SF,a,900,76));soft(c,540,334,b,fit(SF,b,900,76))
    if s:soft(c,540,1440,s,fit(SF,s,900,58))
def badge(c,i,on=1,s=1.):
    x,y=BAD[i];r=int(38*s);l=Image.new('RGBA',(r*2+8,)*2);d=ImageDraw.Draw(l);d.ellipse((4,4,r*2+4,r*2+4),fill=YEL+(255,));d.text((r+4,r+3),str(i+1),font=A(int(48*s)),fill=INK+(255,),anchor='mm')
    if on<1:l.putalpha(l.split()[3].point(lambda v:int(v*on)))
    c.paste(l,(int(x-r-4),int(y-r-4)),l)
def card(n,back=False):
    w,h=470,760;c=Image.new('RGB',(w,h),(52,18,130));d=ImageDraw.Draw(c)
    for y in range(h):t=y/h;d.line((0,y,w,y),fill=(int(40+70*t),int(12+26*t),int(104+110*t)))
    circle(c,w//2,h//2-(0 if back else 30),190,.9 if back else .5);d=ImageDraw.Draw(c);d.rounded_rectangle((14,14,w-14,h-14),24,outline=YEL,width=5)
    if not back:d.text((w//2,h//2-30),RO[n],font=fit(SF,RO[n],240,180),fill=WHITE,anchor='mm');t=TA[n][0];d.text((w//2,h-92),t,font=fit(SF,t,w-80,54),fill=WHITE,anchor='mm')
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),30,fill=255);c.putalpha(m);return c
BK=card(0,True);FR=[card(n) for n in pick]
PICKT,REV,END=5.0,2.6,2.2;DUR=PICKT+4*REV+END
hook=base.copy();words(hook,'YOUR TAROT · '+RANGE,*J['tarot_hook'],'pick 1, 2, 3 or 4')
res=[]
for i,n in enumerate(pick):
    c=base.copy();c=Image.blend(c,Image.new('RGB',c.size,(24,8,58)),.45);words(c,f'you picked {i+1}',TA[n][1],TA[n][2]);res.append(c)
end=base.copy();words(end,'KYLAA, your AI witch','which number','did you pick?','tell me below')
def snd():
    sr=44100;n=int(DUR*sr);o=np.zeros(n);t=np.arange(n)/sr
    for f in(110,164.81,220,277.18):o+=.045*np.sin(2*np.pi*f*t+np.sin(2*np.pi*.13*t))*(.7+.3*np.sin(2*np.pi*.2*t+f))
    def bell(at,f,v):
        i=int(at*sr);q=np.arange(min(n-i,int(2.2*sr)))/sr
        for k,a in((1,1),(2.76,.45),(5.4,.2)):o[i:i+len(q)]+=v*a*np.sin(2*np.pi*f*k*q)*np.exp(-q*(2.2+k))
    for k in range(4):bell(1+k,554.37*[1,1.125,1.25,1.5][k],.07)
    for k in range(4):bell(PICKT+k*REV+.25,880*[1,1.125,1.25,1.5][k],.13)
    bell(DUR-END,1108.7,.12);e=np.minimum(1,np.minimum(t/.4,(DUR-t)/.8));o*=e;o=np.stack([o,np.roll(o,300)],1);p='/tmp/_w.wav'
    import wave;w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o/np.abs(o).max()*.7,-1,1)*32767).astype('<i2').tobytes());w.close();return p
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r',str(FPS),'-i','-','-i',snd(),'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'{O}/TAROT.mp4'],stdin=subprocess.PIPE)
for k in range(int(DUR*FPS)):
    t=k/FPS
    if t<PICKT:
        c=hook.copy();lit=int(t-1)%4 if t>=1 else -1
        for i in range(4):badge(c,i,1,1.35+.08*math.sin(t*9) if i==lit else 1)
        d=ImageDraw.Draw(c);d.rectangle((0,VH-14,int(VW*t/PICKT),VH),fill=YEL)
    elif t<PICKT+4*REV:
        i,u=int((t-PICKT)//REV),(t-PICKT)%REV;c=res[i].copy();q=min(1,u/.55);e=1-(1-q)**3;a=math.cos(math.pi*e);im=FR[i] if a<0 else BK
        s=.28+.72*e;w=max(6,int(470*s*abs(a)));h=int(760*s);x=BAD[i][0]+(540-BAD[i][0])*e;y=BAD[i][1]+(1130-BAD[i][1])*e;g=im.resize((w,h),Image.LANCZOS);c.paste(g,(int(x-w/2),int(y-h/2)),g)
    else:
        c=end.copy()
        for i in range(4):badge(c,i,1,1.1+.06*math.sin(t*6+i))
    p.stdin.write(c.tobytes())
p.stdin.close();assert p.wait()==0
json.dump(dict(week=RANGE,tarot=[TA[n][0] for n in pick],tarot_ids=pick,readings=[f'{i+1}. {TA[n][0].lower()}: {TA[n][1]} {TA[n][2]}' for i,n in enumerate(pick)],animal_days={AN[i]:ad[i] for i in range(12)},sign_days={SG[i]:sd[i] for i in range(12)}),open(f'{O}/facts.json','w'),ensure_ascii=False,indent=1)
print(open(f'{O}/facts.json').read())
