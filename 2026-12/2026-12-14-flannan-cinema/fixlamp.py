import cv2,numpy as np,sys,subprocess
src,out=sys.argv[1],sys.argv[2]
cap=cv2.VideoCapture(src); fps=cap.get(5); W=int(cap.get(3)); H=int(cap.get(4))
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
cx,cy=485,215; i=0
yy,xx=np.mgrid[0:H,0:W]
while True:
    ok,f=cap.read()
    if not ok: break
    t=i/fps
    if t<3.0:
        x0,y0=int(cx-60),int(cy-60); r=f[y0:y0+120,x0:x0+120]
        h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV)
        m=(((h[:,:,0]>=5)&(h[:,:,0]<=42)&(h[:,:,1]>60)&(h[:,:,2]>120))|(h[:,:,2]>215)).astype(np.uint8)
        n,l,st,c=cv2.connectedComponentsWithStats(m)
        if n>1:
            k=1+np.argmax(st[1:,4]); bx,by,bw,bh,_=st[k]
            # keep component(s) within lantern box
            box=np.zeros_like(m); box[max(by-4,0):by+bh+6,max(bx-4,0):bx+bw+4]=1
            mm=cv2.dilate(m*box,np.ones((7,7),np.uint8))
            rect=np.zeros_like(m); rect[max(by-2,0):by+bh+3,max(bx-3,0):bx+bw+3]=1
            mm=np.maximum(mm,rect)
            cx,cy=x0+bx+bw/2,y0+by+bh/2
            a=cv2.GaussianBlur(mm.astype(np.float32),(0,0),1.5)[...,None]
            dark=np.empty_like(r); dark[:]=(48,46,44)
            # glass hint: slightly lighter vertical bars
            dark=dark.astype(np.float32)
            for xb in range(bx-3,bx+bw+3,7): dark[:,max(xb,0):max(xb,0)+1]=(70,68,66)
            r2=(r*(1-a)+dark*a)
            # desaturate warm residue around lantern
            hh=cv2.cvtColor(np.clip(r2,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
            d2b=((np.arange(120)[:,None]-(by+bh/2))**2+(np.arange(120)[None,:]-(bx+bw/2))**2)
            warm=((hh[:,:,0]>=5)&(hh[:,:,0]<=40)).astype(np.float32)*np.exp(-d2b/(2*14**2))
            hh[:,:,1]*=1-0.8*warm; hh[:,:,2]*=1-0.35*warm
            r2=cv2.cvtColor(hh.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
            # halo attenuation
            d2=((np.arange(120)[:,None]-(by+bh/2))**2+(np.arange(120)[None,:]-(bx+bw/2))**2)
            g=np.exp(-d2/(2*28**2))[...,None]
            r2=r2*(1-0.22*g)
            f[y0:y0+120,x0:x0+120]=np.clip(r2,0,255).astype(np.uint8)
    elif 3.0<=t<6.6:
        x0,y0=680,385; r=f[y0:y0+70,x0:x0+88]
        h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV)
        m=((h[:,:,2]>150)|((h[:,:,0]>=5)&(h[:,:,0]<=42)&(h[:,:,1]>50)&(h[:,:,2]>60))).astype(np.uint8)
        m=cv2.dilate(m,np.ones((5,5),np.uint8))
        a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
        r2=r*(1-a)+np.array([34,32,32])*a
        f[y0:y0+70,x0:x0+88]=np.clip(r2,0,255).astype(np.uint8)
    p.stdin.write(f.tobytes()); i+=1
p.stdin.close(); p.wait()
