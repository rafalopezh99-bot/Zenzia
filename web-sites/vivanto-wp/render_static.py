import json,html,os
SP='/tmp/claude-0/s/268809450627/scratchpad/vw/'
OUT='/home/user/Zenzia/web-sites/vivanto-antes-despues/nueva/'
os.makedirs(OUT,exist_ok=True)
sh=json.load(open(SP+'shell.json'))
ev=json.load(open(SP+'ev.json'));evm={m['id']:m['source_url'] for m in json.load(open(SP+'evm.json'))}
LINKS={'/nosotros/':'nosotros.html','/contacto/':'contacto.html','#contacto':'contacto.html','/#contacto':'contacto.html'}
def lk(u):return LINKS.get(u,u)
def bgstyle(s):
    st=''
    if s.get('background_background')=='classic':
        if s.get('background_image',{}).get('url'):st+=f"background-image:url('{s['background_image']['url']}');background-size:cover;background-position:center;"
        if s.get('background_color'):st+=f"background-color:{s['background_color']};"
    p=s.get('padding')
    if p:st+=f"padding:{p['top']}px {p['right']}px {p['bottom']}px {p['left']}px;"
    if s.get('height')=='min-height':st+=f"min-height:{s['custom_height']['size']}vh;display:flex;align-items:center;"
    return st
def overlay(s):
    if s.get('background_overlay_background')=='classic':
        return f"<div class='elementor-background-overlay' style='position:absolute;inset:0;background:{s['background_overlay_color']};opacity:{s['background_overlay_opacity']['size']}'></div>"
    return ''
def cards():
    h='<div class="vv-evs" style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:30px">'
    for p in sorted(ev,key=lambda x:x['id'],reverse=True):
        h+=f"<a href='ev-{p['slug']}.html' style='position:relative;display:block;aspect-ratio:3/4;border-radius:16px;overflow:hidden;background:url({evm.get(p['featured_media'],'')}) center/cover'><span style='position:absolute;inset:auto 0 0 0;padding:20px;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff;font-family:Cormorant Garamond,serif;font-size:1.5rem'>{p['title']['raw']}</span></a>"
    return h+'</div><style>@media(max-width:767px){.vv-evs{grid-template-columns:1fr 1fr!important}}</style>'
def widget(w):
    t=w['widgetType'];s=w['settings'];cls=s.get('_css_classes','');al=s.get('align','')
    c=f'elementor-element elementor-widget elementor-widget-{t} {cls}'
    sty=f' style="text-align:{al}"' if al else ''
    if t=='heading':
        tag=s.get('header_size','h2');inner=f'<{tag} class="elementor-heading-title">{s.get("title","")}</{tag}>'
    elif t=='text-editor':inner=s.get('editor','')
    elif t=='html':inner=s.get('html','')
    elif t=='image':inner=f'<img src="{s["image"]["url"]}" alt="Vivanto" loading="lazy" style="width:100%;height:auto">'
    elif t=='button':
        l=s.get('link',{});ic='<i class="fab fa-whatsapp"></i> ' if s.get('selected_icon') else ''
        inner=f'<a class="elementor-button" href="{lk(l.get("url","#"))}"{" target=_blank" if l.get("is_external") else ""}><span class="elementor-button-content-wrapper"><span class="elementor-button-text">{ic}{s.get("text","")}</span></span></a>'
        c+=' elementor-widget__width-auto';sty=' style="display:inline-block;margin:6px"'
    elif t=='icon':inner=f'<div class="elementor-icon-wrapper"><div class="elementor-icon"><i class="{s["selected_icon"]["value"]}"></i></div></div>'
    elif t=='jet-listing-grid':inner=cards()
    else:inner=''
    return f'<div class="{c}"{sty}><div class="elementor-widget-container">{inner}</div></div>'
def node(n):
    if n['elType']=='widget':return widget(n)
    s=n['settings']
    if n['elType']=='column':
        size=s.get('_column_size',100)
        return f'<div class="elementor-column elementor-col-{int(size)} {s.get("css_classes","")}" style="width:{size}%"><div class="elementor-widget-wrap elementor-element-populated">'+''.join(node(e) for e in n['elements'])+'</div></div>'
    inner=''.join(node(e) for e in n['elements'])
    cid=f' id="{s["_element_id"]}"' if s.get('_element_id') else ''
    mw='' if n.get('isInner') else 'max-width:1140px;'
    return f'<section{cid} class="elementor-section {"elementor-inner-section" if n.get("isInner") else "elementor-top-section"} {s.get("css_classes","")}" style="position:relative;{bgstyle(s)}">{overlay(s)}<div class="elementor-container elementor-column-gap-default" style="{mw}margin:0 auto;width:100%;position:relative;display:flex;flex-wrap:wrap">{inner}</div></section>'
FIX='<style>@media(max-width:767px){.elementor-column{width:100%!important}}.elementor-column{box-sizing:border-box}.vv-values .elementor-column,.vv-stats .elementor-column{min-width:0}</style>'
def page(fn,data,title):
    body=''.join(node(n) for n in data)
    hdr=sh['hdr'].replace('href="https://vivanto.com.uy/nosotros/"','href="nosotros.html"').replace('href="https://vivanto.com.uy/contacto/"','href="contacto.html"').replace('href="https://vivanto.com.uy/"','href="index.html"')
    doc=f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{title} · Vivanto (propuesta)</title>{sh["head"]}<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">{FIX}</head><body class="{sh["bodyc"]}">{hdr}<main class="elementor">{body}</main>{sh["ftr"]}</body></html>'
    open(OUT+fn,'w').write(doc)
page('index.html',json.load(open(SP+'home3.json')),'Inicio')
page('nosotros.html',json.load(open(SP+'nos3.json')),'Nosotros')
page('contacto.html',json.load(open(SP+'con3.json')),'Contacto')
for k,fn,t in (('serv','servicios.html','Servicios'),('bod','ev-bodas-tradicionales.html','Bodas'),('des','ev-bodas-destino.html','Bodas destino'),('air','ev-matrimonio-igualitario.html','Bodas al aire libre'),('dec','ev-cumpleanos-de-15.html','Diseño y decoración')):
    page(fn,json.load(open(SP+k+'4.json')),t)
import re,glob
MAP={'https://vivanto.com.uy/servicios/':'servicios.html','https://vivanto.com.uy/blog/':'blog.html','https://vivanto.com.uy/nosotros/':'nosotros.html','https://vivanto.com.uy/contacto/':'contacto.html','https://vivanto.com.uy/':'index.html'}
for sl in ('bodas-tradicionales','bodas-destino','matrimonio-igualitario','cumpleanos-de-15'):MAP[f'https://vivanto.com.uy/eventos/{sl}/']=f'ev-{sl}.html'
b=open(SP+'snap-blog.html').read()
b=b.replace('<head>','<head><meta name="robots" content="noindex">',1)
open(OUT+'blog.html','w').write(b)
for f in glob.glob(OUT+'*.html'):
    h=open(f).read()
    for a,c in MAP.items():h=h.replace(f'href="{a}"',f'href="{c}"').replace(f"href='{a}'",f"href='{c}'")
    open(f,'w').write(h)
print('ok')
