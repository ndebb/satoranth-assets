import sys
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/satoranth-assets/tools/weekly/fonts/'
LEMON=(232,255,0)
def bg_fill(im,box):
    # repaint a strip with the vertical background gradient sampled at x=30
    x0,y0,x1,y1=box
    for y in range(y0,y1):
        c=im.getpixel((30,y)); ImageDraw.Draw(im).line([(x0,y),(x1,y)],fill=c)
def row(im,top,name,date,fact):
    d=ImageDraw.Draw(im)
    col=im.getpixel((500,top+12))
    d.rounded_rectangle((60,top,1020,top+242),radius=28,fill=col)
    d.rectangle((60,top+34,71,top+207),fill=LEMON)
    size=112; f=ImageFont.truetype(F+'Anton-Regular.ttf',size)
    fd=ImageFont.truetype(F+'Inter-Bold.otf',31)
    dw=d.textlength(date,font=fd)
    while d.textlength(name,font=f)>983-dw-105-40: size-=2; f=ImageFont.truetype(F+'Anton-Regular.ttf',size)
    d.text((105,top+92),name,font=f,fill=LEMON,anchor='lm')
    d.text((983,top+92),date,font=fd,fill=(200,180,255),anchor='rm')
    d.text((105,top+190),fact,font=ImageFont.truetype(F+'Inter-Regular.otf',43),fill=(255,255,255),anchor='lm')
def plus(im,text):
    bg_fill(im,(40,1280,1040,1345))
    d=ImageDraw.Draw(im); s=38; f=ImageFont.truetype(F+'Inter-Bold.otf',s)
    while d.textlength(text,font=f)>960: s-=1; f=ImageFont.truetype(F+'Inter-Bold.otf',s)
    d.text((62,1312),text,font=f,fill=(255,255,255),anchor='lm')
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB')
if 'GEMINI' in src:
    row(im,738,'Donald Trump','Jun 14, 1946','Shares a birthday with Tzuyu.')
    plus(im,'+ Kendrick Lamar, Angelina Jolie, Natalie Portman')
else:
    plus(im,'+ Donald Trump, SUGA, Tom Holland')
im.save(dst,quality=95,subsampling=0)
