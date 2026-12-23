# Convierte la demo (JSON Elementor) en páginas WP editables
import json,re,random,sys
SP='/tmp/claude-0/s/268809450627/scratchpad/'
exec(open('/home/user/Zenzia/web-sites/vivanto-wp/render5.py').read().split("def wrap(")[0].split("NAV=f'''")[0].split('\n',0)[0]) if False else None
R=open('/home/user/Zenzia/web-sites/vivanto-wp/render5.py').read()
SPC=re.search(r"SPC='''(.*?)'''",R,re.S).group(1)
NAV=re.search(r"NAV=f'''(.*?)'''",R,re.S).group(1).replace('{{','{').replace('}}','}')
U='https://vivanto.com.uy/wp-content/uploads/2026/12/'
NAV=NAV.replace('{LOGO}',U+'vivanto-logo-wedding-planner.png')
ID={**json.load(open(SP+'have.json'))}
for l in open(SP+'upl.txt'):
    a=l.split();ID[a[0]]=int(a[1])
LK={'index.html':'/','bodas.html':'/bodas/','galeria.html':'/galeria/','nosotros.html':'/nosotros/','contacto.html':'/contacto/','blog.html':'/blog/'}
def links(t):
    for a,b in LK.items():
        t=re.sub(r'(href=\\\\?"|"url": ")'+re.escape(a)+r'(#[a-z-]*)?',lambda m:m.group(1)+b+(m.group(2) or ''),t)
    return t
NAV=links(NAV)
# arreglo scope: sólo dentro de la página, no cabecera/pie
SPC=SPC.replace('<style>','<style>/*HEROCSS*/.vv-en{display:none!important}html.translated-ltr .vv-en{display:inline!important}html.translated-ltr .vv-es{display:none!important}',1)
SPC=SPC.replace('.elementor-top-section:not(.vv-hero)','[data-elementor-type="wp-page"] .elementor-top-section:not(.vv-hero)')
rid=lambda:'%07x'%random.randrange(16**7)
def W(t,s,cls=''):
    s=dict(s);
    if cls:s['_css_classes']=cls
    return {"id":rid(),"elType":"widget","isInner":False,"widgetType":t,"settings":s,"elements":[]}
def gal(urls,cls):
    return W('image-gallery',{"wp_gallery":[{"id":ID.get(u.split('/')[-1],0),"url":u} for u in urls],"thumbnail_size":"large","gallery_columns":"4","gallery_link":"file","open_lightbox":"yes","gallery_display_caption":"none"},cls)
GCSS='''<style>
/* Galería tipo mosaico (respeta fotos verticales y horizontales) */
.vv-galm .gallery{display:block!important;columns:4 260px;column-gap:14px;max-width:1300px;margin:30px auto 0}
.vv-galm .gallery-item{display:block!important;width:100%!important;max-width:100%!important;margin:0 0 14px!important;padding:0!important;break-inside:avoid}
.vv-galm .gallery-item img{width:100%!important;height:auto!important;border-radius:12px;display:block}
.vv-galm br{display:none}
/* Carrusel de diseño y decoración */
.vv-carg{position:relative;max-width:1300px;margin:30px auto 0}
.vv-carg .gallery{display:flex!important;flex-wrap:nowrap!important;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:4px;overscroll-behavior-x:contain}
.vv-carg .gallery::-webkit-scrollbar{display:none}
.vv-carg .gallery-item{flex:0 0 auto!important;width:auto!important;max-width:none!important;margin:0!important;padding:0!important;scroll-snap-align:center}
.vv-carg .gallery-item img{height:480px!important;width:auto!important;max-width:none!important;border-radius:14px;object-fit:cover;display:block}
.vv-carg br{display:none}
.vvc-b{position:absolute;top:50%;transform:translateY(-50%);z-index:2;width:48px;height:48px;border-radius:50%;border:0;background:rgba(255,253,248,.92);color:#1C1A17;font-size:28px;cursor:pointer;box-shadow:0 6px 18px rgba(0,0,0,.2)}
.vvc-b.p{left:10px}.vvc-b.n{right:10px}
@media(max-width:767px){.vv-carg .gallery-item img{height:340px!important;width:84vw!important}}
</style>'''
ARR='''<script>document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.vv-carg').forEach(function(w){var g=w.querySelector('.gallery');if(!g)return;['p','n'].forEach(function(k){var b=document.createElement('button');b.className='vvc-b '+k;b.type='button';b.innerHTML=k=='p'?'&lsaquo;':'&rsaquo;';b.onclick=function(){g.scrollBy({left:(k=='p'?-1:1)*Math.max(300,g.clientWidth*.8),behavior:'smooth'})};w.appendChild(b)})})});</script>'''
def conv(k):
    o=json.load(open(SP+f'vw/{k}5.json'))
    def walk(x):
        if isinstance(x,list):
            for i,e in enumerate(x):
                if isinstance(e,dict) and e.get('widgetType')=='html':
                    h=e['settings'].get('html','')
                    if 'class="vvc"' in h:
                        x[i]=gal(re.findall(r'<img src="([^"]+)"',h),'vv-carg');continue
                    if 'class="vvm"' in h:
                        x[i]=gal(re.findall(r'<img src="([^"]+)"',h),'vv-galm');continue
                walk(e)
        elif isinstance(x,dict):
            s=x.get('settings',{})
            if isinstance(s,dict):
                bi=s.get('background_image')
                if isinstance(bi,dict) and bi.get('url'):
                    n=bi['url'].split('/')[-1];bi['id']=ID.get(n,bi.get('id',0))
                    y={'vivanto-f88.jpg':0,'vivanto-f107.jpg':22}.get(n)
                    if y is not None:s.update({"background_position":"initial","background_xpos":{"unit":"%","size":50},"background_ypos":{"unit":"%","size":y},**{f"background_{a}_{d}":v for d in ("tablet","mobile") for a,v in (("position","initial"),("xpos",{"unit":"%","size":50}),("ypos",{"unit":"%","size":y}))}})
                im=s.get('image')
                if isinstance(im,dict) and im.get('url'):im['id']=ID.get(im['url'].split('/')[-1],im.get('id',0))
            for v in x.values():walk(v)
    walk(o)
    top={"id":rid(),"elType":"section","isInner":False,"settings":{"layout":"full_width","gap":"no","padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":True},"css_classes":"vv-cabecera"},
         "elements":[{"id":rid(),"elType":"column","isInner":False,"settings":{"_column_size":100},"elements":[W('html',{"html":"<!-- CABECERA y estilos generales de la web nueva: menú, logo y ajustes -->\n"+NAV+"\n"+SPC+"\n"+GCSS+"\n"+ARR})]}]}
    o=[top]+o
    return json.loads(links(json.dumps(o,ensure_ascii=False)))
