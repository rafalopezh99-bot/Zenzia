import json,re,sys
exec(open('vvlib.py').read())
SP='/tmp/claude-0/s/268809450627/scratchpad/vw/'
css=open('vv.css').read()
CSSW=lambda:HT('<style>'+css+'</style>','vv-css')
F={}
for l in open('fotos-web/ids.txt'):
    p=l.split()
    if len(p)>=3:F[re.sub(r'\D','',p[0])]=(int(p[1]),p[2])
def L(n):i,u=F[str(n)];return {"url":u,"id":i,"source":"library"}
def BG(n,op):s=bgimg('hero',op);s['background_image']=L(n);return s
def PIMG(n,cls='vv-photo vv-frame'):return W('image',{"image":L(n),"image_size":"full"},cls)
def UR(n):return F[str(n)][1]
WA='https://wa.me/59895883365?text='
chan=open('vv-chan.html').read();form=open('vv-form.html').read()
GCSS='''<style>.vv-gal{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:220px;gap:10px}.vv-gal a{display:block;overflow:hidden;border-radius:14px}.vv-gal img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.vv-gal a:hover img{transform:scale(1.05)}.vv-gal .t{grid-row:span 2}.vv-gal .w{grid-column:span 2}@media(max-width:767px){.vv-gal{grid-template-columns:repeat(2,1fr);grid-auto-rows:160px}}</style>'''
def gal(items):
    h='<div class="vv-gal">'+''.join(f'<a class="{c}" href="{UR(n)}" data-elementor-open-lightbox="yes" data-elementor-lightbox-slideshow="vvg"><img src="{UR(n)}" loading="lazy" alt="Boda organizada por Vivanto"></a>' for n,c in items)+'</div>'
    return HT(GCSS+h,'vv-galw')
def galsec(title,items,bgc_='#FFFDF8'):
    return sec([col([H('Galería','span','vv-kicker'),H(title),gal(items)])],'vv-galsec',(90,90),bgc(bgc_))
CERTS=[(718,'2022/02/logo-atlantis.png','Atlantis University'),(719,'2022/02/logo-inebip.png','Instituto Wedding &amp; Event Planner'),(725,'2022/02/logo-union-event3.png','Unión Euroamericana Event Planner')]
UP='https://vivanto.com.uy/wp-content/uploads/'
def certs():
    return sec([col([W('image',{"image":{"url":UP+u,"id":i,"source":"library"},"image_size":"full"},'',anim=False),H(t,'h3','vv-h3')],33.333,'vv-cert',inner=True) for i,u,t in CERTS],'vv-certs',inner=True)
