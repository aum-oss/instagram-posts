import json
T=json.load(open('timing.json'))
TEXTS=["Como 3 astronautas voltaram da Lua numa nave quebrada?",
"Abril de 1970. A Apollo 13 leva 3 astronautas para pousar na Lua. Dois dias depois da decolagem, a mais de 300 mil quilômetros da Terra, a viagem parece tranquila.",
"Até que um tanque de oxigênio explode. A nave perde energia, ar e água. E pelo rádio vem a frase que ficou famosa: Houston, tivemos um problema.",
"Sem saída, os 3 se mudam para o módulo lunar, a pequena nave feita para pousar na Lua. Ela vira um bote salva-vidas no espaço. Mas a viagem de volta ainda levaria dias.",
"Para economizar energia, quase tudo é desligado. Dentro da nave, a temperatura cai para perto de 3 graus.",
"Mas o pior ainda estava por vir. A cada respiração, o gás carbônico aumentava. Os filtros do módulo lunar não davam conta, e o ar ia ficando venenoso.",
"Havia filtros de sobra na outra nave. Mas eles eram quadrados, e o encaixe era redondo.",
"Na Terra, os engenheiros juntaram só o que existia a bordo: saco plástico, papelão e fita adesiva. E ditaram pelo rádio, passo a passo, como montar a gambiarra. Os astronautas construíram, e o ar voltou a ficar limpo.",
"Em 17 de abril, a cápsula caiu no Oceano Pacífico. Os 3 voltaram vivos. A missão nunca chegou à Lua. Mas virou o fracasso mais bem-sucedido da história, e um filme com Tom Hanks: Apollo 13. Qual história a gente explica no próximo? Comenta aí."]
SPOKEN={"3":"três","1970.":"milnovecentosesetenta","13":"treze","13.":"treze","300":"trezentos","17":"dezessete"}
def weight(w):
    s=w.strip(".,:;!?")
    k=len(SPOKEN.get(s,SPOKEN.get(w,s)))+2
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