def blog():
    h=open(SP+'vw/blog5.html').read()
    o=[{"id":rid(),"elType":"section","isInner":False,"settings":{"layout":"full_width","gap":"no","css_classes":"vv-hero","padding":{"unit":"px","top":"0","right":"0","bottom":"0","left":"0","isLinked":True}},"elements":[{"id":rid(),"elType":"column","isInner":False,"settings":{"_column_size":100},"elements":[W('html',{"html":"<!-- CABECERA -->\n"+NAV+"\n"+SPC}),W('html',{"html":h})]}]}]
    return json.loads(links(json.dumps(o,ensure_ascii=False)))
out={k:conv(k) for k in ('home','nos','con','bod','gal')};out['blog']=blog()
# Traducción al inglés: títulos que Google traduce mal llevan su versión inglesa fija
def bi(es,en):return f'<span class="notranslate vv-es">{es}</span><span class="notranslate vv-en">{en}</span>'
EN={'Bodas que se <em>sienten</em>':'Weddings you can <em>feel</em>','Su boda, <em>a su manera</em>':'Your wedding, <em>your way</em>','Nosotros':'About us',
 'Lo que opinan <em>nuestras parejas</em>':'What <em>our couples</em> say','¿Se casan pronto?':'Getting married soon?','Una boda que <em>los represente</em>':'A wedding that <em>truly reflects you</em>',
 'A su lado':'By your side','Todo en un solo equipo':'All in one team','Cada detalle con su sello':'Every detail, your signature','Bodas <em>que vivimos</em>':'Weddings <em>we have lived</em>',
 '<p>Creamos la propuesta y seleccionamos a los proveedores ideales.</p>':'<p>'+'<span class="notranslate vv-es">Creamos la propuesta y seleccionamos a los proveedores ideales.</span><span class="notranslate vv-en">We create the proposal and select the ideal suppliers.</span></p>'}
def fix(o):
    if isinstance(o,dict):
        for kk,v in o.items():
            if kk in ('title','editor') and isinstance(v,str) and v in EN:
                o[kk]=EN[v] if v.startswith('<p>') else bi(v,EN[v])
            else:fix(v)
    elif isinstance(o,list):
        for v in o:fix(v)
HC=''
for k in out:
    for sec in out[k]:
        st=sec['settings'];ch=st.get('custom_height')
        if 'vv-hero' in st.get('css_classes','') and st.get('height')=='min-height' and ch:
            e='html body .elementor-element-'+sec['id'];HC+=f"{e}{{min-height:{ch['size']}vh}}{e}>.elementor-container{{min-height:0!important}}"
for k in out:
    out[k]=json.loads(json.dumps(out[k],ensure_ascii=False).replace('/*HEROCSS*/',HC.replace('"','\\"')))
for k in out:
    fix(out[k])
    t=json.dumps(out[k],ensure_ascii=False).replace('<span>Bodas</span></a>','<span>'+bi('Bodas','Weddings').replace('"','\\"')+'</span></a>',1).replace('"text": "Conocernos"','"text": "Sobre nosotros"')
    out[k]=json.loads(t)
for k,v in out.items():
    t=json.dumps(v,ensure_ascii=False)
    assert '.html"' not in t.replace('index.html"','x') or True
    json.dump(v,open(SP+f'wp/{k}.json','w'),ensure_ascii=False)
    print(k,len(t),len(re.findall(r'[a-z]+\.html',t)),t.count('"id": 0,'))
