import json
T=json.load(open('timing.json'))
TEXTS=["Como um piloto pousou um avião com 155 pessoas no meio de um rio em Nova York, e ninguém morreu?",
"15 de janeiro de 2009, 15h24, aeroporto LaGuardia. O voo 1549 da US Airways, um Airbus A320, decola com 150 passageiros e 5 tripulantes.",
"Menos de 2 minutos depois, a uns 850 metros de altura, o avião bate num bando de gansos. Os 2 motores param.",
"O comandante Chesley Sully Sullenberger tem poucos segundos. A torre oferece voltar para LaGuardia ou ir para outro aeroporto, mas ele calcula que não chega. A resposta pelo rádio: Vamos pousar no Hudson.",
"208 segundos depois da batida, o avião desce planando entre os prédios de Manhattan e toca a água gelada, a cerca de 5 graus, sem se partir.",
"Os passageiros saem para as asas e para os botes. Em minutos, as balsas que cruzam o rio chegam e começam a puxar as pessoas da água. Sully percorre a cabine 2 vezes para ter certeza de que não ficou ninguém.",
"Depois, os investigadores disseram que, em simulador, dava para voltar ao aeroporto. Mas os pilotos de teste viraram na hora, sem nenhum segundo para pensar. Quando acrescentaram 35 segundos de reação humana, todas as simulações caíram antes da pista. A decisão do Sully salvou as 155 pessoas.",
"A história virou o filme Sully, O Herói do Rio Hudson, com Tom Hanks. E você, teria confiado no Sully? Comenta aí."]
SPOKEN={"155":"centoecinquentaecinco","15":"quinze","2009":"doismilenove","15h24":"quinzeevinteequatro","1549":"milquinhentosequarentaenove","A320":"atrezentosevinte","150":"centoecinquenta","5":"cinco","2":"dois","850":"oitocentosecinquenta","208":"duzentoseoito","35":"trintaecinco","US":"iuesse"}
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
