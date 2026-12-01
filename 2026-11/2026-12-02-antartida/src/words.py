import json
T=json.load(open('timing.json'))
TEXTS=["O que aconteceu com 28 homens perdidos na Antártida por quase 2 anos?",
"1914. O explorador Ernest Shackleton parte com 28 homens no navio Endurance. O plano é ser o primeiro a atravessar a Antártida a pé.",
"Mas o mar congela em volta do navio. O Endurance fica preso no gelo, parado, à deriva por meses.",
"Até que a pressão do gelo começa a esmagar o casco. Os homens tiram o que conseguem e assistem o navio afundar. Agora estão sozinhos, sobre o gelo, no mar mais perigoso do mundo. E ninguém sabe onde eles estão.",
"Por quase 5 meses, eles acampam em blocos de gelo flutuante, comendo focas e pinguins. Quando o gelo começa a quebrar, eles pulam para 3 botes salva-vidas e remam até uma ilha deserta.",
"Na ilha não há ninguém para salvá-los. Então Shackleton escolhe 5 homens e parte num bote de 7 metros, atravessando 1.300 quilômetros de mar congelado e ondas gigantes, durante 16 dias.",
"Eles chegam à ilha certa, mas do lado errado. Para alcançar a estação baleeira, atravessam montanhas geladas a pé por 36 horas, sem parar.",
"Na ilha, 22 homens esperam. Passam-se semanas, depois meses, sem nenhuma notícia de Shackleton. Ele tenta voltar 3 vezes, e o gelo bloqueia o caminho. Na quarta tentativa, em 30 de agosto de 1916, um navio aparece no horizonte.",
"Eles tinham esperado 128 dias. Shackleton conta os homens. Ninguém tinha morrido. Os 28 voltaram vivos.",
"E o Endurance? Ficou perdido por mais de 100 anos. Até 2022, quando foi encontrado a 3 quilômetros de profundidade, quase intacto. A busca virou o documentário Endurance, no Disney plus. E você, aguentaria esperar 128 dias numa ilha de gelo? Comenta aí."]
SPOKEN={"28":"vinteeoito","2":"dois","1914":"milnovecentosecatorze","5":"cinco","3":"três","7":"sete","1.300":"mileтrezentos","16":"dezesseis","36":"trintaeseis","22":"vinteedois","30":"trinta","1916":"milnovecentosedezesseis","128":"centoevinteeoito","100":"cem","2022":"doismilevinteedois","Disney+":"disneymais"}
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
