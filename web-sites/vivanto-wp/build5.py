exec(open('build4.py').read())
import copy,html as _h
VA='https://vivanto.com.uy/wp-content/uploads/2026/12/vivanto-viviana-antonio.jpg'
def strip_gal(p):return [s for s in p if 'vv-galsec' not in s['settings'].get('css_classes','')]
def walk(n,f):
    for x in n:f(x);walk(x.get('elements',[]),f)
def setimg(p,url):
    def f(x):
        im=x.get('settings',{}).get('image')
        if isinstance(im,dict) and 'vivanto-f114' in im.get('url',''):im['url']=url
    walk(p,f)
# ---- cards (unique photos)
CARDS=[('ev-bodas-tradicionales.html','Bodas',117),('ev-bodas-destino.html','Bodas destino',93),('ev-matrimonio-igualitario.html','Bodas al aire libre',90),('ev-cumpleanos-de-15.html','Diseño y decoración',123)]
EVC2='<div class="vv-evs">'+''.join(f'<a href="{h}" style="background-image:url({UR(n)})"><span>{t}</span></a>' for h,t,n in CARDS)+'</div>'+EVC[EVC.index('<style>'):]
home=strip_gal(json.load(open(SP+'home3.json')))
def f(x):
    if x.get('widgetType')=='jet-listing-grid':x['widgetType']='html';x['settings']={'html':EVC2}
walk(home,f)
nos=strip_gal(json.load(open(SP+'nos3.json')));setimg(nos,VA)
con=json.load(open(SP+'con3.json'))
# ---- servicios: filas por servicio
def row(k,t,txt,n,href,rev):
    a=col([PIMG(n)],50);b=col([H(k,'span','vv-kicker',align='left'),H(t,align='left'),T(f'<p>{txt}</p>','vv-text',align='left'),B('Ver más',href,'vv-btn-line')],50)
    return sec([b,a] if rev else [a,b],'vv-about',(70,70),bgc('#FFFDF8' if rev else '#F8F4EC'),extra={"content_position":"middle","gap":"extended"})
def ctab():
    return sec([col([H('Agenda 2027 abierta','span','vv-kicker'),H('¿Hablamos de <em>su boda</em>?','h2','vv-h2'),
        B('Escríbannos por WhatsApp',WA+'Hola%20Vivanto%2C%20queremos%20info%20para%20nuestra%20boda','vv-btn-wa',ext=True,wa=True),B('Formulario','contacto.html','vv-btn-line')],align='center')],'vv-cta vv-dark',(90,90),bgc('#141210'))
serv=[hero('Servicios','Tú lo sueñas, <em>nosotros lo hacemos</em>','Planificación, diseño y coordinación de bodas en Uruguay.',115),
 row('Bodas','Una boda <em>que los represente</em>','Organización integral, de la primera idea al último baile.',110,'ev-bodas-tradicionales.html',False),
 row('Bodas destino','Casarse <em>en Uruguay</em>','Para parejas de todo el mundo. Ustedes solo llegan.',116,'ev-bodas-destino.html',True),
 row('Aire libre','La naturaleza <em>como escenario</em>','Campo, playa o jardín, con plan B incluido.',113,'ev-matrimonio-igualitario.html',False),
 row('Diseño y deco','Espacios <em>que emocionan</em>','Concepto, flores, luces y mobiliario a medida.',95,'ev-cumpleanos-de-15.html',True),
 sec([col([H('Todo en un solo equipo','span','vv-kicker'),H('Ustedes disfrutan, <em>nosotros nos ocupamos</em>'),
   items([("fas fa-clipboard-list","Planificación","Calendario, presupuesto y cada decisión."),("fas fa-pencil-ruler","Diseño","Un concepto propio para su boda."),("fas fa-handshake","Proveedores","Los mejores, con beneficios."),("fas fa-glass-cheers","Coordinación","El gran día dirigimos todo.")])])],'vv-mision',(80,80),bgc('#F8F4EC')),
 ctab()]
def ev2(k,t,sub,hn,txt,dn):return [hero(k,t,sub,hn),duo(k,'Cómo lo <em>hacemos</em>',txt,dn),ctab()]
bod=ev2('Bodas','Una boda que <em>los represente</em>','El comienzo de una historia inolvidable.',89,'<p>Cuidamos cada decisión para que disfruten el camino y celebren su amor tal como lo imaginaron.</p>',114)
des=ev2('Bodas destino','Casarse en <em>Uruguay</em>','Para parejas de todo el mundo.',121,'<p>Elegimos el lugar, gestionamos proveedores y coordinamos a sus invitados. Ustedes solo llegan a disfrutar.</p>',105)
air=ev2('Bodas al aire libre','La naturaleza <em>como escenario</em>','Campo, playa, viñedo o jardín.',120,'<p>Ceremonias y fiestas al aire libre con plan B incluido, para que nada falle.</p>',82)
DECO2=[(122,'t'),(73,'w'),(83,'t'),(84,''),(106,'t'),(111,'w'),(77,''),(79,'t'),(75,''),(125,'w'),(108,'t'),(87,'w')]
dec=[hero('Diseño y decoración','Espacios que <em>emocionan</em>','Cada flor, cada luz y cada textura cuentan su historia.',124,0.45),
  duo('Diseño propio','Un universo <em>que los represente</em>','<p>Creamos el concepto, elegimos mobiliario y flores y damos vida a cada rincón.</p>',119),
  galsec('Nuestros <em>diseños</em>',DECO2,'#FFFDF8'),ctab()]
