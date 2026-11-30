import sys, math, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
bg_path, out, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
W,H,FPS=1080,1920,30
F='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
def f(w,s): return ImageFont.truetype(F%w,s)
bg=Image.open(bg_path).convert('RGB').filter(ImageFilter.GaussianBlur(18))
dark=Image.new('RGB',(W,H),(8,10,16)); bg=Image.blend(bg,dark,0.62).convert('RGBA')
logo=Image.open('/home/claude/instagram-posts/tools/logo_nomad.png').convert('RGBA')
s=300/logo.height; logo=logo.resize((int(logo.width*s),300),Image.LANCZOS)
YEL=(255,210,63); BLUE=(0,149,246)
def ctext(d,y,t,fnt,fill):
    d.text((W/2,y),t,font=fnt,fill=fill,anchor='mm')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
N=int(round(dur*FPS))
for i in range(N):
    t=i/FPS; a=min(1,t/0.25)
    im=bg.copy(); d=ImageDraw.Draw(im)
    # logo em círculo
    cx,cy=W//2,560; r=190
    ring=Image.new('RGBA',(2*r+24,2*r+24),(0,0,0,0)); rd=ImageDraw.Draw(ring)
    rd.ellipse((0,0,2*r+23,2*r+23),fill=YEL+(255,)); rd.ellipse((10,10,2*r+13,2*r+13),fill=(20,22,28,255))
    im.alpha_composite(ring,(cx-r-12,cy-r-12))
    im.alpha_composite(logo,(cx-logo.width//2,cy-logo.height//2))
    ctext(d,860,'@digitalnomad2050',f('Bold',54),(235,235,240))
    ctext(d,1000,'JÁ SEGUE O PERFIL?',f('Black',92),YEL)
    for k,l in enumerate(['Cada seguidor ajuda o canal','a crescer e a trazer','vídeos ainda melhores.']):
        ctext(d,1120+k*70,l,f('Medium',54),(240,240,240))
    # botão seguir pulsando + "toque"
    sc=1+0.06*math.sin(t*6)
    bw,bh=int(520*sc),int(130*sc); bx,by=(W-bw)//2,1420
    d.rounded_rectangle((bx,by,bx+bw,by+bh),28,fill=BLUE)
    ctext(d,by+bh/2,'+  Seguir',f('Black',int(64*sc)),(255,255,255))
    hx=W//2+150; hy=by+bh+20+int(14*abs(math.sin(t*3)))
    d.ellipse((hx-34,hy-34,hx+34,hy+34),outline=(255,255,255),width=6)
    ctext(d,1700,'Agora, a história 👇' if False else 'Agora, a história:',f('Bold',48),(200,200,210))
    p.stdin.write(im.convert('RGB').tobytes())
p.stdin.close(); assert p.wait()==0
