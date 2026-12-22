exec(open('build3.py').read())
def hero(k,t,sub,n,op=0.5):
    return sec([col([CSSW(),H(k,'span','vv-kicker'),H(t,'h1','vv-h1'),T(f'<p>{sub}</p>','vv-text vv-hero-p'),
        B('Consulta gratuita',WA+'Hola%20Vivanto%2C%20queremos%20info%20para%20nuestra%20boda','vv-btn-wa',ext=True,wa=True)],align='center')],
        'vv-hero vv-pagehero vv-dark',(140,90),BG(n,op),extra={"height":"min-height","custom_height":{"unit":"vh","size":72},"content_position":"middle"})
def duo(k,t,txt,n,rev=False,bgc_='#F8F4EC'):
    a=col([PIMG(n)],48);b=col([H(k,'span','vv-kicker',align='left'),H(t,align='left'),T(txt,'vv-text',align='left')],52)
    return sec([b,a] if rev else [a,b],'vv-about',(90,90),bgc(bgc_),extra={"content_position":"middle","gap":"extended"})
def cta(n):
    return sec([col([H('Agenda 2027 abierta','span','vv-kicker'),H('¿Hablamos de <em>su boda</em>?','h2','vv-h2'),T('<p>Primera reunión sin costo, 40 minutos.</p>','vv-text vv-hero-p'),
        B('Escríbannos por WhatsApp',WA+'Hola%20Vivanto%2C%20queremos%20info%20para%20nuestra%20boda','vv-btn-wa',ext=True,wa=True),B('Formulario','contacto.html','vv-btn-line')],align='center')],
        'vv-cta vv-dark',(110,110),BG(n,0.6))
def items(lst):
    return sec([col([W('icon',{"selected_icon":{"value":ic,"library":"fa-solid"},"align":"left"},'',anim=False),H(t,'h3','vv-h3',align='left'),T(f'<p>{d}</p>','vv-text',align='left')],25,'vv-value',inner=True,mob=100) for ic,t,d in lst],'vv-values',inner=True)
EVL=[('ev-bodas-tradicionales.html','Bodas',89),('ev-bodas-destino.html','Bodas destino',93),('ev-matrimonio-igualitario.html','Bodas al aire libre',78),('ev-cumpleanos-de-15.html','Diseño y decoración',124)]
EVC='<div class="vv-evs">'+''.join(f'<a href="{h}" style="background-image:url({UR(n)})"><span>{t}</span></a>' for h,t,n in EVL)+'</div><style>.vv-evs{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.vv-evs a{position:relative;display:block;aspect-ratio:3/4;border-radius:16px;overflow:hidden;background:center/cover;transition:transform .5s}.vv-evs a:hover{transform:translateY(-4px)}.vv-evs span{position:absolute;inset:auto 0 0 0;padding:22px;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-family:"Cormorant Garamond",serif;font-size:1.6rem}@media(max-width:767px){.vv-evs{grid-template-columns:1fr 1fr}}</style>'
serv=[
 hero('Servicios','Tú lo sueñas, <em>nosotros lo hacemos</em>','Planificación, diseño y coordinación de bodas en Uruguay.',119),
 sec([col([H('Lo que hacemos','span','vv-kicker'),H('Elijan <em>su boda</em>'),HT(EVC,'vv-evw')])],'vv-serv',(90,90),bgc('#FFFDF8')),
 sec([col([H('Todo en un solo equipo','span','vv-kicker'),H('Ustedes disfrutan, <em>nosotros nos ocupamos</em>'),
   items([("fas fa-clipboard-list","Planificación","Calendario, presupuesto y cada decisión, paso a paso."),("fas fa-pencil-ruler","Diseño y deco","Un concepto propio para su boda."),("fas fa-handshake","Proveedores","Los mejores, con beneficios para ustedes."),("fas fa-glass-cheers","Coordinación","El gran día dirigimos todo.")])])],'vv-mision',(90,90),bgc('#F8F4EC')),
 duo('Experiencia que ahorra','Menos estrés, <em>mejor inversión</em>','<p>16 años y +250 bodas nos permiten optimizar su tiempo y su presupuesto.</p>',115,True,'#FFFDF8'),
 galsec('Así <em>trabajamos</em>',[(81,'w'),(83,'t'),(73,''),(122,'t'),(111,'w'),(106,''),(84,''),(116,'w')],'#F8F4EC'),
 cta(118)]
def evpage(k,t,sub,hn,txt,dn,g,cn):
    return [hero(k,t,sub,hn),duo(k,'Cómo lo <em>hacemos</em>',txt,dn),galsec('Inspiración <em>real</em>',g,'#FFFDF8'),cta(cn)]
bod=evpage('Bodas','Una boda que <em>los represente</em>','El comienzo de una historia inolvidable.',89,
  '<p>Cuidamos cada decisión para que disfruten el camino y celebren su amor tal como lo imaginaron.</p>',114,[(109,'t'),(72,'w'),(121,'t'),(110,'t'),(117,''),(120,''),(90,'t'),(76,'w')],118)
des=evpage('Bodas destino','Casarse en <em>Uruguay</em>','Para parejas de todo el mundo.',93,
  '<p>Elegimos el lugar, gestionamos proveedores y coordinamos a sus invitados. Ustedes solo llegan a disfrutar.</p>',115,[(118,'w'),(116,'t'),(119,''),(111,'w'),(108,''),(82,'t'),(93,'w'),(79,'')],109)
air=evpage('Bodas al aire libre','La naturaleza <em>como escenario</em>','Campo, playa, viñedo o jardín.',78,
  '<p>Diseñamos ceremonias y fiestas al aire libre con plan B incluido, para que nada falle.</p>',76,[(124,'w'),(95,'t'),(113,'w'),(84,''),(118,'w'),(90,'t'),(117,''),(78,'')],113)
DECO=[(124,'w'),(122,'t'),(81,'w'),(123,'t'),(111,''),(125,'t'),(82,'t'),(93,'w'),(83,'t'),(116,''),(119,'w'),(84,''),(106,'t'),(115,'t'),(113,'w'),(108,''),(95,'')]
dec=[hero('Diseño y decoración','Espacios que <em>emocionan</em>','Cada flor, cada luz y cada textura cuentan su historia.',124,0.45),
  duo('Diseño propio','Un universo <em>que los represente</em>','<p>Creamos el concepto, elegimos mobiliario y flores y damos vida a cada rincón.</p>',123),
  galsec('Nuestros <em>diseños</em>',DECO,'#FFFDF8'),cta(119)]
for k,v in (('serv',serv),('bod',bod),('des',des),('air',air),('dec',dec)):
    for s in v:s['settings'].setdefault('_title','')
    json.dump(v,open(SP+k+'4.json','w'))
print('ok4')
