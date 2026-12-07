import json,re,sys,unicodedata
from faster_whisper import WhisperModel
CAP=json.load(open('captions_text.json'))  # texto com grafia correta por cena
T=json.load(open('timing.json'))
m=WhisperModel('small',device='cpu',compute_type='int8')
import wave,numpy as np
w=wave.open('voice.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
import scipy.signal as ss
a=ss.resample_poly(a,16000,w.getframerate()).astype(np.float32)
segs,_=m.transcribe(a,language='pt',word_timestamps=True,vad_filter=False,initial_prompt='Old Christians, Cordilheira dos Andes, Força Aérea Uruguaia, Nando Parrado, Roberto Canessa, Sergio Catalán.')
W=[(w.word.strip(),w.start,w.end) for s in segs for w in s.words]
json.dump(W,open('whisper_words.json','w'),ensure_ascii=False)
print(' '.join(w for w,_,_ in W))
