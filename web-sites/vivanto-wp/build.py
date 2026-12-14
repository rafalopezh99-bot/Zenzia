import json,random,re
rid=lambda:'%07x'%random.randrange(16**7)
U='https://vivanto.com.uy/wp-content/uploads/2026/12/vivanto-'
IMG={'hero':7649,'aire':7650,'bodas':7651,'destino':7652,'diseno':7653,'equipo':7654,'pareja':7655}
img=lambda k:{"url":U+k+".jpg","id":IMG[k],"source":"library"}
Z={"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":True}
def pad(t,b,lr=20):return {"unit":"px","top":str(t),"right":str(lr),"bottom":str(b),"left":str(lr),"isLinked":False}
def W(t,s,cls='',anim=True):
    s=dict(s);s['_css_classes']=cls
    if anim:s['_animation']='fadeInUp';s['animation_duration']='slow'
    return {"id":rid(),"elType":"widget","isInner":False,"widgetType":t,"settings":s,"elements":[]}
def H(text,tag='h2',cls='vv-h2',align='center',**k):return W('heading',{"title":text,"header_size":tag,"align":align},cls,**k)
def T(html,cls='vv-text',align='center',**k):return W('text-editor',{"editor":html,"align":align},cls,**k)
def B(text,url,cls='vv-btn-gold',ext=False,wa=False,**k):
    s={"text":text,"link":{"url":url,"is_external":"on" if ext else "","nofollow":""},"_element_width":"auto"}
    if wa:s.update({"selected_icon":{"value":"fab fa-whatsapp","library":"fa-brands"},"icon_align":"left","icon_indent":{"unit":"px","size":8}})
    return W('button',s,cls,**k)
def HT(h,cls=''):return W('html',{"html":h},cls,anim=False)
def col(els,size=100,cls='',align='',inner=False,mob=None):
    s={"_column_size":size,"_inline_size":None if size==100 else size,"css_classes":cls}
    if align:s['align']=align
    if mob:s['_inline_size_mobile']=mob
    return {"id":rid(),"elType":"column","isInner":inner,"settings":s,"elements":els}
def sec(cols,cls,p=(96,96),bg=None,inner=False,extra=None):
    s={"css_classes":'vv-sec '+cls,"gap":"default","padding":pad(*p),"content_width":{"unit":"px","size":1140}}
    if inner:s={"css_classes":cls,"gap":"default","padding":Z}
    if bg:s.update(bg)
    if extra:s.update(extra)
    return {"id":rid(),"elType":"section","isInner":inner,"settings":s,"elements":cols}
def bgimg(k,op,col='#0E0D0B'):return {"background_background":"classic","background_image":img(k),"background_position":"center center","background_size":"cover","background_overlay_background":"classic","background_overlay_color":col,"background_overlay_opacity":{"unit":"px","size":op}}
def bgc(c):return {"background_background":"classic","background_color":c}
WA='https://wa.me/59895883365?text='
css=open('vv.css').read()
d=json.load(open('home.json'));ed=json.loads(d['meta']['_elementor_data'])
lst=[None]
def f(n):
    for e in n:
        if e.get('widgetType')=='jet-listing-grid':lst[0]=e
        f(e.get('elements',[]))
