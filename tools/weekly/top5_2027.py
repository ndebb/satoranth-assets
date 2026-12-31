# NAMO's pick: 5 luckiest day masters in 2027 (丁未). Ranking by day master only, using the ten-god of the
# year stem 丁 and of the main hidden stem 己 of 未 (analyst prompt rules A and B). Run: python3 top5_2027.py OUTDIR
import sys,os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
CJKF='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
A=lambda z:ImageFont.truetype(D+'/fonts/Anton-Regular.ttf',z); R=lambda z:ImageFont.truetype(D+'/fonts/Inter-Regular.otf',z)
B=lambda z:ImageFont.truetype(D+'/fonts/Inter-Bold.otf',z); CJ=lambda z:ImageFont.truetype(CJKF,z,index=1)
W,H=1080,1440; LEMON=(232,255,0); LILAC=(214,196,255); WHITE=(255,255,255); PANEL=(59,24,126)
def bg():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(28+60*t),int(8+20*t),int(67+105*t)))
    return im
def logo(im):
    lg=Image.open(D+'/logo.png').convert('RGBA'); lg=lg.resize((330,int(330*lg.height/lg.width))); im.paste(lg,(W-330-40,36),lg)
def bar(im):
    d=ImageDraw.Draw(im); d.rectangle((0,H-12,W//2,H),fill=LEMON); d.rectangle((W//2,H-12,W,H),fill=(140,82,255))
def fit(d,txt,fn,size,maxw):
    while d.textlength(txt,font=fn(size))>maxw: size-=2
    return fn(size)
FOOT='read by NAMO, your AI witch  ·  This post is for information only.'
# 1 cover
im=Image.open(D+'/photos/namo_1.jpg').convert('RGB'); s=W/im.width; im=im.resize((W,int(im.height*s))).crop((0,60,W,60+H))
ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
for y in range(760,H):
    t=min(1,(y-760)/170); od.line([(0,y),(W,y)],fill=(52,16,120,int(255*t)))
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im); logo(im)
d.text((60,880),'5 LUCKIEST',font=A(150),fill=LEMON); d.text((60,1040),'DAY MASTERS',font=A(150),fill=LEMON)
d.text((60,1212),'2027 운 좋은 일간 · 2027年の日干 · 丁未年',font=CJ(40),fill=WHITE)
d.text((60,1272),"NAMO'S PICK FOR THE YEAR OF THE FIRE GOAT",font=B(30),fill=LILAC)
t='Is yours on the list?'; f=A(58); w=d.textlength(t,font=f); d.rectangle((60,1318,60+w+40,1392),fill=LEMON); d.text((80,1355),t,font=f,fill=(40,12,90),anchor='lm')
d.text((60,1410),FOOT,font=R(21),fill=LILAC,anchor='lm'); bar(im); im.save(OUT+'/NAMO_TOP5_2027_1.jpg',quality=95,subsampling=0)
def row(d,top,n,han,name,kr,why,h=250):
    d.rounded_rectangle((60,top,1020,top+h),radius=28,fill=PANEL); d.rectangle((60,top+34,71,top+h-34),fill=LEMON)
    d.text((105,top+h/2),str(n),font=A(150),fill=LEMON,anchor='lm')
    d.text((210,top+78),name,font=fit(d,name,A,84,560),fill=LEMON,anchor='lm')
    d.text((985,top+78),han+' '+kr,font=CJ(46),fill=LILAC,anchor='rm')
    d.text((210,top+172),why,font=fit(d,why,R,40,770),fill=WHITE,anchor='lm')
def head(title,sub):
    im=bg(); d=ImageDraw.Draw(im); logo(im)
    d.text((60,170),title,font=A(150),fill=LEMON); d.text((62,356),sub,font=B(40),fill=WHITE); return im,d
# 2
im,d=head("NAMO'S PICK",'Luckiest day masters in 2027')
row(d,470,1,'庚','GYEONGGEUM','경금','Your work gets seen. Help shows up.')
row(d,746,2,'壬','IMSU','임수','Money and a title, in the same year.')
row(d,1022,3,'乙','EULMOK','을목','What you make starts to pay.')
d.text((60,1330),'Ranked by day master only. Your full chart can change it.',font=R(26),fill=LILAC,anchor='lm'); bar(im); im.save(OUT+'/NAMO_TOP5_2027_2.jpg',quality=95,subsampling=0)
# 3
im,d=head("NAMO'S PICK",'Luckiest day masters in 2027')
row(d,470,4,'甲','GAPMOK','갑목','You say it out loud. It pays.')
row(d,746,5,'戊','MUTO','무토','Someone has your back this year.')
d.rounded_rectangle((60,1022,1020,1290),radius=28,fill=LEMON)
d.text((100,1072),'GO SLOW IN 2027',font=A(56),fill=(40,12,90),anchor='lm')
d.text((100,1146),'辛 Singeum · 己 Gito · 癸 Gyesu · 丙 Byeonghwa',font=CJ(36),fill=(40,12,90),anchor='lm')
d.text((100,1222),"Rest more this year. Be kind to yourself.",font=B(38),fill=(40,12,90),anchor='lm')
d.text((60,1330),'Ranked by day master only. Your full chart can change it.',font=R(26),fill=LILAC,anchor='lm'); bar(im); im.save(OUT+'/NAMO_TOP5_2027_3.jpg',quality=95,subsampling=0)
# 4
im=bg(); d=ImageDraw.Draw(im); logo(im)
d.text((60,300),"DON'T KNOW",font=A(150),fill=LEMON); d.text((60,470),'YOURS?',font=A(150),fill=LEMON)
d.text((62,690),'Your day master comes from',font=R(50),fill=WHITE); d.text((62,756),'the day you were born.',font=R(50),fill=WHITE)
t='Curious about your fate?'; f=A(72); w=d.textlength(t,font=f); d.rectangle((60,900,60+w+48,1000),fill=LEMON); d.text((84,950),t,font=f,fill=(40,12,90),anchor='lm')
d.text((62,1070),'Link in bio.',font=B(60),fill=WHITE); d.text((62,1160),'NAMO reads your full chart.',font=R(40),fill=LILAC)
bar(im); im.save(OUT+'/NAMO_TOP5_2027_4.jpg',quality=95,subsampling=0)
