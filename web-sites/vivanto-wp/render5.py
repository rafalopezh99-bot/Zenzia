src=open('render_static.py').read().split("NAV='''")[0]
exec(src)
import glob,re
for f in glob.glob(OUT+'*.html'):os.remove(f)
_bg=bgstyle
def bgstyle(s):
    st=_bg(s)
    if 'vivanto-f107' in st:st=st.replace('background-position:center;','background-position:center 22%;')
    if 'vivanto-f89.jpg' in st and 'min-height' in st:st=st.replace('background-position:center;','background-position:center 12%;')
    if 'vivanto-f88.jpg' in st:st=st.replace('background-position:center;','background-position:center 0%;')
    return st
LOGO='logo.png'
NAV=f'''<header class="vvn"><a href="index.html" class="vvn-l"><img src="{LOGO}" alt="Vivanto"></a><button class="vvn-b" onclick="this.parentNode.classList.toggle('o')" aria-label="Menú">☰</button><nav><a href="index.html">Inicio</a><a href="bodas.html">Bodas</a><a href="galeria.html">Galería</a><a href="nosotros.html">Nosotros</a><a href="contacto.html">Contacto</a><a href="blog.html">Blog</a><span class="vvn-lang"></span></nav></header><script>(function(){{var h=document.querySelector('.vvn');if(h&&h.parentNode!==document.body){{document.body.insertBefore(h,document.body.firstChild)}}function f(){{var g=document.getElementById('flags'),s=document.querySelector('.vvn-lang');if(!s)return;if(g){{s.appendChild(g)}}else if(!s.innerHTML){{s.innerHTML='<span title="Español">🇪🇸</span><span title="English">🇺🇸</span>'}}}}if(document.readyState!='loading')f();else document.addEventListener('DOMContentLoaded',f)}})();</script>
<style>[data-elementor-type="jet_header"],#masthead,.vv-cabecera{{display:none!important}}html body .vvn .vvn-lang a.nturl{{display:inline-block!important;width:24px!important;height:24px!important;min-height:0!important;padding:0!important;margin:0 5px!important;border:0!important;line-height:24px!important;font-size:0!important;overflow:hidden!important;flex:0 0 24px!important}}@media(max-width:1024px){{html body .vvn .vvn-lang{{justify-content:center!important;width:100%!important;padding:6px 0 14px!important}}html body .vvn .vvn-lang #flags,html body .vvn .vvn-lang #flags>div{{justify-content:center!important;margin:0 auto!important;float:none!important;width:auto!important}}html body .vvn .vvn-lang ul{{float:none!important}}}}html body .vvn .vvn-lang ul,html body .vvn .vvn-lang li{{display:inline-flex!important;padding:0!important;margin:0!important;list-style:none!important;width:auto!important}}.vvn-lang{{display:flex;gap:6px;align-items:center;font-size:18px}}.vvn-lang #flags{{display:flex!important}}.vvn-lang #flags a{{margin:0 2px}}.vvn{{position:sticky;top:0;z-index:999;display:flex;align-items:center;justify-content:space-between;padding:8px 4%;background:#0E0D0B;border-bottom:1px solid rgba(201,162,75,.35);font-family:Jost,sans-serif}}.vvn-l img{{height:46px;width:auto;display:block}}.vvn nav{{display:flex;gap:34px;align-items:center}}.vvn nav a{{color:#fff;text-decoration:none;font-size:.85rem;letter-spacing:.14em;text-transform:uppercase}}.vvn nav a:hover{{color:#C9A24B}}.dd{{position:relative}}.ddm{{display:none;position:absolute;top:100%;left:-16px;padding:14px 0;background:#0E0D0B;min-width:230px;border:1px solid rgba(201,162,75,.3)}}.dd:hover .ddm{{display:block}}.ddm a{{display:block;padding:9px 18px}}.vvn-b{{display:none;background:none;border:0;font-size:30px;color:#fff}}@media(max-width:1024px){{.vvn-b{{display:block}}.vvn nav{{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;gap:0;background:#0E0D0B}}.vvn.o nav{{display:flex}}.vvn nav a{{padding:14px;display:block;text-align:center}}.ddm{{display:block;position:static;border:0;padding:0}}.ddm a{{font-size:.75rem;color:#C9A24B}}}}</style>'''
CARN={'vivanto-deco122.jpg','vivanto-f73.jpg','vivanto-f75.jpg','vivanto-f98.jpg','vivanto-f87.jpg','vivanto-f106.jpg','vivanto-f108.jpg','vivanto-f82.jpg','vivanto-f115.jpg','vivanto-f79.jpg'}
U12=r'https://vivanto\.com\.uy/wp-content/uploads/2026/12/([a-z0-9-]+\.jpg)'
def opt(doc):
    hi=doc.find('</head>');head,body=doc[:hi],doc[hi:]
    if os.path.exists(OUT+'site.css'):
        head=re.sub(r'<link[^>]*stylesheet[^>]*href=["\']https://vivanto\.com\.uy[^>]*>','',head)
        head=head.replace('<link rel="stylesheet" href="fa/','<link rel="stylesheet" href="site.css"><link rel="stylesheet" href="fa/',1)
    first=[True]
    def im(m):
        n=m.group(1);lz='' if first[0] else ' loading="lazy"';first[0]=False
        if n in CARN:lz=' loading="eager"'
        return f'<img src="img/{n}" srcset="img/m/{n} 760w, img/{n} 1400w" sizes="(max-width:767px) 100vw, 60vw"{lz} decoding="async"'
    body=re.sub(r'<img src="'+U12+'"',im,body)
    body=re.sub(r"background-image:url\('?"+U12+"'?\)",lambda m:f"--bg:url(img/{m.group(1)});--bgm:url(img/m/{m.group(1)})",body)
    body=re.sub(U12,r'img/\1',body)
    body=re.sub(r'<img (?![^>]*loading=)',r'<img loading="lazy" ',body)
    css='<style>[style*="--bg:"]{background-image:var(--bg)!important;background-size:cover;background-position:center}@media(max-width:767px){[style*="--bgm:"]{background-image:var(--bgm)!important}}</style>'
    return head+css+body
