import sys, math, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
bg_path, out, dur, line1, line2 = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5]
W,H,FPS=1080,1920,30
F='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
def f(w,s): return ImageFont.truetype(F%w,s)
YEL=(255,210,63)
if bg_path=='hudson':
    bg=Image.new('RGB',(W,H),(14,24,44)); d=ImageDraw.Draw(bg)
    for y in range(0,1100): d.line((0,y,W,y),fill=(int(40+y*0.05),int(70+y*0.06),int(110+y*0.05)))
    import random; random.seed(5)
    x=0
    while x<W:
        w_=random.randint(40,110); h_=random.randint(120,520); d.rectangle((x,1100-h_,x+w_,1100),fill=(30,38,56)); x+=w_+random.randint(0,12)
    d.rectangle((0,1100,W,H),fill=(28,52,78))
    for k in range(30): yy=1130+k*26; d.line((random.randint(0,W//2),yy,random.randint(W//2,W),yy),fill=(60,90,120),width=3)
    # avião
    cx,cy=540,1150
    d.ellipse((cx-300,cy-38,cx+300,cy+38),fill=(235,238,242))
    d.polygon([(cx-40,cy),(cx+90,cy),(cx-160,cy+150),(cx-230,cy+150)],fill=(215,220,228))
    d.polygon([(cx+230,cy-20),(cx+300,cy-20),(cx+330,cy-150),(cx+280,cy-150)],fill=(215,220,228))
    bg=bg.filter(ImageFilter.GaussianBlur(2))
else:
    bg=Image.open(bg_path).convert('RGB').filter(ImageFilter.GaussianBlur(6))
bg=Image.blend(bg,Image.new('RGB',(W,H),(6,8,14)),0.45).convert('RGBA')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for i in range(int(round(dur*FPS))):
    t=i/FPS; im=bg.copy(); d=ImageDraw.Draw(im)
    d.rounded_rectangle((W/2-230,250,W/2+230,370),24,fill=YEL)
    d.text((W/2,310),'AMANHÃ',font=f('Black',84),fill=(15,15,20),anchor='mm')
    for k,l in enumerate([line1,line2]):
        fn=f('Black',88); 
        while fn.getlength(l)>W-100: fn=f('Black',fn.size-4)
        d.text((W/2,470+k*105),l,font=fn,fill=(255,255,255),anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    d.text((W/2,1340),'Segue pra não perder!',font=f('Black',72),fill=YEL,anchor='mm',stroke_width=7,stroke_fill=(0,0,0))
    # seta para o botão Seguir real (canto inferior esquerdo)
    b=18*abs(math.sin(t*4)); x0,y0,x1,y1=W/2,1560,250,1730+b
    d.line((x0,y0,x1,y1),fill=(255,255,255),width=16)
    ang=math.atan2(y1-y0,x1-x0)
    for s_ in (-1,1):
        a2=ang+math.pi+s_*0.5; d.line((x1,y1,x1+70*math.cos(a2),y1+70*math.sin(a2)),fill=(255,255,255),width=16)
    d.rounded_rectangle((W/2-230,1430,W/2+230,1520),20,fill=(0,149,246))
    d.text((W/2,1475),'Toca em SEGUIR',font=f('Black',54),fill=(255,255,255),anchor='mm')
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); assert p.wait()==0
