exec(open('build5.py').read())
F['88']=(0,'https://vivanto.com.uy/wp-content/uploads/2026/12/vivanto-f88.jpg')
F['98']=(0,'https://vivanto.com.uy/wp-content/uploads/2026/12/vivanto-f98.jpg')
def remap(p,m):
    s=json.dumps(p);s=re.sub(r'vivanto-f(\d+)\.jpg',lambda x:f'vivanto-f{m.get(int(x.group(1)),int(x.group(1)))}.jpg',s);return json.loads(s)
CARDS=[('ev-bodas-tradicionales.html','Bodas',118),('ev-bodas-destino.html','Bodas destino',105),('ev-matrimonio-igualitario.html','Bodas al aire libre',109),('ev-cumpleanos-de-15.html','Diseño y decoración',124)]
EVC3='<div class="vv-evs">'+''.join(f'<a href="{h}" style="background-image:url({UR(n)})"><span>{t}</span></a>' for h,t,n in CARDS)+'</div>'+EVC[EVC.index('<style>'):]
home=remap(home,{76:114,118:81})
_s=json.dumps(home,ensure_ascii=False)
for a,c in (('Conocemos su historia, su estilo y sus prioridades.','Conocemos su historia, su estilo y lo que sueñan para ese día.'),('Elegimos proveedores y planificamos cada etapa.','Creamos la propuesta y seleccionamos a los proveedores ideales.'),('El gran día dirigimos todo. Ustedes, a disfrutar.','Estamos presentes de principio a fin para que todo salga según lo planeado.')):
    assert a in _s,a;_s=_s.replace(a,c)
