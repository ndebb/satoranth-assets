# KYLAA card lesson cards (4 x 1080x1440). python3 kylaa_lesson.py outdir
# Tarot art: Pamela Colman Smith, 1909, public domain (Wikimedia Commons, Geldard scans).
import sys,os
OUT=sys.argv[1];os.makedirs(OUT,exist_ok=True);T=os.path.dirname(os.path.abspath(__file__))
s=open(T+'/weekly.py').read();a=s.index('# --- facts');b=s.index('# --- drawing');e=s.index('ad,sd=animaldays()')
sys.argv=['x',T+'/weeks/2026-12-28.json',OUT];exec(compile((s[:a]+s[b:e]).replace('os.path.abspath(__file__)',repr(T+'/x')),'weekly','exec'))
C=[('01','THE MAGICIAN','I','마법사 · 魔術師 · 魔术师','Everything he needs','is already on the table.',['You don’t need better timing. Or a better outfit. Or a sign.','You need to text first.'],'You can start this. Say it first.','Sweet words, no plan. Watch what they do.',['You already have','the tools.','You’re just scared','to pick them up.'],'What are you waiting for?',dict(cx=.42,cy=.05,z=1.0)),
('02','THE HIGH PRIESTESS','II','여사제 · 女教皇 · 女祭司','She sits between two pillars','and says nothing.',['You knew before you asked the group chat.','You already know.'],'Your gut is right. Wait and listen.','You’re ignoring a feeling. Write it down.',['Some answers','only come quiet.'],'What do you already know?',dict(cx=.5,cy=0,z=1.0)),
('03','THE EMPRESS','III','여황제 · 女帝 · 皇后','She doesn’t chase.','Things grow around her.',['Stop hunting. Be warm. Stay.','See who comes closer on their own.'],'You’re easy to love. Let it come.','You give and give. Keep some for you.',['Love isn’t a hunt.','It’s a garden.'],'Who’s watering yours?',dict(cx=.49,cy=.12,z=1.4)),
('04','THE EMPEROR','IV','황제 · 皇帝 · 皇帝','Stone throne. Straight back.','Boring?',['He’s the one who says he’ll call at nine.','And calls at nine.'],'Steady love. They show up.','It feels like rules, not love. Say so.',['When everything shakes,','you look for the wall.','Structure is also love.'],'Butterflies or a wall?',dict(cx=.5,cy=.24,z=1.0)),
('06','THE LOVERS','VI','연인 · 恋人 · 恋人','It’s not only romance.','It’s a choice.',['Every yes decides who you want to be.','Not just who you want.'],'A real choice. Choose with your whole heart.','You two want different things. Talk first.',['Choose like it matters.','It does.'],'Who are you when you’re with them?',dict(cx=.51,cy=.29,z=1.4)),
('07','THE CHARIOT','VII','전차 · 戦車 · 战车','One black sphinx, one white.','No reins.',['Your head says no. Your heart says go.','You can still steer.'],'You’re moving. Keep going.','Pulled two ways. Slow down and pick one.',['You don’t need peace','to move.','You need direction.'],'Head or heart tonight?',dict(cx=.5,cy=.06,z=1.0))]
def art(k,w,full=True):
    m=Image.open(f'{T}/lesson_cards/{k}.jpg').convert('RGB');W0,H0=m.size;m=m.crop((int(W0*.035),int(H0*.02),int(W0*.965),int(H0*(.98 if k!='06' else .485))));h=round(w*m.height/m.width);m=m.resize((w,h),Image.LANCZOS)
    c=Image.new('RGBA',(w+20,h+20),(0,0,0,0));d=ImageDraw.Draw(c);d.rounded_rectangle((0,0,w+19,h+19),26,fill=YEL+(255,));a=Image.new('L',(w,h),0);ImageDraw.Draw(a).rounded_rectangle((0,0,w-1,h-1),18,fill=255);c.paste(m,(10,10),a);return c
def para(d,x,y,t,f,w,fill,lh):
    for l in wrap(t,f,w):d.text((x,y),l,font=f,fill=fill,anchor='lt');y+=lh
    return y