ALL=[78,76,118,117,93,90,123,107,72,119,109,81,115,110,116,113,95,89,114,121,105,120,82,124,122,73,83,84,106,111,77,79,75,125,108,87]
dup=[n for n in set(ALL) if ALL.count(n)>1];assert not dup,dup
CL=['t','','w','','t','','','w']
gall=[hero('Galería','Bodas <em>que vivimos</em>','Momentos reales de nuestras parejas.',117,0.5),galsec('Nuestra <em>galería</em>',[(n,CL[i%8]) for i,n in enumerate(ALL)],'#FFFDF8'),ctab()]
for k,v in (('home',home),('nos',nos),('con',con),('serv',serv),('bod',bod),('des',des),('air',air),('dec',dec),('gal',gall)):
    json.dump(v,open(SP+k+'5.json','w'))
# ---- blog
pub=json.load(open(SP+'pub.json'));mm={m['id']:(m.get('media_details',{}).get('sizes',{}).get('medium_large',{}) or {}).get('source_url') or m['source_url'] for m in json.load(open(SP+'pubm.json'))}
OFF={5541,5038,4988,4703,4663,4569,7340,7329,4701}
cards=''
for p in pub:
    if p['id'] in OFF or not mm.get(p['featured_media']):continue
    ex=re.sub('<[^>]+>','',p['excerpt']['rendered']).strip()[:110].rsplit(' ',1)[0]+'…'
    cards+=f'<a class="bc" href="{p["link"]}"><div class="bi" style="background-image:url({mm[p["featured_media"]]})"></div><div class="bt"><h3>{p["title"]["rendered"]}</h3><p>{ex}</p><span>Leer →</span></div></a>'
BLOG=f'''<section class="bh" style="background-image:linear-gradient(rgba(0,0,0,.5),rgba(0,0,0,.5)),url({UR(118)})"><span class="k">Blog</span><h1>Ideas para <em>su boda</em></h1><p>Consejos reales de 16 años organizando bodas.</p></section>
<section class="bg"><div class="bgrid">{cards}</div></section>
<style>.bh{{min-height:56vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;background:center/cover;padding:120px 20px 80px}}.bh .k{{font:500 .8rem Jost,sans-serif;letter-spacing:.35em;text-transform:uppercase;color:#C9A24B}}.bh h1{{font:400 clamp(2.6rem,6vw,4.6rem)/1.05 "Cormorant Garamond",serif;margin:14px 0;color:#fff}}.bh h1 em{{color:#C9A24B}}.bh p{{font:300 1.1rem Jost,sans-serif}}
.bg{{background:#FFFDF8;padding:80px 5%}}.bgrid{{max-width:1200px;margin:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:28px}}.bc{{display:block;background:#fff;border-radius:18px;overflow:hidden;text-decoration:none;color:#1C1A17;box-shadow:0 10px 30px rgba(28,26,23,.07);transition:transform .4s,box-shadow .4s}}.bc:hover{{transform:translateY(-6px);box-shadow:0 18px 40px rgba(28,26,23,.13)}}.bi{{aspect-ratio:4/3;background:center/cover}}.bt{{padding:22px 24px 26px}}.bt h3{{font:500 1.45rem/1.2 "Cormorant Garamond",serif;margin:0 0 10px}}.bt p{{font:300 .92rem/1.6 Jost,sans-serif;color:#6B6358;margin:0 0 14px}}.bt span{{font:500 .78rem Jost,sans-serif;letter-spacing:.15em;text-transform:uppercase;color:#C9A24B}}
.bc:first-child{{grid-column:span 2;display:grid;grid-template-columns:1.3fr 1fr}}.bc:first-child .bi{{aspect-ratio:auto;min-height:340px}}.bc:first-child .bt{{display:flex;flex-direction:column;justify-content:center;padding:40px}}.bc:first-child h3{{font-size:2rem}}
@media(max-width:900px){{.bgrid{{grid-template-columns:1fr 1fr}}}}@media(max-width:600px){{.bgrid{{grid-template-columns:1fr}}.bc:first-child{{grid-column:auto;display:block}}}}</style>'''
open(SP+'blog5.html','w').write(BLOG)
print('ok5',len(cards))
