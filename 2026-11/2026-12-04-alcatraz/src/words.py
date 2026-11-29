import json
T=json.load(open('timing.json'))
TEXTS=["Como 3 presos fugiram da prisão mais segura dos Estados Unidos usando colheres e capas de chuva?",
"Alcatraz. Uma prisão numa rocha no meio da baía de São Francisco. Em volta, água a 10 graus e correntes fortes. Diziam que era impossível fugir.",
"Em 1961, Frank Morris e os irmãos John e Clarence Anglin começam a cavar em volta da grade de ventilação das celas, com colheres afiadas e uma furadeira feita com o motor de um aspirador.",
"Para esconder o barulho, eles cavam na hora da música, quando os presos podem tocar instrumentos. Morris toca acordeão. E o buraco fica tampado com papelão pintado.",
"Atrás das celas há um corredor de serviço sem vigilância. Eles sobem até o alto do bloco e, ali, colam mais de 50 capas de chuva para fazer um bote e coletes salva-vidas.",
"Na noite de 11 de junho de 1962, eles deixam na cama cabeças falsas, feitas de papel machê, sabão e cabelo de verdade, recolhido na barbearia da prisão. Os guardas passam a noite inteira achando que eles estão dormindo.",
"Eles sobem por um duto até o telhado, descem até a beira da água, enchem o bote e somem na escuridão da baía. Um quarto preso, Allen West, ficou para trás. A grade dele não abriu a tempo.",
"Os corpos nunca foram encontrados. O FBI concluiu que eles se afogaram e encerrou o caso em 1979. Mas os US Marshals mantêm a investigação aberta até hoje.",
"Em 2013, a polícia de São Francisco recebe uma carta: Meu nome é John Anglin. Sim, nós conseguimos. A perícia não confirmou nem descartou. E em 2015, a família mostra uma foto de 1975, que seria dos dois irmãos numa fazenda no Brasil.",
"Então, como eles fugiram? Com colheres, capas de chuva e cabeças falsas. Se sobreviveram, ninguém sabe. A história virou o filme Alcatraz, Fuga Impossível, com Clint Eastwood. Você acha que eles chegaram ao Brasil? Comenta aí."]
SPOKEN={"3":"três","10":"dez","1961":"milnovecentosesessentaeum","50":"cinquenta","11":"onze","1962":"milnovecentosesessentaedois","1979":"milnovecentosesetentaenove","2013":"doismiletreze","2015":"doismilequinze","1975":"milnovecentosesetentaecinco","FBI":"efebei","US":"iuesse"}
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
