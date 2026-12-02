import json
T=json.load(open('timing.json'))
TEXTS=["Como uma quadrilha levou 164 milhões de reais do Banco Central sem dar um único tiro?",
"Fortaleza, abril de 2005. Uma casa na Rua 25 de Março, no centro, vira uma empresa de grama sintética. O vaivém de caminhões e a terra saindo pareciam só obra.",
"Durante uns 3 meses, a quadrilha cava à mão um túnel de 80 metros até o subsolo do Banco Central, com escoras de madeira, luz, ventilação e até ar-condicionado.",
"No fim de semana de 6 e 7 de agosto, com o banco fechado, eles furam o piso da caixa-forte.",
"E levam cerca de 164 milhões de reais em notas de 50. Umas 3,5 toneladas de dinheiro, puxadas em bacias pelo túnel.",
"O furto só é descoberto na segunda-feira, quando os funcionários chegam e encontram um buraco no chão do cofre.",
"E aqui está o detalhe: eles só pegaram notas de 50 que já tinham circulado, então era quase impossível rastrear o dinheiro. Até hoje, só uns 20 milhões foram recuperados.",
"Essa história virou o filme Assalto ao Banco Central. Você acha que esse dinheiro ainda está escondido por aí? Comenta aí."]
SPOKEN={"164":"centoesessentaequatro","2005":"doismilecinco","25":"vinteecinco","3":"três","80":"oitenta","6":"seis","7":"sete","50":"cinquenta","3,5":"trêsemeia","20":"vinte"}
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
