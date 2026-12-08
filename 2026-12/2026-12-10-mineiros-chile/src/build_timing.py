import numpy as np, wave, json
from scipy.signal import resample_poly
segs=[];SR=None;NS=8
for i in range(1,NS+1):
    w=wave.open(f'narr/n{i}.wav'); SR=w.getframerate(); ch=w.getnchannels()
    a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)
    if ch>1: a=a.reshape(-1,ch).mean(1)
    idx=np.where(np.abs(a)>600)[0]; a=a[max(0,idx[0]-200):idx[-1]+400]; segs.append(a)
FOLLOW=2.0
s=wave.open('/home/claude/follow/short_n.wav'); fa=np.frombuffer(s.readframes(s.getnframes()),np.int16).astype(np.float32); fa=resample_poly(fa,SR,s.getframerate())[:int((FOLLOW-0.05)*SR)]
out=[];scenes=[];speech=[];t=0
for k,a in enumerate(segs):
    pre=0.12 if k==0 else (0.05 if k==6 else 0.25); post=0.2 if k==0 else (0.05 if k==5 else (0.35 if k<NS-1 else 2.0))
    d=len(a)/SR; scenes.append([round(t,3),round(pre+d+post,3)]); speech.append([round(t+pre,3),round(t+pre+d,3)])
    out+=[np.zeros(int(pre*SR)),a,np.zeros(int(post*SR))]; t+=pre+d+post
    if k==0:
        g=np.zeros(int(FOLLOW*SR)); g[int(0.05*SR):int(0.05*SR)+len(fa)]=fa*0.9; out.append(g); fol=[round(t,3),FOLLOW]; t+=FOLLOW
v=np.concatenate(out).clip(-32768,32767).astype(np.int16)
w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(v.tobytes());w.close()
json.dump({'scenes':scenes,'speech':speech,'follow':fol,'total':round(len(v)/SR,3)},open('timing.json','w'))
print([round(x[0],1) for x in scenes],fol,round(len(v)/SR,2))
