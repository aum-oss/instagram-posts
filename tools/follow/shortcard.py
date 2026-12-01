import sys, math, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
bg_path, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
W,H,FPS=1080,1920,30
F='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
def f(w,s): return ImageFont.truetype(F%w,s)
YEL=(255,210,63); BLUE=(0,149,246)
bg=Image.open(bg_path).convert('RGB').filter(ImageFilter.GaussianBlur(8))
bg=Image.blend(bg,Image.new('RGB',(W,H),(6,8,14)),0.5).convert('RGBA')
logo=Image.open('/home/claude/instagram-posts/tools/logo_nomad.png').convert('RGBA'); s=220/logo.height; logo=logo.resize((int(logo.width*s),220))
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for i in range(int(round(dur*FPS))):
    t=i/FPS; im=bg.copy(); d=ImageDraw.Draw(im)
    im.alpha_composite(logo,((W-logo.width)//2,560))
    d.text((W/2,900),'SEGUE O PERFIL!',font=f('Black',110),fill=YEL,anchor='mm',stroke_width=8,stroke_fill=(0,0,0))
    sc=1+0.06*math.sin(t*8); bw,bh=int(480*sc),int(120*sc); bx=(W-bw)//2; by=1020
    d.rounded_rectangle((bx,by,bx+bw,by+bh),26,fill=BLUE); d.text((W/2,by+bh/2),'+  Seguir',font=f('Black',int(60*sc)),fill=(255,255,255),anchor='mm')
    b=16*abs(math.sin(t*5)); x0,y0,x1,y1=W/2,1200,250,1720+b
    d.line((x0,y0,x1,y1),fill=(255,255,255),width=16); ang=math.atan2(y1-y0,x1-x0)
    for s_ in (-1,1):
        a2=ang+math.pi+s_*0.5; d.line((x1,y1,x1+70*math.cos(a2),y1+70*math.sin(a2)),fill=(255,255,255),width=16)
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); assert p.wait()==0
