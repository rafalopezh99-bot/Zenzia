import json
exec(open('vvlib.py').read())
css=open('vv.css').read()
CSSW=lambda:HT('<style>'+css+'</style>','vv-css')
def lib(i,u):return {"url":u,"id":i,"source":"library"}
UP='https://vivanto.com.uy/wp-content/uploads/'
CERTS=[(718,'2022/02/logo-atlantis.png','Atlantis University'),(719,'2022/02/logo-inebip.png','Instituto Wedding &amp; Event Planner'),(725,'2022/02/logo-union-event3.png','Unión Euroamericana Event Planner')]
def certs(dark=False):
    return sec([col([W('image',{"image":lib(i,UP+u),"image_size":"full"},'',anim=False),H(t,'h3','vv-h3')],33.333,'vv-cert',inner=True) for i,u,t in CERTS],'vv-certs',inner=True)
def bgl(i,u,op):
    s=bgimg('hero',op);s['background_image']=lib(i,UP+u);return s
WA='https://wa.me/59895883365?text='
chan=open('vv-chan.html').read();form=open('vv-form.html').read()
# ---------- NOSOTROS ----------
nos=[
 sec([col([CSSW(),H('Nosotros','span','vv-kicker'),H('El equipo detrás de <em>Vivanto</em>','h1','vv-h1'),
   T('<p>16 años creando bodas con alma, de la primera idea al último abrazo.</p>','vv-text vv-hero-p')],align='center')],
   'vv-hero vv-pagehero vv-dark',(140,90),bgl(7573,'2026/10/nosotros-2-scaled.jpeg',0.6),extra={"height":"min-height","custom_height":{"unit":"vh","size":62},"content_position":"middle"}),
 sec([col([W('image',{"image":lib(7568,UP+'2026/10/nosotros-1.jpeg'),"image_size":"full"},'vv-photo vv-frame')],45),
      col([H('Nuestra historia','span','vv-kicker',align='left'),H('¿Cómo nació <em>Vivanto</em>?',align='left'),
        T('<p>Vivanto nació con nuestra propia boda. Vivimos la ilusión de ese día, pero también el estrés, las preocupaciones y los desafíos de organizarlo todo.</p><p>Esa experiencia nos hizo comprender cuánto puede cambiarlo todo contar con alguien que te acompañe y cuide cada detalle. Así nació nuestro propósito: ayudar a otras parejas a disfrutar el camino hacia su boda con la tranquilidad y el acompañamiento que nosotros hubiéramos querido tener.</p>',align='left'),
        T('<p>«Lo que comenzó con nuestra historia de amor se convirtió en nuestro proyecto de vida.»</p>','vv-quote',align='left')],55)],
   'vv-about',(100,100),bgc('#F8F4EC'),extra={"content_position":"middle","gap":"extended"}),
 sec([col([H('Los fundadores','span','vv-kicker',align='left'),H('Viviana Medina <em>y</em> Antonio Cortés',align='left'),
        T('<p>Desde hace más de 16 años nos dedicamos a crear y organizar bodas, acompañando a más de 250 parejas en uno de los días más importantes de sus vidas.</p><p><strong>Viviana</strong> aporta su experiencia en planificación, gastronomía, pastelería, flores, protocolo y organización. <strong>Antonio</strong>, desde la dirección creativa, transforma ideas en espacios, ambientes y experiencias con identidad.</p><p>Juntos unimos planificación, diseño y creatividad para que cada boda tenga personalidad propia y, sobre todo, para que ustedes puedan disfrutar el camino tanto como el gran día.</p>',align='left'),
        H('Viviana &amp; Antonio','div','vv-sig',align='left')],55),
      col([W('image',{"image":lib(7564,UP+'2026/10/nosotros.jpeg'),"image_size":"full"},'vv-photo vv-frame')],45)],
   'vv-about',(100,100),bgc('#FFFDF8'),extra={"content_position":"middle","gap":"extended"}),
 sec([col([H('16','div','vv-stat-n'),H('años de experiencia','div','vv-stat-l',anim=False)],33.333,mob=33.333),
      col([H('+250','div','vv-stat-n'),H('parejas acompañadas','div','vv-stat-l',anim=False)],33.333,mob=33.333),
      col([H('Wedding Fest','div','vv-stat-n'),H('creadores de la feria','div','vv-stat-l',anim=False)],33.333,mob=33.333)],'vv-stats vv-dark',(44,44),bgc('#0E0D0B')),
 sec([col([H('Nuestra misión','span','vv-kicker'),H('Que disfruten el camino, <em>no solo el día</em>'),
   T('<p>Sabemos lo difícil y estresante que puede resultar planificar una boda. Les damos el asesoramiento de nuestros años de experiencia, hacemos que su inversión sea más eficiente y asumimos toda la logística, cuidando cada detalle para que vivan una experiencia increíble.</p>','vv-text'),
   sec([col([W('icon',{"selected_icon":{"value":"fas fa-hand-holding-heart","library":"fa-solid"},"align":"left"},'',anim=False),H('Trato amable y servicial','h3','vv-h3',align='left')],25,'vv-value',inner=True,mob=100),
        col([W('icon',{"selected_icon":{"value":"fas fa-pencil-ruler","library":"fa-solid"},"align":"left"},'',anim=False),H('Soluciones personalizadas','h3','vv-h3',align='left')],25,'vv-value',inner=True,mob=100),
        col([W('icon',{"selected_icon":{"value":"fas fa-balance-scale","library":"fa-solid"},"align":"left"},'',anim=False),H('Tarifas claras y precisas','h3','vv-h3',align='left')],25,'vv-value',inner=True,mob=100),
        col([W('icon',{"selected_icon":{"value":"fas fa-star","library":"fa-solid"},"align":"left"},'',anim=False),H('Experiencias positivas','h3','vv-h3',align='left')],25,'vv-value',inner=True,mob=100)],'vv-values',inner=True)])],
   'vv-mision',(100,100),bgc('#F8F4EC')),
 sec([col([H('Experiencia, formación y confianza','span','vv-kicker'),H('Certificados <em>internacionales</em>'),
   T('<p>Contamos con capacitación permanente y reconocimientos nacionales e internacionales. Además, somos creadores de <strong>Wedding Fest Uruguay</strong>, la feria de bodas que conecta a parejas y profesionales del sector.</p>','vv-text'),certs()])],
   'vv-certsec',(100,100),bgc('#FFFDF8')),
 sec([col([H('Su boda empieza aquí','span','vv-kicker'),H('¿Empezamos a planificar <em>juntos</em>?','h2','vv-h2'),T('<p>Primera reunión sin costo, de 40 minutos, para conocer su historia.</p>','vv-text vv-hero-p'),
   B('Escribinos por WhatsApp',WA+'Hola%20Vivanto%2C%20queremos%20info%20para%20nuestra%20boda','vv-btn-wa',ext=True,wa=True),B('Ir al formulario','/#contacto','vv-btn-line')],align='center')],
   'vv-cta vv-dark',(110,110),bgl(5762,'2024/11/DSC_9677-scaled.jpg',0.62)),
]
# ---------- CONTACTO ----------
chan2=chan.replace('</a>\n<a href="https://www.instagram','</a>\n<a href="mailto:weddingfest@vivanto.com.uy"><svg><use href="#vvmail"/></svg><span><small>Proveedores y expositores</small>weddingfest@vivanto.com.uy</span></a>\n<a href="https://www.instagram',1)
chan2+='''<div class="vv-meta"><span><small>Horario</small>Lunes a viernes · 10:00 a 17:00 h</span><span><small>Ubicación</small>Uruguay · bodas destino</span></div>
<div class="vv-soc"><a href="https://www.facebook.com/vivantoweddingplanner" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/wedding_planner_uy_es/" target="_blank" rel="noopener">Instagram</a><a href="https://youtube.com/@vivantoweddingplanner" target="_blank" rel="noopener">YouTube</a></div>
<style>.vv-meta{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:4px}.vv-meta span{padding:14px 18px;border:1px dashed var(--line);border-radius:14px;font-family:Jost,sans-serif;color:var(--ink)}.vv-meta small,.vv-soc{font-family:Jost,sans-serif}.vv-meta small{display:block;font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--soft)}.vv-soc{display:flex;gap:22px;margin-top:22px}.vv-soc a{color:var(--ink)!important;font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;border-bottom:1px solid var(--g);padding-bottom:3px}.vv-soc a:hover{color:var(--g)!important}@media(max-width:480px){.vv-meta{grid-template-columns:1fr}}</style>'''
con=[
 sec([col([CSSW(),H('Contacto','span','vv-kicker'),H('Hablemos de <em>su boda</em>','h1','vv-h1'),
   T('<p>Agenden una reunión de 40 minutos, sin costo, para empezar a planificar uno de los días más importantes de sus vidas.</p>','vv-text vv-hero-p'),
   B('WhatsApp directo',WA+'Hola%20Vivanto%2C%20queremos%20agendar%20una%20reuni%C3%B3n','vv-btn-wa',ext=True,wa=True)],align='center')],
   'vv-hero vv-pagehero vv-dark',(140,90),bgl(7650,'2026/12/vivanto-aire.jpg',0.6),extra={"height":"min-height","custom_height":{"unit":"vh","size":62},"content_position":"middle"}),
 sec([col([H('Información','span','vv-kicker',align='left'),H('Estamos para <em>escucharlos</em>',align='left'),
        T('<p>Les respondemos en menos de 24&nbsp;horas. Si prefieren, escríbannos directamente por WhatsApp.</p>',align='left'),HT(chan2,'vv-chan')],42),
      col([HT(form,'vv-formw')],58)],'vv-contact',(100,100),bgc('#F8F4EC'),extra={"gap":"extended"}),
]
for page in (nos,con):
    for s in page:s['settings'].setdefault('_title','')
json.dump(nos,open('nos.json','w'));json.dump(con,open('con.json','w'))
# ---------- HOME: add certs after nosotros ----------
home=json.loads(json.load(open('upd2.json'))['meta']['_elementor_data'])
add=sec([col([H('Experiencia y formación','span','vv-kicker'),H('Certificados <em>internacionales</em>'),
   T('<p>Capacitación permanente y reconocimientos nacionales e internacionales. Y somos los creadores de <strong>Wedding Fest Uruguay</strong>, la feria que conecta a parejas y profesionales del sector.</p>','vv-text'),certs(),
   B('Conocer al equipo','/nosotros/','vv-btn-gold')],align='center')],'vv-certsec',(96,96),bgc('#FFFDF8'))
add['settings']['_title']=''
home.insert(5,add)
json.dump(home,open('home2.json','w'))
print('ok')
