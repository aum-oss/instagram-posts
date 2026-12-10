import cv2, numpy as np, subprocess, math
W,H,F=1080,1920,30
src='/mnt/user-data/outputs/palmeiras-triplice/palmeiras-%d.png'
dur=[3.6,3.0,3.0,3.0,3.2,3.2,3.0,4.5]
slides=[cv2.imread(src%i) for i in range(1,9)]
bgs=[]
for s in slides:
    b=cv2.resize(s,(W//8,int(1440*W/1080)//8)); b=cv2.resize(b,(W,1920*1)) if False else cv2.resize(b,(W//8,H//8))
    b=cv2.GaussianBlur(b,(0,0),4); b=cv2.resize(b,(W,H)); bgs.append((b*0.45).astype(np.uint8))
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','out.tmp.mp4'],stdin=subprocess.PIPE)
for k,(s,bg,d) in enumerate(zip(slides,bgs,dur)):
    n=int(d*F)
    for i in range(n):
        t=i/F
        e=ease(t/0.3)
        sc=(1.10-0.10*e)*(1+0.04*t/d)   # slam in, then slow push
        sh=int(math.sin(t*60)*10*(1-e)) # small shake at impact
        w=int(1080*sc); h=int(1440*sc)
        im=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
        fr=bg.copy()
        x0=(W-w)//2+sh; y0=(H-h)//2
        xs,ys=max(0,-x0),max(0,-y0); xd,yd=max(0,x0),max(0,y0)
        ww=min(w-xs,W-xd); hh=min(h-ys,H-yd)
        fr[yd:yd+hh,xd:xd+ww]=im[ys:ys+hh,xs:xs+ww]
        if k>0 and t<0.12:
            a=0.7*(1-t/0.12); fr=cv2.addWeighted(fr,1-a,np.full_like(fr,255),a,0)
        p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
import os; os.replace('out.tmp.mp4','palmeiras-triplice-coroa.mp4')
