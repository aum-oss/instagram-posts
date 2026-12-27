import numpy as np, soundfile as sf, json, scipy.signal as ss
SR=48000; TM=json.load(open('timing.json')); T=TM['total']; N=int(T*SR)
v,sr=sf.read('voice.wav',dtype='float32'); v=ss.resample_poly(v,SR,sr)[:N]; v=np.pad(v,(0,N-len(v)))
t=np.arange(N)/SR; rng=np.random.default_rng(3)
def lp(x,f,o=2): b,a=ss.butter(o,f/(SR/2)); return ss.lfilter(b,a,x)
def bp(x,f1,f2): b,a=ss.butter(2,[f1/(SR/2),f2/(SR/2)],'band'); return ss.lfilter(b,a,x)
drone=0.05*(np.sin(2*np.pi*55*t)+0.6*np.sin(2*np.pi*82.4*t+1)+0.4*np.sin(2*np.pi*110.3*t))*(0.7+0.3*np.sin(2*np.pi*0.07*t))
drone+=0.04*lp(rng.normal(0,1,N),180)
eng=0.05*bp(rng.normal(0,1,N),90,400)*(1+0.2*np.sin(2*np.pi*31*t)); eng*=0.6
bed=drone+eng
X=int(0.6*SR); w=np.linspace(0,1,X); bed[:X]=bed[:X]*w+bed[N-X:]*(1-w)  # loop crossfade
bed[N-X:]=bed[N-X:]*(1-w)+bed[:X]*w*0  # tail stays
fx=np.zeros(N)
def add(s,at,g):
    i=int(at*SR); e=min(N,i+len(s)); fx[i:e]+=g*s[:e-i]
def boom(d=2.0):
    n=int(d*SR); tt=np.arange(n)/SR; f=45+60*np.exp(-tt*6)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*2.2)+0.5*lp(rng.normal(0,1,n),300)*np.exp(-tt*5)
def hit(d=0.6):
    n=int(d*SR); tt=np.arange(n)/SR; return (lp(rng.normal(0,1,n),2500)*0.7+np.sin(2*np.pi*90*tt))*np.exp(-tt*9)
def whoosh(d=0.7):
    n=int(d*SR); tt=np.arange(n)/SR; w=np.sin(np.pi*tt/d)**2; return bp(rng.normal(0,1,n),400,3000)*w
def tick():
    n=int(0.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*1400*tt)*np.exp(-tt*30)+0.5*lp(rng.normal(0,1,n),4000)*np.exp(-tt*40)
for a in [21.4,55.4]: add(boom(),a,0.55)
for a in [25.2,56.6]: add(hit(),a,0.45)
for a in [35.3,38.6,40.7,42.8]: add(tick(),a,0.4)
for a in [5.05,9.2,16.0,27.5,35.1,44.0,50.7,59.1,65.5,70.3,75.0]: add(whoosh(),a-0.35,0.18)
env=lp(np.abs(v),8,1); duck=1-0.45*np.clip(env/0.05,0,1)
mix=1.25*v+bed*duck+fx
mix/=max(1,np.abs(mix).max()/0.95)
sf.write('mix.wav',np.stack([mix,mix],1).astype(np.float32),SR)
print('ok',T)
