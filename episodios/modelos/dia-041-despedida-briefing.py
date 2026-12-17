import json,sys
p='episodios/dia-041/briefing.json';b=json.load(open(p))
cs=b.get('top_comentarios',[])
def c(u):
    return next((x for x in cs if x['usuario']==u),None)
cards=[]
for u,chave,selo in [("flavinhorodriques","placar","PLACAR EXATO"),("rcacau","libertadores","SONHAR NÃO CUSTA"),("_guigs12","troféus","CIDA JÁ ARRUMOU")]:
    x=c(u)
    if x: cards.append({"usuario":u,"texto":x['texto'],"curtidas":x['curtidas'],"chave":chave,"selo":selo})
b['decisao']=None; b['sem_jogo']=True; b['piada']={"pular":True}
b['tema']="ATÉ 2027!"; b['tema_falado']="até o ano que vem"
b['proxima_decisao']={"pergunta":"Qual foi o seu momento favorito do Poeira?","opcoes":["A bicicleta do Benício?","Os dois títulos?","Outro momento?"]}
b['legenda']=("DIA 41 do Poeira FC ⚽ Até 2027!\n\nForam 40 dias, dois títulos e um terrão que virou estádio. Obrigado a cada torcedor que seguiu, curtiu e comentou: o Poeira é de vocês.\n\n"
 "O time entra de férias e volta no ano que vem, na Primeira Divisão. Conta aqui: qual foi o seu momento favorito?\n\n#futebol #varzea #futebolamador #futebolraiz")
b['historia']={"comentarios":[{"narracao":"Nos comentários da final, o Flávio comemorou o placar exato: três a zero, como ele cravou! O Cacau já sonha com a Libertadores. E o Guigs pediu um lugar pros troféus: a Cida já abriu espaço na prateleira do bar, do lado da cachaça!","comentarios":cards}],
 "antes_jogo":[
  {"tipo":"estadio","narracao":"Há quarenta dias, o Poeira era um terrão com dois bancos de madeira e uma torcida de um torcedor só. Hoje tem {TORC} torcedores, arquibancada pra dois mil, refletor, gramado, vestiário com chuveiro quente, sede social, escolinha e até ônibus!","texto_tela":["40 DIAS DE POEIRA",f"DE 1 PRA {b['seguidores_hoje']}!"],"dados":{"torcida":b['seguidores_hoje'],"antes":1}},
  {"tipo":"festa","narracao":"E dentro de campo: campeão da Terceira Divisão e campeão da Segunda Divisão. Bicampeão! Gol de bicicleta do Benício, falta do Cacau, corte do Eudes em cima da linha. Tudo construído por vocês, nos comentários.","texto_tela":["BICAMPEÃO!"],"dados":{"campeao":True,"titulo":"BICAMPEÃO!"}},
  {"tipo":"obra","narracao":"Agora o Poeira entra de férias. A Cida guarda o caixa no pote de sorvete, e a cobertura da arquibancada fica pronta nas férias. Porque o ano que vem promete: o Poeira volta na Primeira Divisão!","texto_tela":["FÉRIAS!","VOLTA EM 2027"],"dados":{"acoes":[],"titulo":"FÉRIAS DO POEIRA","custo":0}}]}
import re
for x in b['historia']['antes_jogo']: x['narracao']=x['narracao'].replace('{TORC}',str(b['seguidores_hoje']))
json.dump(b,open(p,'w'),ensure_ascii=False,indent=1)
