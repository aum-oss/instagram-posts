import math, numpy as np
SZ=2000.0; HN=1025
PEAKS=[(-350,250,430,170),(380,320,480,180),(0,680,620,230),(-620,-80,380,200),(620,-40,400,210),(-220,-520,320,200),(320,-560,340,220),(0,-860,420,300),(-700,500,520,220),(720,560,500,220)]
def base(x,y):
    z=0.10*y+240*(1-np.exp(-(x/230.0)**2))
    for px,py,h,r in PEAKS: z=z+h*np.exp(-((x-px)**2+(y-py)**2)/(2*r*r))
    return z
def build():
    from PIL import Image
    rng=np.random.default_rng(7)
    def vn(cells):
        a=rng.random((cells+1,cells+1)).astype(np.float32)
        return np.asarray(Image.fromarray(a,mode='F').resize((HN,HN),Image.BICUBIC))
    x=np.linspace(-SZ/2,SZ/2,HN); X,Y=np.meshgrid(x,x)   # [row=y, col=x]
    B=base(X,Y)
    hill=np.clip((B-60)/200,0,1)  # mais rugoso nas encostas
    n=(vn(12)-0.5)*70*hill+(vn(40)-0.5)*22*(0.3+hill)+(vn(140)-0.5)*5
    # vale da geleira suave perto do local da queda
    r=np.hypot(X,Y); flat=np.clip((r-60)/200,0,1)
    HM=B+n*flat
    np.save('hm.npy',HM.astype(np.float32))
_HM=None
def H(x,y):
    global _HM
    if _HM is None: _HM=np.load('/home/claude/and1/hm.npy')
    u=(x+SZ/2)/SZ*(HN-1); v=(y+SZ/2)/SZ*(HN-1)
    u=min(max(u,0),HN-1.001); v=min(max(v,0),HN-1.001)
    i,j=int(v),int(u); fu,fv=u-j,v-i
    a=_HM[i,j]*(1-fu)+_HM[i,j+1]*fu; b=_HM[i+1,j]*(1-fu)+_HM[i+1,j+1]*fu
    return float(a*(1-fv)+b*fv)
