import numpy as np, soundfile as sf, json, subprocess
SR=24000
PRE={2:0.35,3:0.55,4:0.5,5:0.4,6:0.45,7:0.55,8:0.55,9:0.45,10:0.55,11:0.45}
out=[];sp=[];t=0.0
for i in range(1,12):
    a,sr=sf.read(f'narr/n{i}.wav',dtype='float32')
    if a.ndim>1:a=a.mean(1)
    if sr!=SR:
        import scipy.signal as ss;a=ss.resample_poly(a,SR,sr)
    # trim silence
    th=0.01;idx=np.where(np.abs(a)>th)[0];a=a[max(0,idx[0]-200):idx[-1]+1200]
    gap=np.zeros(int(PRE[i]*SR),np.float32) if i>1 else np.zeros(int(0.10*SR),np.float32)
    out+= [gap,a]; t+=len(gap)/SR; sp.append([round(t,3),round(t+len(a)/SR,3)]); t+=len(a)/SR
tail=np.zeros(int(0.12*SR),np.float32);out.append(tail);t+=0.12
v=np.concatenate(out);sf.write('voice.wav',v,SR)
json.dump(dict(speech=sp,total=round(t,3)),open('timing.json','w'))
print(sp,round(t,2))