SPC='''<style>h1,h2,h3,.elementor-heading-title{hyphens:none!important;-webkit-hyphens:none!important;word-break:normal!important;overflow-wrap:normal!important}html,body{overflow-x:hidden;max-width:100%}@media(max-width:767px){html body .elementor-section.vv-stats .vv-stat-n .elementor-heading-title{font-size:26px!important;line-height:1.1!important;white-space:nowrap}html body .elementor-section.vv-stats .elementor-column.elementor-column{width:29%!important}html body .elementor-section.vv-stats .elementor-column.elementor-column:nth-child(2){width:42%!important}.vv-stats .vv-stat-l .elementor-heading-title{font-size:9.5px!important;letter-spacing:.08em!important}}.elementor-top-section:not(.vv-hero){padding-top:60px!important;padding-bottom:60px!important}.vv-stats{padding-top:34px!important;padding-bottom:34px!important}@media(max-width:767px){.elementor-top-section:not(.vv-hero){padding-top:44px!important;padding-bottom:44px!important}.vv-stats{padding-top:26px!important;padding-bottom:26px!important}.vv-stats .elementor-column{width:33.33%!important}.vv-stats .elementor-heading-title{font-size:1.9rem!important}.vv-stats .elementor-widget-text-editor,.vv-stats p{font-size:.6rem!important;letter-spacing:.08em!important;line-height:1.3!important}}</style>'''
def wrap(fn,body,title):
    doc=f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{title} · Vivanto</title>{sh["head"]}<link rel="stylesheet" href="fa/css/all.min.css">{FIX}{SPC}</head><body class="{sh["bodyc"]}">{NAV}<main class="elementor">{body}</main>{sh["ftr"]}</body></html>'
    doc=doc.replace('href="https://vivanto.com.uy/"','href="index.html"').replace('href="/contacto/"','href="contacto.html"').replace('href="/nosotros/"','href="nosotros.html"')
    doc=opt(doc)
    open(OUT+fn,'w').write(doc)
for k,fn,t in (('home','index.html','Inicio'),('nos','nosotros.html','Nosotros'),('con','contacto.html','Contacto'),('bod','bodas.html','Bodas'),('gal','galeria.html','Galería')):
    wrap(fn,''.join(node(n) for n in json.load(open(SP+k+'5.json'))),t)
wrap('blog.html',open(SP+'blog5.html').read(),'Blog')
for f in glob.glob(OUT+'*.html'):
    t=open(f).read().replace(' loading="lazy"','');open(f,'w').write(t)
print(sorted(os.listdir(OUT)))
