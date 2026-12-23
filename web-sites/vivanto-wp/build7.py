exec(open('build6.py').read())
def row(k,t,txt,n,href,rev):
    a=col([PIMG(n)],50);b=col([H(k,'span','vv-kicker',align='left'),H(t,align='left'),T(txt,'vv-text',align='left'),B('Ver más',href,'vv-btn-gold')],50)
    return sec([b,a] if rev else [a,b],'vv-about',(70,70),bgc('#FFFDF8' if rev else '#F8F4EC'),extra={"content_position":"middle","gap":"extended"})
serv[1]=row('Bodas','Una boda <em>que los represente</em>','<p>Su boda es el comienzo de una historia que merece ser inolvidable. Los acompañamos desde la primera idea hasta el último baile, cuidando cada decisión como si fuera nuestra.</p><p>Ustedes viven la ilusión; nosotros nos ocupamos de que todo salga tal como lo soñaron.</p>',110,'bodas.html',False)
serv[2]=row('Bodas destino','Casarse <em>en Uruguay</em>','<p>Parejas de todo el mundo eligen Uruguay para decir «sí, acepto». Nosotros hacemos que se sientan como en casa, aunque estén lejos.</p><p>Buscamos el lugar perfecto, coordinamos proveedores e invitados y resolvemos cada detalle. Ustedes solo llegan a disfrutar.</p>',90,'bodas.html#destino',True)
serv[3]=row('Aire libre','La naturaleza <em>como escenario</em>','<p>Un atardecer entre viñedos, una ceremonia frente al mar o una noche bajo las estrellas en el campo. Uruguay tiene paisajes que enamoran.</p><p>Elegimos con ustedes el lugar que cuenta su historia y lo preparamos todo, con plan B incluido, para que nada empañe el día.</p>',113,'bodas.html#aire-libre',False)
serv[5]=sec([col([H('Todo en un solo equipo','span','vv-kicker'),H('Ustedes disfrutan, <em>nosotros nos ocupamos</em>'),
   items([("fas fa-clipboard-list","Planificación","Calendario, presupuesto y cada decisión, paso a paso, para que avancen con tranquilidad."),("fas fa-pencil-ruler","Diseño","Un concepto propio que refleje quiénes son y emocione a cada invitado."),("fas fa-handshake","Proveedores","Los mejores profesionales del país, con beneficios exclusivos para ustedes."),("fas fa-glass-cheers","Coordinación","El gran día estamos en cada detalle, para que ustedes solo vivan el momento.")])])],'vv-mision',(80,80),bgc('#F8F4EC'))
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
eq=json.loads(json.dumps(serv[5],ensure_ascii=False).replace('Ustedes disfrutan, <em>nosotros nos ocupamos</em>','Tú lo sueñas, <em>nosotros lo hacemos realidad</em>'))
bodas=[bod[0],bod[1],bod[2],eq,anc(des[1],'destino'),des[2],anc(air[1],'aire-libre'),air[2],deco_intro,dec[1],dec[2],dec[3],ctab()]
home=json.loads(json.dumps(home,ensure_ascii=False).replace('servicios.html#diseno','bodas.html#diseno').replace('servicios.html','bodas.html'))
for k,v in (('home',home),('bod',bodas)):json.dump(v,open(SP+k+'5.json','w'))
print('ok7')
# fotos nuevas
U='https://vivanto.com.uy/wp-content/uploads/2026/12/'
NEW=[f'vivanto-n{i}.jpg' for i in range(201,221)]
def sw(o,m):
    t=json.dumps(o,ensure_ascii=False)
    for a,b in m.items():t=t.replace(a,b)
    return json.loads(t)
