import sys,json
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/satoranth-assets/tools/weekly/fonts/'
LEMON=(232,255,0)
def patch(src,dst,label,names,witch):
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
    for y in range(1338,1426):
        d.line([(0,y),(1080,y)],fill=im.getpixel((1050,y)))
    fl=ImageFont.truetype(F+'Inter-Bold.otf',24); lw=d.textlength(label,font=fl)+16
    txt=' · '.join(names); s=42
    while True:
        fn=ImageFont.truetype(F+'Anton-Regular.ttf',s)
        if d.textlength(txt,font=fn)<=960-lw or s<=26: break
        s-=1
    d.text((60,1370),label,font=fl,fill=(255,255,255),anchor='lm')
    d.text((60+lw,1368),txt,font=fn,fill=LEMON,anchor='lm')
    d.text((60,1408),f'read by {witch}, your AI witch  ·  This post is for information only.',font=ImageFont.truetype(F+'Inter-Regular.otf',21),fill=(214,196,255),anchor='lm')
    im.save(dst,quality=95,subsampling=0)
if __name__=='__main__':
    for a in json.load(open(sys.argv[1])): patch(*a)
