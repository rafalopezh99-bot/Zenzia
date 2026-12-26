const hd=document.getElementById('hd'),bg=document.getElementById('bg');
bg.onclick=()=>bg.setAttribute('aria-expanded',hd.classList.toggle('open'));
document.querySelectorAll('.links a').forEach(a=>a.addEventListener('click',()=>{hd.classList.remove('open');bg.setAttribute('aria-expanded',false)}));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const f=document.getElementById('fres');
if(f)f.onsubmit=e=>{e.preventDefault();const b=f.querySelector('button'),ok=document.getElementById('okres');b.disabled=true;b.textContent='Enviando…';
fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
.then(r=>{if(!r.ok)throw 0;ok.textContent='¡Recibido! Te escribimos en breve.';ok.style.display='block';b.textContent='Enviado';f.reset()})
.catch(()=>{ok.textContent='No se ha podido enviar. Escríbenos a oposicionesgaro@gmail.com';ok.style.display='block';b.disabled=false;b.textContent='Enviar'})};
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=document.querySelector(a.getAttribute('href'));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'',a.getAttribute('href'))}));