f(ed);L=json.loads(json.dumps(lst[0]));L['id']=rid()
form=open('vv-form.html').read();chan=open('vv-chan.html').read()
data=[
 sec([col([HT('<style>'+css+'</style>','vv-css'),
   H('Wedding planner en Uruguay','span','vv-kicker'),
   H('Bodas que se <em>sienten</em>','h1','vv-h1'),
   T('<p>Nosotros nos ocupamos de cada detalle. Ustedes, solo de disfrutar.</p>','vv-text vv-hero-p'),
   B('Imaginemos su boda','#contacto','vv-btn-gold'),
   B('WhatsApp',WA+'Hola%20Vivanto%2C%20queremos%20info%20para%20nuestra%20boda','vv-btn-line',ext=True,wa=True)],align='center')],
  'vv-hero vv-dark',(130,90),bgimg('hero',0.55),extra={"height":"min-height","custom_height":{"unit":"vh","size":88},"content_position":"middle"}),
 sec([col([H('16','div','vv-stat-n'),H('años de experiencia','div','vv-stat-l',anim=False)],33.333,mob=33.333),
      col([H('+250','div','vv-stat-n'),H('historias de amor','div','vv-stat-l',anim=False)],33.333,mob=33.333),
      col([H('UY','div','vv-stat-n'),H('y bodas destino','div','vv-stat-l',anim=False)],33.333,mob=33.333)],'vv-stats vv-dark',(44,44),bgc('#0E0D0B')),
 sec([col([H('Lo que hacemos','span','vv-kicker'),H('Su boda, <em>a su manera</em>'),L])],'vv-serv vv-dark',(96,96),bgc('#0E0D0B')),
 sec([col([H('Cómo trabajamos','span','vv-kicker'),H('Tres pasos, <em>cero estrés</em>'),
   sec([col([H('01','div','vv-step-n',align='left'),H('Imaginamos','h3','vv-h3',align='left'),T('<p>Conocemos su historia, su estilo y sus prioridades.</p>','vv-text',align='left')],33.333,'vv-step',inner=True),
        col([H('02','div','vv-step-n',align='left'),H('Diseñamos','h3','vv-h3',align='left'),T('<p>Elegimos proveedores y planificamos cada etapa.</p>','vv-text',align='left')],33.333,'vv-step',inner=True),
        col([H('03','div','vv-step-n',align='left'),H('Coordinamos','h3','vv-h3',align='left'),T('<p>El gran día dirigimos todo. Ustedes, a disfrutar.</p>','vv-text',align='left')],33.333,'vv-step',inner=True)],'vv-steps',inner=True)])],
  'vv-process',(96,96),bgc('#FFFDF8')),
 sec([col([W('image',{"image":img('equipo'),"image_size":"full"},'vv-aboutimg')],50),
      col([H('Nosotros','span','vv-kicker',align='left'),H('Cada boda tiene <em>una historia</em>',align='left'),
           T('<p>La nuestra es ayudarlos a contar la suya. Escuchamos, diseñamos y coordinamos para que su celebración hable de ustedes en cada detalle.</p>','vv-text',align='left'),
           T('<p>«Desde la primera idea hasta el último abrazo, estamos a su lado.»</p>','vv-quote',align='left'),
           B('Conocernos','#contacto','vv-btn-gold')],50,'vv-aboutcol')],'vv-about',(96,96),bgc('#F8F4EC'),extra={"content_position":"middle","gap":"extended"}),
 sec([col([H('Agenda 2027 abierta','span','vv-kicker'),H('¿Se casan pronto?','h2','vv-h2'),T('<p>Las mejores fechas vuelan. Reserven su consulta gratuita.</p>','vv-text vv-hero-p'),
   B('Consultar disponibilidad',WA+'Hola%20Vivanto%2C%20queremos%20consultar%20disponibilidad','vv-btn-wa',ext=True,wa=True)],align='center')],'vv-cta vv-dark',(110,110),bgimg('pareja',0.65)),
 sec([col([H('Contacto','span','vv-kicker',align='left'),H('Contanos <em>su idea</em>',align='left'),T('<p>Primera consulta sin costo. Les respondemos en menos de 24&nbsp;horas.</p>','vv-text',align='left'),HT(chan,'vv-chan')],42),
      col([HT(form,'vv-formw')],58)],'vv-contact',(96,96),bgc('#F8F4EC'),extra={"gap":"extended"}),
]
data[2]['settings']['_element_id']='servicios';data[4]['settings']['_element_id']='nosotros';data[-1]['settings']['_element_id']='contacto'
for s in data:s['settings'].setdefault('_title','')
json.dump({"meta":{"_elementor_data":json.dumps(data),"_elementor_edit_mode":"builder"}},open('upd2.json','w'))
print('ok',len(json.dumps(data)))