for k,n,ro,cj,h1,h2,love,up,rv,q,ask,cr in C:
    key=n.replace('THE ','').replace(' ','_');p=f'{OUT}/KYLAA_{key}_'
    # 1 cover
    c=Image.open(f'{T}/lesson_photos/{k}.jpg').convert('RGB');w=int(min(c.width,c.height*W/H)/cr['z']);h=int(w*H/W);x=int(max(0,min(c.width-w,cr['cx']*c.width-w/2)));y=int(cr['cy']*(c.height-h));c=c.crop((x,y,x+w,y+h)).resize((W,H),Image.LANCZOS)
    a=Image.new('L',(1,H));g=Image.new('RGB',(W,H));qd=ImageDraw.Draw(g)
    for yy in range(H):a.putpixel((0,yy),int(248*max(0,min(1,(yy-770)/140))));t=max(0,min(1,(yy-650)/790));qd.line((0,yy,W,yy),fill=(int(96-62*t),int(34-22*t),int(190-112*t)))
    c.paste(g,mask=a.resize((W,H)));sh=Image.new('L',(W,H),0);sh.paste(LG.split()[3],(W-340,44));c.paste((30,8,70),mask=ImageChops.lighter(sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(230,v*4)),sh.filter(ImageFilter.GaussianBlur(4)).point(lambda v:min(235,v*2))));c.paste(LG,(W-340,44),LG);r=art(k,196).rotate(-7,expand=True,resample=Image.BICUBIC);c.paste(r,(W-r.width-34,800-r.height),r);d=ImageDraw.Draw(c)
    f=fit(A,n,W-120,200);d.text((58,1000),n,font=f,fill=YEL,anchor='ls');d.text((60,1026),cj,font=fit(CJ,cj,W-120,44),fill=WHITE,anchor='lt');d.text((60,1092),f'TAROT IN LOVE · {ro}',font=B(36),fill=LAV,anchor='lt')
    d.text((60,1152),h1,font=fit(A,h1,W-120,66),fill=WHITE,anchor='lt');f=fit(A,h2,W-164,66);w=f.getlength(h2);d.rectangle((60,1238,104+w,1322),fill=YEL);d.text((82,1280),h2,font=f,fill=INK,anchor='lm')
    d.text((60,1360),'read by KYLAA, your AI witch',font=B(32),fill=LAV,anchor='lm');d.text((60,1402),'This post is for information only.',font=RG(24),fill=LAV,anchor='lm');strip(d);c.save(p+'1.jpg',quality=93)
    # 2 meaning
    c=bg();c.paste(LG,(W-340,44),LG);d=ImageDraw.Draw(c);d.text((60,150),n,font=fit(A,n,W-120,110),fill=YEL,anchor='lt');r=art(k,410);c.paste(r,(60,300 if k!='06' else 450),r);x=560;y=310
    d.text((x,y),'IN LOVE',font=A(54),fill=YEL,anchor='lt');y=para(d,x,y+90,love[0],RG(44),W-60-x,WHITE,58)+24;para(d,x,y,love[1],B(48),W-60-x,YEL,62)
    for i,(z,t) in enumerate((('UPRIGHT ↑',up),('REVERSED ↓',rv))):
        y=1072+i*150;d.rounded_rectangle((60,y,W-60,y+136),24,fill=(58,24,126));d.rectangle((60,y+18,70,y+118),fill=YEL);d.text((100,y+20),z.split()[0],font=A(38),fill=YEL,anchor='lt');d.text((100,y+76),t,font=fit(RG,t,W-220,40),fill=WHITE,anchor='lt')
    d.text((60,1396),'Card art: Pamela Colman Smith, 1909 (public domain)',font=RG(24),fill=LAV,anchor='lm');strip(d);c.save(p+'2.jpg',quality=93)
    # 3 line
    c=bg();c.paste(LG,(W-340,44),LG);d=ImageDraw.Draw(c);z=min(fit(A,l,W-120,150).size for l in q);y=720-(len(q)*z*1.28)/2
    for i,l in enumerate(q):d.text((60,y+i*z*1.28),l,font=A(z),fill=YEL if i>=len(q)-(2 if len(q)==4 else 1) else WHITE,anchor='lt')
    d.text((60,1290),ask,font=fit(B,ask,W-120,54),fill=WHITE,anchor='lm');d.text((60,1360),'KYLAA',font=A(44),fill=LAV,anchor='lm');strip(d);c.save(p+'3.jpg',quality=93)
    # 4 link
    c=Image.open(f'{T}/card_back.png').convert('RGBA');bk=c.resize((380,603),Image.LANCZOS);c=bg();c.paste(LG,(W-340,44),LG)
    for ang,ox in((14,150),(0,350),(-14,520)):r=bk.rotate(ang,expand=True,resample=Image.BICUBIC);c.paste(r,(ox-(r.width-380)//2,200+(abs(ang)*3)-(r.height-603)//2),r)
    d=ImageDraw.Draw(c);d.text((60,960),'Curious about',font=A(130),fill=WHITE,anchor='lt');d.text((60,1105),'your fate?',font=A(130),fill=WHITE,anchor='lt');f=A(80);w=f.getlength('LINK IN BIO');d.rectangle((60,1268,120+w,1376),fill=YEL);d.text((90,1322),'LINK IN BIO',font=f,fill=INK,anchor='lm');strip(d);c.save(p+'4.jpg',quality=93)
