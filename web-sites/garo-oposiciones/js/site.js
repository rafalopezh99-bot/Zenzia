const hd=document.getElementById('hd'),bg=document.getElementById('bg');
bg.onclick=()=>bg.setAttribute('aria-expanded',hd.classList.toggle('open'));
document.querySelectorAll('.links a').forEach(a=>a.addEventListener('click',()=>{hd.classList.remove('open');bg.setAttribute('aria-expanded',false)}));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const f=document.getElementById('fres');
if(f)f.onsubmit=e=>{e.preventDefault();document.getElementById('okres').style.display='block';f.querySelector('button').disabled=true};
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=document.querySelector(a.getAttribute('href'));if(!t)return;e.preventDefault();t.scrollIntoView({behavior:'smooth',block:'start'});history.replaceState(null,'',a.getAttribute('href'))}));