G='https://maps.app.goo.gl/VwbvpsEfXY1eY7GX9'
G='https://share.google/qgE1DuU7tqPrNZ1wU'
REV=[("María José Vargas","Podría estar buscando por horas las palabras exactas que definan nuestra experiencia con Vivanto pero no sé si las podría encontrar, seguramente son sinónimos de familia, conexión, excelencia, tranquilidad, calidez y podría seguir. No podríamos haber elegido mejor, desde el momento uno supe que solo quedaba disfrutar, tienen la capacidad de que puedas confiar ciegamente, incluso personas como yo obsesionadas con el control. El proceso 10/10, paciencia 10/10, amor en cada detalle y una noche totalmente maravillosa. Gracias gracias gracias hoy y siempre."),
("Regina Angelino","Luego de una minuciosa búsqueda, dimos con el equipo de Vivanto wedding planner. Desde el primer momento su calidez, humanidad y empatía nos hicieron sentir muy tranquilos y cuidados, elegirlos fue de las mejores decisiones que tomamos en nuestro camino hacia el altar. Su acompañamiento durante todo 1 año, estando al pendiente de nuestras necesidades, incertidumbres, caprichos y miedos, realzan su profesionalismo y expertise en el rubro. No solo estamos felices con su trabajo de planificación, acompañamiento y ejecución, así como el riquísimo catering que nos brindaron; sino que estamos agradecidos por haber ganado 2 personas en nuestras vidas, que apreciamos inmensamente. Los recomendamos con la convicción de que su trabajo es de excelencia. Regina &amp; Julio."),
("Stephanie Dall Oglio","Hace poco más de un año elegimos a Vivi y Antonio para acompañarnos en la organización de nuestra boda. Sin dudas, ha sido la mejor decisión de toda la celebración. Vivi y Antonio son un equipo, una familia maravillosa. Desde el primer momento la energía que se vive es increíble, Vivi siempre al pendiente de absolutamente todo, organiza, resuelve, gestiona, da tranquilidad, da garantías 💜 A medida que se iba acercando la fecha, se intensificaron las emociones, contar con Vivi y Antonio fue súper importante para que pudiéramos estar tranquilos y disfrutar de ser los novios y de recibir todo el amor de nuestros invitados 💜 Vivi y Antonio son calma, y desde el día que los elegimos, familia. Resolvieron imprevistos, no nos dejaron faltar nada y estuvieron en cada detalle, fue una noche soñada. Somos muy felices 💜 ¡GRACIAS INFINITAS!")]
cards=''.join(f'<div class="vv-rcard"><span class="vv-st">★★★★★</span><p>«{t}»</p><a class="vv-more" href="https://www.google.com/search?sca_esv=ace9f230c7a7f55d&amp;sxsrf=AKL5yDiiY_SpSgvmVlwDPdBv6oVbaMI_pA:1798018119255&amp;q=opiniones+de+vivanto&amp;uds=AE2AFgbf06ZzDvczg9XBG5Z3qflXnlOdHl3GwSdkFdcGPiNQOkODZu9VZnZSwDV0Ramd-EdHvAR0OrFVuMq0NeW0lrBsdzsinpkEU55K11FP_nNOkcri8vM6vpu84LlFKrQOcrkrUH_hyFf05qmn2O0Sps6RFZ_zaCwoYZ0gweepgszliDXjs7GHT6a23rSz8NTcuaxyEnbB&amp;si=AE1YtOqiKPb2pdLXAi8quZ9vbH4aVq_aX8-3H9iFBLpRNK95cxel0TD_GdnTD6s2KtFhrRuInaP_WIhTEszP4S9EStXkcmDwQm7YBXCt69HMec1O6B4ga96tFRNDrdauKjPtRvMotRj7&amp;sa=X&amp;ved=2ahUKEwintrC6m-mYAxWVcUEAHcQEIrcQxKsJKAJ6BAgTEAE&amp;ictx=1&amp;stq=1&amp;cs=1&amp;lei=R5Qra-f2DpXjhbIPxImIuQs" target="_blank" rel="noopener"><svg class="vv-g" viewBox="0 0 48 48" aria-label="Google"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg> Ver más en Google</a><b>{n}</b></div>' for n,t in REV)
RV='''<style>.vv-rv{display:flex;flex-direction:column;align-items:center;gap:26px}.vv-badge{display:flex;align-items:center;gap:14px;padding:12px 22px;border:1px solid var(--line);border-radius:999px;background:#fff;font-family:Jost,sans-serif}.vv-badge b{font-size:1.6rem;color:var(--ink)}.vv-st{color:#F5B301;letter-spacing:2px}.vv-badge small{display:block;color:var(--soft)}.vv-rgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;width:100%}.vv-rcard{background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px;font-family:Jost,sans-serif;color:var(--ink);text-align:left}.vv-rcard p{font-size:.95rem;line-height:1.65;margin:10px 0 6px;color:var(--soft);display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden}.vv-more{display:inline-block;margin:0 0 14px;color:var(--g);font-size:.85rem;text-decoration:none;font-weight:500}.vv-rcard b{display:block}.vv-g{width:16px;height:16px;vertical-align:-3px;margin-right:4px}.vv-gl{width:30px;height:30px;margin:0}.vv-more{display:inline-flex!important;align-items:center;gap:2px}.vv-rbtns{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}.vv-rbtns a{padding:13px 24px;border-radius:999px;font-family:Jost,sans-serif;font-size:.85rem;letter-spacing:.12em;text-transform:uppercase;text-decoration:none}.vv-rbtns .a{background:var(--g);color:#fff}.vv-rbtns .b{border:1px solid var(--g);color:var(--ink)}@media(max-width:900px){.vv-rgrid{grid-template-columns:1fr}}</style>
<div class="vv-rv"><div class="vv-badge"><svg class="vv-g vv-gl" viewBox="0 0 48 48" aria-label="Google"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg><b>4,9</b><div><span class="vv-st">★★★★★</span><small>Reseñas en Google</small></div></div><div class="vv-rgrid">'''+cards+'''</div>
<div class="vv-rbtns"><a class="a" href="https://www.google.com/search?sca_esv=ace9f230c7a7f55d&amp;sxsrf=AKL5yDiiY_SpSgvmVlwDPdBv6oVbaMI_pA:1798018119255&amp;q=opiniones+de+vivanto&amp;uds=AE2AFgbf06ZzDvczg9XBG5Z3qflXnlOdHl3GwSdkFdcGPiNQOkODZu9VZnZSwDV0Ramd-EdHvAR0OrFVuMq0NeW0lrBsdzsinpkEU55K11FP_nNOkcri8vM6vpu84LlFKrQOcrkrUH_hyFf05qmn2O0Sps6RFZ_zaCwoYZ0gweepgszliDXjs7GHT6a23rSz8NTcuaxyEnbB&amp;si=AE1YtOqiKPb2pdLXAi8quZ9vbH4aVq_aX8-3H9iFBLpRNK95cxel0TD_GdnTD6s2KtFhrRuInaP_WIhTEszP4S9EStXkcmDwQm7YBXCt69HMec1O6B4ga96tFRNDrdauKjPtRvMotRj7&amp;sa=X&amp;ved=2ahUKEwintrC6m-mYAxWVcUEAHcQEIrcQxKsJKAJ6BAgTEAE&amp;ictx=1&amp;stq=1&amp;cs=1&amp;lei=R5Qra-f2DpXjhbIPxImIuQs" target="_blank" rel="noopener">Ver todas en Google</a><a class="b" href="https://www.google.com/search?sca_esv=ace9f230c7a7f55d&amp;sxsrf=AKL5yDiiY_SpSgvmVlwDPdBv6oVbaMI_pA:1798018119255&amp;q=opiniones+de+vivanto&amp;uds=AE2AFgbf06ZzDvczg9XBG5Z3qflXnlOdHl3GwSdkFdcGPiNQOkODZu9VZnZSwDV0Ramd-EdHvAR0OrFVuMq0NeW0lrBsdzsinpkEU55K11FP_nNOkcri8vM6vpu84LlFKrQOcrkrUH_hyFf05qmn2O0Sps6RFZ_zaCwoYZ0gweepgszliDXjs7GHT6a23rSz8NTcuaxyEnbB&amp;si=AE1YtOqiKPb2pdLXAi8quZ9vbH4aVq_aX8-3H9iFBLpRNK95cxel0TD_GdnTD6s2KtFhrRuInaP_WIhTEszP4S9EStXkcmDwQm7YBXCt69HMec1O6B4ga96tFRNDrdauKjPtRvMotRj7&amp;sa=X&amp;ved=2ahUKEwintrC6m-mYAxWVcUEAHcQEIrcQxKsJKAJ6BAgTEAE&amp;ictx=1&amp;stq=1&amp;cs=1&amp;lei=R5Qra-f2DpXjhbIPxImIuQs" target="_blank" rel="noopener">Dejar una reseña</a></div></div>'''
def rvsec():
    s=sec([col([H('Reseñas en Google','span','vv-kicker'),H('Lo que opinan <em>nuestras parejas</em>'),HT(RV,'vv-rvw')])],'vv-reviews',(100,100),bgc('#FFFDF8'));s['settings']['_title']='';return s
