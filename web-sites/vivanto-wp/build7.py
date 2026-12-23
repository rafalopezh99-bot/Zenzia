exec(open('build6.py').read())
def anc(s,i):s['settings']['_element_id']=i;return s
# Bodas unificada (mismos textos)
def kick(sx,new):
    t=json.dumps(sx,ensure_ascii=False)
    for old in ('Lejos de casa','Escenarios que enamoran'):t=t.replace('"title": "'+old+'"','"title": "'+new+'"')
    return json.loads(t)
des[1]=kick(des[1],'Bodas destino');air[1]=kick(air[1],'Bodas al aire libre')
bodas=[bod[0],bod[1],bod[2],
 anc(des[1],'destino'),des[2],
 anc(air[1],'aire-libre'),air[2],ctab()]
# Diseño y deco dentro de Servicios
deco_intro=anc(sec([col([H('Diseño y decoración','span','vv-kicker'),H('Espacios que <em>emocionan</em>'),T('<p>Conceptos únicos que transforman espacios en escenarios inolvidables.</p>','vv-text')],align='center')],'vv-mision',(70,20),bgc('#FFFDF8')),'diseno')
serv2=serv[:4]+serv[5:-1]+[deco_intro,dec[1],dec[2],dec[3],ctab()]
s=json.dumps(serv2,ensure_ascii=False)
for a,c in (('ev-bodas-tradicionales.html','bodas.html'),('ev-bodas-destino.html','bodas.html#destino'),('ev-matrimonio-igualitario.html','bodas.html#aire-libre'),('ev-cumpleanos-de-15.html','#diseno')):s=s.replace(a,c)
serv2=json.loads(s)
s=json.dumps(home,ensure_ascii=False)
for a,c in (('ev-bodas-tradicionales.html','bodas.html'),('ev-bodas-destino.html','bodas.html#destino'),('ev-matrimonio-igualitario.html','bodas.html#aire-libre'),('ev-cumpleanos-de-15.html','servicios.html#diseno')):s=s.replace(a,c)
home=json.loads(s)
for k,v in (('home',home),('serv',serv2),('bod',bodas)):json.dump(v,open(SP+k+'5.json','w'))
print('ok7')