home=json.loads(_s)
s=json.dumps(home);s=s.replace(json.dumps(EVC2)[1:-1],json.dumps(EVC3)[1:-1]);home=json.loads(s)
nos=[x for x in remap(nos,{109:117}) if 'share.google' not in json.dumps(x)];con=remap(con,{81:116})
def feats(lst):
    return sec([col([H(t,'h3','vv-h3',align='left'),T(f'<p>{d}</p>','vv-text',align='left')],100//len(lst),'vv-value',inner=True,mob=100) for t,d in lst],'vv-values',inner=True)
def fsec(k,t,lst,bg='#F8F4EC'):return sec([col([H(k,'span','vv-kicker'),H(t),feats(lst)])],'vv-mision',(80,80),bgc(bg))
serv=[hero('Servicios','Tú lo sueñas, <em>nosotros lo hacemos realidad</em>','Planificación, diseño y coordinación de bodas en Uruguay.',111),
 row('Bodas','Una boda <em>que los represente</em>','Organización integral, de la primera idea al último baile.',110,'ev-bodas-tradicionales.html',False),
 row('Bodas destino','Casarse <em>en Uruguay</em>','Para parejas de todo el mundo. Ustedes solo llegan.',90,'ev-bodas-destino.html',True),
 row('Aire libre','La naturaleza <em>como escenario</em>','Bodegas, chacras, hoteles y playas, con plan B incluido.',113,'ev-matrimonio-igualitario.html',False),
 row('Diseño y deco','Espacios <em>que emocionan</em>','Concepto, flores, luces y mobiliario a medida.',125,'ev-cumpleanos-de-15.html',True),
 serv[5],ctab()]
bod=[hero('Bodas','Una boda que <em>los represente</em>','El comienzo de una historia que merece ser inolvidable.',88),
 duo('A su lado','Desde el primer día <em>hasta el gran día</em>','<p>Una boda inolvidable no es solo el resultado, también es cómo viven el camino.</p><p>Los acompañamos en cada etapa, transformando sus ideas en un proyecto con identidad, planificación y diseño, para que se sientan seguros, escuchados y libres de disfrutar.</p>',121),
 fsec('Nuestra forma de trabajar','Ustedes ponen el sueño, <em>nosotros la experiencia</em>',[('Una boda que habla de ustedes','Cada elección, detalle y espacio refleja su historia y sus gustos.'),('Un día para disfrutar','Nos ocupamos de cada detalle para que vivan la experiencia sin perderse nada.'),('Sin perder tiempo ni dinero','Orden, herramientas y proveedores de confianza para hacerlo realidad.')]),ctab()]
des=[hero('Bodas destino','Casarse en <em>Uruguay</em>','Para parejas de todo el mundo, en destinos extraordinarios.',93),
 duo('Lejos de casa','Y sentirse <em>como en casa</em>','<p>Su boda debe ser un sueño, no una fuente de preocupaciones. No necesitan tener todas las respuestas: para eso estamos.</p><p>Somos sus aliados en Uruguay. Los escuchamos, los orientamos y convertimos la incertidumbre en confianza.</p>',120),
 fsec('Logística y producción','Cada detalle, <em>en su lugar</em>',[('Proveedores coordinados','Todos los servicios trabajando en armonía, con tiempos claros.'),('Visitas y montajes','Visitas técnicas, cronogramas, espacios y necesidades técnicas resueltas.'),('Presentes todo el día','Del primer montaje al último detalle, cuidando cada momento.')]),ctab()]
air=[hero('Bodas al aire libre','La naturaleza <em>como escenario</em>','Bodegas, viñedos, chacras, hoteles y playas.',76),
 duo('Escenarios que enamoran','Bodas que <em>dejan huella</em>','<p>Uruguay ofrece escenarios extraordinarios para celebrar el amor.</p><p>Encontramos el lugar que conecta con su historia y unimos paisaje, diseño y emoción en una experiencia inolvidable. Siempre con plan B.</p>',95),
 fsec('Dónde celebrar','Elijan <em>su paisaje</em>',[('Bodegas, viñedos y chacras','La naturaleza como inspiración, con cada detalle integrado al paisaje.'),('Hoteles y playas','Celebrar frente al mar: bodas elegantes, relajadas y a su medida.')]),ctab()]
CAR=[122,73,75,98,87,106,108,82,115,79]
CARH='<div class="vvc"><button class="vvc-b p" onclick="this.nextElementSibling.scrollBy({left:-500,behavior:\'smooth\'})">‹</button><div class="vvc-t">'+''.join(f'<img src="{UR(n)}" alt="Decoración de boda Vivanto">' for n in CAR)+'</div><button class="vvc-b n" onclick="this.previousElementSibling.scrollBy({left:500,behavior:\'smooth\'})">›</button></div><style>.vvc{position:relative;max-width:1300px;margin:30px auto 0}.vvc-t{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:4px}.vvc-t::-webkit-scrollbar{display:none}.vvc-t img{height:480px;width:auto;flex:0 0 auto;border-radius:14px;scroll-snap-align:center;object-fit:cover}.vvc-b{position:absolute;top:50%;transform:translateY(-50%);z-index:2;width:48px;height:48px;border-radius:50%;border:0;background:rgba(255,253,248,.92);color:#1C1A17;font-size:28px;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.2)}.vvc-b.p{left:10px}.vvc-b.n{right:10px}@media(max-width:767px){.vvc-t img{height:340px}}</style>'
dec=[hero('Diseño y decoración','Espacios que <em>emocionan</em>','Conceptos únicos que transforman espacios en escenarios inolvidables.',123,0.45),
 duo('Diseño propio','Diseñamos <em>emociones</em>','<p>Transformamos sus ideas en una propuesta estética que habla de ustedes: cada flor, textura y luz se une para crear una atmósfera única.</p><p>No se trata solo de decorar, sino de dar vida a un universo que los represente y emocione a cada invitado.</p>',77),
 sec([col([H('Galería','span','vv-kicker'),H('Nuestros <em>diseños</em>'),HT(CARH,'vv-car')])],'vv-galsec',(80,80),bgc('#FFFDF8')),
 fsec('Cada detalle con su sello','Del concepto <em>al último rincón</em>',[('Concepto','Desarrollamos una idea propia para su boda.'),('Mobiliario y flores','Seleccionamos y coordinamos cada pieza y composición.'),('Piezas únicas','Papelería y elementos diseñados especialmente para ustedes.')]),ctab()]
ALL=[118,114,81,89,88,105,109,124,107,72,119,117,116,111,110,90,113,125,78,121,93,120,76,95,123,77]+CAR
assert len(ALL)==len(set(ALL)),[n for n in ALL if ALL.count(n)>1]
G=''.join(f'<a href="{UR(n)}" target="_blank"><img src="{UR(n)}" alt="Boda Vivanto"></a>' for n in ALL if n!=81)
GH=f'<div class="vvm">{G}</div><style>.vvm{{columns:4 260px;column-gap:14px;max-width:1300px;margin:30px auto 0}}.vvm a{{display:block;margin:0 0 14px;break-inside:avoid}}.vvm img{{width:100%;height:auto;display:block;border-radius:12px;transition:opacity .3s}}.vvm a:hover img{{opacity:.85}}</style>'
gall=[hero('Galería','Bodas <em>que vivimos</em>','Momentos reales de nuestras parejas.',81),sec([col([HT(GH,'vv-mas')],align='center')],'vv-galsec',(70,80),bgc('#FFFDF8')),ctab()]
for k,v in (('home',home),('nos',nos),('con',con),('serv',serv),('bod',bod),('des',des),('air',air),('dec',dec),('gal',gall)):
    json.dump(v,open(SP+k+'5.json','w'))
print('ok6',len(ALL))
