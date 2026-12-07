import numpy as np
from PIL import Image
exec(open('hfun.py').read()); build()
HM=np.load('hm.npy'); N=4096
Z=np.asarray(Image.fromarray(HM,mode='F').resize((N,N),Image.BICUBIC))
gy,gx=np.gradient(Z,SZ/N); sl=np.hypot(gx,gy)
rng=np.random.default_rng(3)
def vn(c):
    a=rng.random((c+1,c+1)).astype(np.float32); return np.asarray(Image.fromarray(a,mode='F').resize((N,N),Image.BICUBIC))
nz=0.5*vn(60)+0.3*vn(250)+0.2*vn(900)
rock=np.clip((sl-1.35+0.5*(nz-0.5))*3.5,0,1)
snow=np.array([0.92,0.95,0.99])[None,None,:]*(0.92+0.08*nz[...,None])
rk=np.array([0.28,0.29,0.32])[None,None,:]*(0.75+0.5*vn(400)[...,None])
img=snow*(1-rock[...,None])+rk*rock[...,None]
img=img[::-1]  # linha 0 = y máximo (topo da imagem)
Image.fromarray((img.clip(0,1)*255).astype(np.uint8)).save('tex/terrain.jpg',quality=92)
print(rock.mean())