pages={p['id']:p for p in json.load(open(SP+'pages.json'))}
def ed(pid):return json.loads(pages[pid]['meta']['_elementor_data'])
# ---------- HOME ----------
home=ed(7648)
home[0]['settings'].update(BG(78,0.5))
home[6]['settings'].update(BG(118,0.6))
def swapimg(n,old,new):
    for x in n:
        im=x.get('settings',{}).get('image')
        if isinstance(im,dict) and old in im.get('url',''):x['settings']['image']=L(new)
        swapimg(x.get('elements',[]),old,new)
swapimg([home[4]],'viviana-antonio',76)
gs=galsec('Bodas que <em>ya vivimos</em>',[(89,'t'),(111,'w'),(77,''),(115,'t'),(73,''),(82,'t'),(110,'t'),(117,''),(93,'w'),(121,'t'),(120,''),(116,'')],'#F8F4EC')
gs['settings']['_title']='';home.insert(6,gs);home.insert(7,rvsec())
# ---------- NOSOTROS (texto de Viviana) ----------
P=lambda *a:''.join(f'<p>{x}</p>' for x in a)
UL=lambda *a:'<ul class="vv-list">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
WF='https://www.instagram.com/wedding_fest_expoboda.uy/'
nos=[
 sec([col([CSSW(),H('Nosotros','span','vv-kicker'),H('16 años creando <em>bodas con alma</em>','h1','vv-h1'),
   T('<p>De la primera idea al último abrazo.</p>','vv-text vv-hero-p')],align='center')],
   'vv-hero vv-pagehero vv-dark',(140,90),BG(107,0.45),extra={"height":"min-height","custom_height":{"unit":"vh","size":70},"content_position":"middle"}),
 sec([col([PIMG(72)],45),
      col([H('Nuestra historia','span','vv-kicker',align='left'),H('¿Cómo nació <em>Vivanto</em>?',align='left'),
        T(P('Vivanto nació de nuestra propia historia de amor y de la experiencia de organizar nuestra boda.','Vivimos la ilusión, la emoción y también los desafíos que implica planificar un día tan especial.','Fue entonces cuando descubrimos lo importante que es contar con alguien que te acompañe, te asesore y cuide cada detalle.','Así nació Vivanto, con el propósito de ayudar a otras parejas a disfrutar del camino hacia su gran día, con la tranquilidad y el acompañamiento que nosotros hubiéramos querido tener.'),'vv-text',align='left'),
        T('<p>«Lo que comenzó con nuestra historia de amor se convirtió en nuestro proyecto de vida.»</p>','vv-quote',align='left')],55)],
   'vv-about',(100,100),bgc('#F8F4EC'),extra={"content_position":"middle","gap":"extended"}),
 sec([col([H('Los fundadores','span','vv-kicker',align='left'),H('Viviana Medina <em>y</em> Antonio Cortés',align='left'),
        T(P('Fundadores y directores de Vivanto Wedding Planner.','Desde hace más de 16 años nos dedicamos a crear bodas únicas, acompañando a más de 250 parejas en uno de los días más importantes de sus vidas.','<strong>Viviana</strong> aporta su experiencia en planificación, gastronomía, protocolo y organización, destacándose por su calidez, atención y dedicación a cada pareja.','<strong>Antonio</strong>, paisajista y director creativo, transforma ideas en espacios, ambientaciones y decoraciones con una identidad propia.','Juntos combinamos organización, creatividad y experiencia para diseñar bodas que reflejen la esencia de cada pareja.'),'vv-text',align='left'),
        H('Viviana &amp; Antonio','div','vv-sig',align='left')],55),
      col([PIMG(114)],45)],
   'vv-about',(100,100),bgc('#FFFDF8'),extra={"content_position":"middle","gap":"extended"}),
 sec([col([H('16','div','vv-stat-n'),H('años de experiencia','div','vv-stat-l',anim=False)],33.333,mob=33.333),
      col([H('+250','div','vv-stat-n'),H('parejas acompañadas','div','vv-stat-l',anim=False)],33.333,mob=33.333),
      col([H('Wedding Fest','div','vv-stat-n'),H('creadores de la feria','div','vv-stat-l',anim=False)],33.333,mob=33.333)],'vv-stats vv-dark',(44,44),bgc('#0E0D0B')),
 sec([col([H('Nuestra misión','span','vv-kicker'),H('Que disfruten el camino, <em>no solo el día</em>'),
   T('<p>Sabemos lo difícil y estresante que puede resultar planificar una boda. Por eso, ponemos a su disposición nuestros años de experiencia, optimizamos su inversión y asumimos la logística, cuidando cada detalle para que vivan una experiencia inolvidable.</p>','vv-text'),
   sec([col([W('icon',{"selected_icon":{"value":ic,"library":"fa-solid"},"align":"left"},'',anim=False),H(t,'h3','vv-h3',align='left')],25,'vv-value',inner=True,mob=100) for ic,t in
        (("fas fa-hand-holding-heart","Trato amable y servicial"),("fas fa-pencil-ruler","Soluciones personalizadas"),("fas fa-balance-scale","Tarifas claras y precisas"),("fas fa-star","Experiencias positivas"))],'vv-values',inner=True)])],
   'vv-mision',(100,100),bgc('#F8F4EC')),
 sec([col([PIMG(119)],45),
      col([H('Wedding Fest Uruguay','span','vv-kicker',align='left'),H('Creadores de la feria de bodas <em>más grande de Uruguay</em>',align='left'),
        T(P('Somos los creadores de Wedding Fest Uruguay, una feria que reúne a los principales profesionales y proveedores del sector nupcial.','Un espacio donde las parejas pueden conocer tendencias, descubrir propuestas y encontrar todo lo necesario para organizar su boda.','Nuestra trayectoria también nos ha permitido construir una amplia red de profesionales, generando acuerdos y beneficios para nuestras parejas.'),'vv-text',align='left'),
        B('Ver Wedding Fest',WF,'vv-btn-gold',ext=True)],55)],
   'vv-about',(100,100),bgc('#FFFDF8'),extra={"content_position":"middle","gap":"extended"}),
 sec([col([H('Formación y certificaciones','span','vv-kicker'),H('Experiencia, formación <em>y confianza</em>'),
   T('<p>Nuestra formación continua y nuestros reconocimientos internacionales nos permiten brindar un servicio profesional, actualizado y personalizado.</p>','vv-text'),certs()])],
   'vv-certsec',(100,100),bgc('#F8F4EC')),
 sec([col([H('La experiencia de nuestras parejas','span','vv-kicker'),H('Ellos nos eligieron, <em>hoy nos recomiendan</em>'),
   T(P('Cada boda es una historia diferente y cada pareja forma parte de la historia de Vivanto.','Nuestro mayor orgullo es la confianza de quienes nos han elegido y nos recomiendan.'),'vv-text'),
   HT(RV,'vv-rvw')])],'vv-reviews',(100,100),bgc('#FFFDF8')),
 galsec('Momentos <em>Vivanto</em>',[(90,'t'),(115,"w"),(109,'t'),(76,''),(118,'w'),(121,'t'),(84,""),(117,"")],"#F8F4EC"),
 sec([col([H('Su historia merece una boda única','span','vv-kicker'),H('¿Empezamos a planificar <em>juntos</em>?','h2','vv-h2'),
   T(P('Queremos conocer su historia, sus sueños y cómo imaginan ese día tan especial.','La primera reunión es sin costo y tiene una duración de 40 minutos.'),'vv-text vv-hero-p'),
   B('Escríbanos por WhatsApp',WA+'Hola%20Vivanto%2C%20queremos%20info%20para%20nuestra%20boda','vv-btn-wa',ext=True,wa=True),B('Completar el formulario','/contacto/','vv-btn-line')],align='center')],
   'vv-cta vv-dark',(110,110),BG(109,0.6)),
]
for s in nos:s['settings'].setdefault('_title','')
# ---------- CONTACTO ----------
con=ed(7658);con[0]['settings'].update(BG(81,0.55))
for k,v in (('home',home),('nos',nos),('con',con)):json.dump(v,open(SP+k+'3.json','w'))
print('ok',[len(json.dumps(x)) for x in (home,nos,con)])
