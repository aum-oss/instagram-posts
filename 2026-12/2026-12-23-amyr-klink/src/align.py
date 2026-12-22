import json,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
TM=json.load(open('timing.json'));CT=json.load(open('captions_text.json'))
v,sr=sf.read('voice.wav',dtype='float32')
m=WhisperModel('small',device='cpu',compute_type='int8')
out=[]
for i,(a,b) in enumerate(TM['speech']):
    seg=v[int(a*sr):int(b*sr)]
    import scipy.signal as ss; s16=ss.resample_poly(seg,16000,sr).astype(np.float32)
    r,_=m.transcribe(s16,language='pt',word_timestamps=True,initial_prompt=CT[i])
    ww=[w for s in r for w in s.words]
    cw=CT[i].split()
    # piecewise: map caption words onto whisper timeline by cumulative char fraction
    if ww:
        wt=[(w.start+a,w.end+a,len(w.word.strip())) for w in ww]
        tot=sum(x[2] for x in wt); cum=np.cumsum([0]+[x[2] for x in wt])/tot
        def tmap(f):
            j=min(np.searchsorted(cum,f,side='right')-1,len(wt)-1)
            s,e,l=wt[j]; fr=(f-cum[j])/max(1e-6,cum[j+1]-cum[j]); return s+(e-s)*min(1,fr)
    else:
        tmap=lambda f:a+(b-a)*f
    L=[len(w) for w in cw];C=np.cumsum([0]+L)/sum(L)
    res=[(w,round(float(tmap(C[k])),3),round(float(tmap(C[k+1])),3)) for k,w in enumerate(cw)]
    print(i+1,len(ww),len(cw),' '.join(x.word.strip() for x in ww)[:90])
    out.append(res)
json.dump(out,open('words.json','w'),ensure_ascii=False)
