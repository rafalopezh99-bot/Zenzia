const hd=document.getElementById('hd'),bg=document.getElementById('bg');
bg.onclick=()=>bg.setAttribute('aria-expanded',hd.classList.toggle('open'));
document.querySelectorAll('.links a').forEach(a=>a.addEventListener('click',()=>{hd.classList.remove('open');bg.setAttribute('aria-expanded',false)}));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const f=document.getElementById('fres');
if(f)f.onsubmit=e=>{e.preventDefault();const b=f.querySelector('button'),ok=document.getElementById('okres');b.disabled=true;b.textContent='Enviando…';
const fd=new FormData(f),v=k=>(fd.get(k)||'').toString().trim();
// Copia al panel de Zenzia (bandeja de Notificaciones) para que la solicitud quede registrada.
fetch('https://fztomfxebxovgqahkqsy.supabase.co/rest/v1/rpc/public_web_request',{method:'POST',headers:{apikey:'sb_publishable_xP24V2ahFJDonoeqoC2wiw_0Ina4oUO','Content-Type':'application/json'},body:JSON.stringify({p_company:'aea099f4-576c-45bc-aeb6-5e19ce35176b',p_full_name:v('nombre'),p_email:v('email'),p_phone:v('telefono'),p_message:'Web · Me interesa: '+v('interes')})}).catch(()=>{});
fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(fd).toString()})
.then(r=>{if(!r.ok)throw 0;ok.textContent='¡Recibido! Te escribimos en breve.';ok.style.display='block';b.textContent='Enviado';f.reset()})
.catch(()=>{ok.textContent='No se ha podido enviar. Escríbenos a oposicionesgaro@gmail.com';ok.style.display='block';b.disabled=false;b.textContent='Enviar'})};
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=document.querySelector(a.getAttribute('href'));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'',a.getAttribute('href'))}));
