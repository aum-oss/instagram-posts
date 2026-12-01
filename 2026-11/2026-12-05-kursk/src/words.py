import json
T=json.load(open('timing.json'))
TEXTS=["Por que a Rússia recusou ajuda enquanto seus marinheiros estavam presos no fundo do mar?",
"Agosto de 2000, mar de Barents. O Kursk, um dos maiores submarinos do mundo, participa de um grande exercício militar com 118 homens a bordo.",
"Um torpedo de treino com defeito explode dentro do submarino.",
"Pouco mais de 2 minutos depois, outros torpedos explodem. Sensores na Noruega registram a explosão como um terremoto. O Kursk vai parar no fundo, a 108 metros.",
"No último compartimento, na traseira, 23 marinheiros estão vivos, no escuro e no frio.",
"Reino Unido e Noruega oferecem ajuda. A Rússia recusa e tenta sozinha com minissubmarinos, que falham várias vezes.",
"Só 4 dias depois do acidente, sob pressão do mundo, a Rússia aceita ajuda.",
"No nono dia, mergulhadores noruegueses abrem a escotilha, coisa que a Rússia não tinha conseguido. Lá dentro, ninguém mais estava vivo.",
"A investigação concluiu que os 23 morreram poucas horas depois do acidente, ainda no primeiro dia. Um bilhete escrito no escuro por um deles contou o que aconteceu ali dentro.",
"Essa história virou o filme Kursk, com Colin Firth. Você acha que eles teriam se salvado se a Rússia aceitasse ajuda logo? Comenta aí."]
SPOKEN={"2000":"doismil","118":"centoedezoito","2":"dois","108":"centoeoito","23":"vinteetrês","4":"quatro"}
def weight(w):
    s=w.strip(".,:;!?")
    k=len(SPOKEN.get(s,s))+2
    if w[-1] in ".!?": k+=6
    elif w[-1] in ",:": k+=3
    return k
out=[]
for txt,(a,b) in zip(TEXTS,T["speech"]):
    ws=txt.split();wt=[weight(w) for w in ws];tot=sum(wt)-6;t=a;sc=[]
    for w,k in zip(ws,wt):
        d=(b-a)*k/tot;sc.append([w,round(t,3),round(t+d,3)]);t+=d
    out.append(sc)
json.dump(out,open('words.json','w'),ensure_ascii=False)
