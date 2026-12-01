import json
T=json.load(open('timing.json'))
TEXTS=["Como um pó que brilhava no escuro contaminou uma cidade inteira no Brasil?",
"Goiânia, setembro de 1987. Uma clínica de radioterapia fecha e deixa para trás um aparelho pesado, de chumbo, no meio dos escombros.",
"Dois catadores levam a peça num carrinho de mão, desmontam e vendem para um ferro-velho.",
"À noite, o dono do ferro-velho, Devair, vê que o pó lá dentro brilha azul no escuro. Encantado, mostra aos vizinhos e distribui pedacinhos para a família.",
"A sobrinha dele, Leide, de 6 anos, brinca com o pó e come com as mãos sujas dele.",
"As pessoas começam a ter vômito, tontura e queimaduras. Os médicos acham que é intoxicação alimentar.",
"Mas a esposa de Devair, Maria Gabriela, desconfia da peça. Coloca o objeto numa sacola, pega um ônibus e leva para a Vigilância Sanitária.",
"Um físico chega com um medidor de radiação, e o aparelho dispara antes mesmo de ele entrar. O pó era césio-137. Era o maior acidente radioativo do mundo fora de uma usina nuclear.",
"4 pessoas morreram, entre elas Leide e Maria Gabriela, que salvou a cidade ao levar a peça. Centenas foram contaminadas. Casas inteiras foram demolidas e viraram toneladas de lixo radioativo, enterradas até hoje.",
"Essa história virou a série Emergência Radioativa, da Netflix. Você teria desconfiado daquele brilho? Comenta aí."]
SPOKEN={"1987":"milnovecentoseoitentaesete","6":"seis","césio-137":"césiocentoetrintaesete","4":"quatro"}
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
