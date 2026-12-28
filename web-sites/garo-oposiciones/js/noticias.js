/* NOTICIAS
   Las noticias están escritas en noticias.html (se editan desde el panel, «Mi web»).
   La primera de la lista es la más reciente. Aquí solo está el lector y el
   tablón de la portada, que muestra las 3 primeras. */
const EDITOR=()=>!!document.getElementById('zz-editor-data');
if(EDITOR())document.documentElement.classList.add('zz-on');

const R=document.createElement('div');R.className='reader';R.innerHTML='<article class="art" role="dialog" aria-modal="true"></article>';
document.body.appendChild(R);
const IT='[data-item],[data-zz-item]',iid=n=>n.getAttribute('data-item')||n.getAttribute('data-zz-item');
const item=id=>[...document.querySelectorAll('#lista > *')].find(n=>iid(n)===id);
function abrir(id,push=true){
 const n=item(id);if(!n)return;
 const q=s=>n.querySelector(s);
 R.firstChild.innerHTML='<button class="x" aria-label="Cerrar">×</button>'+q('.cv').outerHTML+'<div class="in"><span class="date"></span><h1></h1><div class="tx">'+q('.tx').innerHTML+'</div><div class="foot"><a class="more" href="noticias.html">Todas las noticias</a><a class="btn b-gold" href="index.html#reserva">Reserva tu plaza</a></div></div>';
 R.querySelector('.date').textContent=q('.date').textContent;R.querySelector('h1').textContent=q('.nt').textContent;
 R.classList.add('on');document.body.classList.add('lock');R.scrollTop=0;
 if(push)history.pushState(null,'','#'+id);
 R.querySelector('.x').focus({preventScroll:true});
}
function cerrar(){if(!R.classList.contains('on'))return;R.classList.remove('on');document.body.classList.remove('lock');if(location.hash)history.pushState(null,'',location.pathname)}
R.addEventListener('click',e=>{if(e.target===R||e.target.closest('.x'))cerrar()});
addEventListener('keydown',e=>{if(e.key==='Escape')cerrar()});
document.addEventListener('click',e=>{
 if(EDITOR())return;
 const c=e.target.closest('#lista > *');if(c&&iid(c))abrir(iid(c));
});
const desdeHash=()=>{const id=decodeURIComponent(location.hash.slice(1));id&&item(id)?abrir(id,false):cerrar()};
addEventListener('popstate',desdeHash);
if(document.getElementById('lista'))desdeHash();

/* Tablón de la portada: lee las 3 primeras noticias de noticias.html */
function tablon(el){
 if(!el)return;
 fetch('noticias.html').then(r=>r.text()).then(h=>{
  const d=new DOMParser().parseFromString(h,'text/html');
  const ns=[...d.querySelectorAll('#lista > :not(.zz-flag-off)')].filter(n=>iid(n)).slice(0,3)//].slice(0,3);
  el.innerHTML='';
  if(EDITOR()){const t=document.createElement('a');t.href='noticias.html';t.setAttribute('data-zz-goto','noticias.html');t.textContent='✎ Estas 3 novedades salen solas de la página Noticias. Pulsa aquí para editarlas, añadir una nueva o elegir cuáles salen aquí.';t.style.cssText='grid-column:1/-1;display:block;padding:12px 16px;border:2px dashed #f0b429;border-radius:12px;background:#fff8e6;color:#7a4b00;font:600 14px/1.4 sans-serif;text-decoration:none';el.appendChild(t)}
  ns.forEach(n=>{
   const a=document.createElement('a');a.className='pin';a.href='noticias.html#'+encodeURIComponent(iid(n));
   const cv=n.querySelector('.cv').cloneNode(true);
   const bd=document.createElement('div');bd.className='bd';
   bd.innerHTML='<span class="date"></span><h3 class="nt"></h3><p class="ex"></p><span class="rm">Ver más</span>';
   bd.querySelector('.date').textContent=n.querySelector('.date').textContent;
   bd.querySelector('.nt').textContent=n.querySelector('.nt').textContent;
   bd.querySelector('.ex').textContent=n.querySelector('.ex').textContent;
   a.append(cv,bd);el.appendChild(a);
  });
 }).catch(()=>{});
}
