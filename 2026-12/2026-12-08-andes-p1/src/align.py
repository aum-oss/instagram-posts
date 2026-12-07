import json,difflib,unicodedata,re
TX=json.load(open('captions_text.json')); W=json.load(open('whisper_words.json')); T=json.load(open('timing.json'))
def n(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]','',w)
cap=[(si,w) for si,t in enumerate(TX) for w in t.split()]
a=[n(w) for _,w in cap]; b=[n(w) for w,_,_ in W]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
tm=[None]*len(cap)
for i,j,k in sm.get_matching_blocks():
    for d in range(k): tm[i+d]=(W[j+d][1],W[j+d][2])
# preencher lacunas por interpolação dentro da fala da cena
for i in range(len(cap)):
    if tm[i] is None:
        p=next((tm[k][1] for k in range(i-1,-1,-1) if tm[k]),0); q=next((tm[k][0] for k in range(i+1,len(cap)) if tm[k]),p+0.4)
        g=[k for k in range(i,len(cap)) if tm[k] is None]; run=1
        k2=i
        while k2+1<len(cap) and tm[k2+1] is None: k2+=1
        L=k2-i+1
        for r in range(L): tm[i+r]=(p+(q-p)*r/L,p+(q-p)*(r+1)/L)
out=[[] for _ in TX]
for (si,w),(s,e) in zip(cap,tm): out[si].append([w,round(s,3),round(e,3)])
json.dump(out,open('words.json','w'),ensure_ascii=False)
miss=sum(1 for x,y in zip(a,b) if False)
print('matched',sum(k for _,_,k in sm.get_matching_blocks()),'of',len(cap))
for sc in out: print(sc[0],sc[-1])