json.dump(sw(json.load(open(SP+'home5.json')),{'vivanto-deco124.jpg':'vivanto-n220.jpg','Cuéntennos <em>su idea</em>':'Empecemos <em>a soñar juntos</em>','"title": "UY"':'"title": "Wedding Fest"','y bodas destino':'creadores de la feria'}),open(SP+'home5.json','w'))
json.dump(sw(json.load(open(SP+'bod5.json')),{'vivanto-f79.jpg':'vivanto-deco123.jpg','vivanto-f87.jpg':'vivanto-n219.jpg','vivanto-f95.jpg':'vivanto-n214.jpg','vivanto-f120.jpg':'vivanto-n201.jpg'}),open(SP+'bod5.json','w'))
g=json.dumps(json.load(open(SP+'gal5.json')),ensure_ascii=False)
add=''.join(f'<a href="{U}{n}" target="_blank"><img src="{U}{n}" alt="Boda Vivanto"></a>' for n in NEW).replace('"','\\"')
g=g.replace('<div class=\\"vvm\\">','<div class=\\"vvm\\">'+add,1);assert 'n201' in g
g=g.replace('vivanto-f107.jpg','vivanto-n225.jpg').replace('vivanto-f72.jpg','vivanto-n222.jpg')
add2=''.join(f'<a href="{U}{n}" target="_blank"><img src="{U}{n}" alt="Boda Vivanto"></a>' for n in ('vivanto-n223.jpg','vivanto-n224.jpg')).replace('"','\\"')
g=g.replace('<div class=\\"vvm\\">','<div class=\\"vvm\\">'+add2,1);assert 'n223' in g
json.dump(json.loads(g),open(SP+'gal5.json','w'))
b=open(SP+'blog5.html').read();open(SP+'blog5.html','w').write(b.replace('vivanto-f118.jpg','vivanto-n202.jpg',1))
print('ok7b')
# carrusel robusto (Safari) + stats
import re
from PIL import Image as _I
def dims(m):
    n=m.group(2);w,h=_I.open('/home/user/Zenzia/web-sites/vivanto-antes-despues/nueva/img/'+n).size
    return f'<img src=\\"{m.group(1)}{n}\\" width=\\"{w}\\" height=\\"{h}\\" alt=\\"Decoración de boda Vivanto\\">'
t=json.dumps(json.load(open(SP+'bod5.json')),ensure_ascii=False)
t=re.sub(r'<img src=\\"(https://vivanto\.com\.uy/wp-content/uploads/2026/12/)([a-z0-9-]+\.jpg)\\" alt=\\"Decoración de boda Vivanto\\">',dims,t)
t=t.replace('.vvc-t img{height:480px;width:auto;','.vvc-t img{height:480px;width:auto;max-width:none;min-width:0;').replace('scrollbar-width:none;padding:4px}','scrollbar-width:none;padding:4px;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch}')
t=t.replace('@media(max-width:767px){.vvc-t img{height:340px}}','@media(max-width:767px){.vvc-t img{height:340px;width:84vw;object-fit:cover}}')
assert 'width=\\"' in t and '84vw' in t
json.dump(json.loads(t),open(SP+'bod5.json','w'))
def stats(page,lab250):
    o=json.load(open(SP+page+'5.json'))
    def walk(x):
        if isinstance(x,dict):
            if 'vv-stats' in str(x.get('settings',{}).get('css_classes','')) and x.get('elements'):
                e=x['elements'];
                if len(e)==3:
                    s=json.dumps(e,ensure_ascii=False)
                    a,b,c=[json.dumps(i,ensure_ascii=False) for i in e]
                    a=a.replace('"title": "16"','"title": "+16"')
                    c=c.replace('creadores de la feria','creadores de la expo más grande de Uruguay')
                    x['elements']=[json.loads(b),json.loads(c),json.loads(a)];return True
            return any(walk(v) for v in x.values())
        if isinstance(x,list):return any(walk(v) for v in x)
        return False
    assert walk(o),page
    json.dump(o,open(SP+page+'5.json','w'))
stats('home',0);stats('nos',0)
print('ok7c')
