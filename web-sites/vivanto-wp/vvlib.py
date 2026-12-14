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
