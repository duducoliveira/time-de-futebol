import json
p='episodios/dia-041/roteiro.json';r=json.load(open(p));cs=r['cenas']
cs[:]=[c for i,c in enumerate(cs) if not (c['tipo']=='estadio' and '40 DIAS' not in ' '.join(c['texto_tela']))]
for c in cs:
    if c['tipo']=='decisao':
        c['narracao']="E agora conta pra gente nos comentários: qual foi o seu momento favorito do Poeira?"
        c['texto_tela']=["SEU MOMENTO FAVORITO?","COMENTA AQUI"]
    if c['tipo']=='encerramento':
        c['narracao']="Obrigado a todo mundo que acompanhou esses quarenta dias. Cada seguidor, cada curtida e cada comentário virou um pedaço do Poeira. Boas festas, feliz ano novo, e até o ano que vem, na Primeira Divisão! Segue pra não perder a volta!"
        c['texto_tela']=["OBRIGADO!","ATÉ 2027"]
        c['dados']['variante']='por_do_sol'
for k,c in enumerate(cs): c['id']=f"{k+1:02d}-{c['tipo']}"
json.dump(r,open(p,'w'),ensure_ascii=False,indent=1)
print([c['id'] for c in cs])
r=json.load(open(p))
for c in r['cenas']:
    if c['tipo']=='obra':
        est=c['dados'].get('estrutura') or json.load(open('dados/estado_time.json'))['estrutura']
        c['dados']['antes']=est; c['dados']['depois']=est
json.dump(r,open(p,'w'),ensure_ascii=False,indent=1)
