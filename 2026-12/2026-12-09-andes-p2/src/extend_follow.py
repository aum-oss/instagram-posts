import json,wave,numpy as np,sys
from scipy.signal import resample_poly
D=sys.argv[1]; EXTRA=0.8
T=json.load(open(f'{D}/timing.json')); WD=json.load(open(f'{D}/words.json'))
if T.get('shift'): print('já aplicado'); sys.exit()
f0,fd=T['follow']; cut=f0+fd
sh=lambda x: x+EXTRA if x>=cut-1e-6 else x
T['scenes']=[[sh(a),d] for a,d in T['scenes']]; T['speech']=[[sh(a),sh(b)] for a,b in T['speech']]
T['follow']=[f0,fd+EXTRA]; T['total']=T['total']+EXTRA; T['shift']=EXTRA; T['src_follow_end']=cut
WD=[[[w,sh(a),sh(b)] for w,a,b in sc] for sc in WD]
json.dump(T,open(f'{D}/timing.json','w')); json.dump(WD,open(f'{D}/words.json','w'),ensure_ascii=False)
w=wave.open(f'{D}/voice.wav'); sr=w.getframerate(); v=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
s=wave.open('/home/claude/follow/short_n.wav'); a=np.frombuffer(s.readframes(s.getnframes()),np.int16).astype(np.float32)
a=resample_poly(a,sr,s.getframerate())
i=int(cut*sr); v=np.concatenate([v[:i],np.zeros(int(EXTRA*sr)),v[i:]])
j=int((f0+0.05)*sr); a=a[:int((fd+EXTRA-0.05)*sr)]; v[j:j+len(a)]+=a*0.9
w2=wave.open(f'{D}/voice.wav','wb'); w2.setnchannels(1); w2.setsampwidth(2); w2.setframerate(sr); w2.writeframes(v.clip(-32768,32767).astype(np.int16).tobytes()); w2.close()
print('ok',T['follow'],T['total'])
