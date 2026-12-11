import json
T = {
"DWUwK7PkYBF": ["Orem por mim, descobri que o livramento sou eu", "<-ex já casou\n-ficante me trocou\n-conversante não responde\n-curtante só visualiza o story"],
"DWbmHWWkY9I": ["Eu até te perguntaria como você está se sentindo hoje. Mas já sei que você está triste porque não estou por perto"],
"DWAb2q9ERJA": ["Eu olhando pra aquela amiga que sabe tudo sobre mim, e pensando que se a amizade acabar, eu vou ter que dar um sumiço nela. Kkkkk"],
"DWmfGuckadj": ["Não adianta tu comer peixe na sexta e a casada no sábado"],
"DXhhB8bkUUe": ["Silêncio, pq a sínica vai falar que dormiu 23h e acordou 4h da manhã pra ir no banheiro Kkkkkkkkk"],
"DbysNdgpuTr": ["quando meu pai fala que energético acelera o coração mas tem um nome de 7 letras que acelera BEMMMM MAIS"],
"DXGOK2HDYgz": ["Vou te fazer uma pergunta, do fundo do coração ....!!", "Eu te esqueço? Ou te espero?"],
"DZIXXnARiQD": ["tenha uma amiga que te conta tudo", "vc não vai querer namorar nunca mais"],
"DXGNNsRDQ69": ["eu indo dormir porque pelo menos nos meus sonhos a gente namora"],
"DXkIWNxke0F": ["não vejo a hora de trocar meus amigos por uma namorada, igual eles fizeram comigo 👍🏻"],
"DWNXGUxkRdj": ["“Você já iludiu alguém?”", "Não dá tempo, eu me iludo primeiro."],
"DWG_54WEbol": ["o som que começa tocar na nossa cabeça quando alguém fala:", "“Ceis não têm coragem...”"],
"DW62vq9EXus": ["Quando eu olho pra 10 mulheres totalmente diferentes e percebo que todas elas são meu tipo"],
"DXhjgLwEUUd": ["finalmente conheço alguém interessante e que é meu tipo 🙌"],
"DV93IgSkRLL": ["Desculpa, não posso namorar ainda, meu amigo está solteiro e eu preciso fazer companhia pra ele nessa jornada"],
"DW8EGqFDRO0": ["pode não ser hoje, pode não ser amanhã...", "mas eu vou te pegar, eu ainda vou te pegar.\nnada supera uma pessoa paciente"],
"DWmyqLBEcKG": ["O meu problema é que quanto mais algo parece impossível, mais atraente isso se torna pra mim."],
"DWFKAVQkeL8": ["A verdade é que todo homem tem uma amiga mulher que ele conta tudo sem frescura kkkkkk"],
"DcG2lAwxzDd": ["Jovem sim, mas com um gosto musical de idoso que você não entenderia."],
"DbytTLrpKUa": ["Infelizmente a vida é feita de escolhas e eu erro em todas"],
"DbyuB-tJyB9": ["Talvez o amor da sua vida seja eu e você aí dando bobeira"],
"Db_3-v5xIC6": ["como explicar que eu não sofro por ninguém, se as músicas que eu gosto são assim? ❤️🍺😮‍💨"],
"DcQ8F6LxIcW": ["Quando posto esse tipo de música:", "<Ficante: indireta pra mim\nEx: Nunca me superou né\nAmigos: Coitado tá sofrendo\nEu: Aoow musica boa"],
"DcTbYw0RQtl": ["Imagina que loucura, ouvir um Sertanejo desse e não cantar Com a alma"],
"Df8lpCzAb-K": ["Não sei flertar, é capaz da gente conversar e eu te ajudar a voltar com teu ex"],
"DcMKohDxzVZ": ["Eu sofrendo pela pessoa que eu mesmo fiz de tudo pra perder"],
"DcG3ehiRnAq": ["Jovem sim, mas com um gosto musical de idoso que você não entenderia."],
"DcMGZN4RlDi": ["Quando posto esse tipo de música:", "<Ficante: indireta pra mim\nEx: Nunca me superou né\nAmigos: Coitado tá sofrendo\nEu: Aoow musica boa"],
"DcB6wFwR27W": ["psicólogo:\n“Pela manhã escute músicas Que te motivam”", "Eu 06H da manhã"],
"DcEXjmjxoY8": ["Psicólogo:\n“Pela manhã escute músicas que te motivem”", "eu às 6hrs da manhã:"],
"DcG1U2Ax-xl": ["Imagina que loucura, ouvir um sertanejo desse e não cantar com a alma."],
# 1º lote (já tem versão na fila): só caixa preta
"DW7Gk2qkY4w": ["Todo grupo tem um alcoólatra, menos o nosso, o nosso é todos"],
"DWSlU6LDaT-": ["POV: Mulheres em 2026"],
"DXhgWU6EZEz": ["Regra nº 1:\nSe alguma vez estivermos em uma situação em que não devemos rir...", "NÃO OLHE PARA MIM!"],
"DXnA507kX_j": ["Eu fingindo demência com dois esquemas no mesmo lugar"],
"DWZtdkqEcY3": ["Eu e meu amigo vendo Que alguém da nossa idade Comprou um apartamento E a gente acabou de rachar Um salgado"],
"DXnAfYkEXjt": ["A vida é muito curta, fala logo que gosta dela e deixa ela te rejeitar"],
"DXqAykQEdD-": ["Eles: Traficante\nNós: Traficante"],
"DcBiSYexE2U": ["“Você precisa de terapia”\nA terapia que eu preciso:"],
}
PRIMEIRO = {"DW7Gk2qkY4w","DWSlU6LDaT-","DXhgWU6EZEz","DXnA507kX_j","DWZtdkqEcY3","DXnAfYkEXjt","DXqAykQEdD-","DcBiSYexE2U"}
TOPO_C = {"DWUwK7PkYBF","DWbmHWWkY9I","DWAb2q9ERJA","DWmfGuckadj","DXhhB8bkUUe","DbysNdgpuTr","DZIXXnARiQD","DWNXGUxkRdj","DXkIWNxke0F","DWG_54WEbol","DV93IgSkRLL"}
with open("jobs.txt","w") as f:
    for c,t in T.items():
        json.dump(t, open(f"txt_{c}.json","w"), ensure_ascii=False)
        vs = ["B"] if c in PRIMEIRO else ["A","B"] + (["C"] if c in TOPO_C else [])
        for v in vs: f.write(f"{c} {v}\n")
print(sum(1 for _ in open("jobs.txt")))
