/* ==========================================================
   NOTICIAS DE LA ACADEMIA
   Para añadir una noticia, copia un bloque { ... } y cambia los datos.
   - fecha: AAAA-MM-DD (las más nuevas salen primero)
   - img: ruta de la foto (deja '' y saldrá el logo)
   - destacada: true = puede salir en el tablón de la portada
   - texto: cada párrafo entre comillas, separados por comas
   ========================================================== */
const NOTICIAS = [
 {id:'matricula-intensivo-2027',fecha:'2026-12-18',destacada:true,img:'img/n-matricula.svg',
  titulo:'Abrimos la matrícula del Intensivo PT Andalucía 2027',
  resumen:'De enero a junio, con clases online y opción semipresencial. Plazas limitadas para mantener los grupos reducidos.',
  texto:['Ya está abierta la matrícula del <b>Intensivo de Pedagogía Terapéutica para Andalucía 2027</b>. Empezamos en enero y trabajamos hasta el día de la prueba.',
   'Las clases son online entre semana y todas quedan grabadas. Si prefieres venir en persona, tienes la opción semipresencial: un día a la semana, por la tarde o el sábado por la mañana.',
   'Mantenemos los grupos pequeños para poder corregir a cada alumna y alumno de forma individual. Por eso las plazas son limitadas.',
   'Si quieres reservar la tuya o tienes dudas, escríbenos desde el formulario de la web y te contamos precio y horarios.']},
 {id:'grupo-sabados',fecha:'2026-12-10',destacada:true,img:'',
  titulo:'Nuevo grupo semipresencial los sábados por la mañana',
  resumen:'Pensado para quienes trabajan entre semana. Misma preparación y mismos materiales, en sesión presencial de sábado.',
  texto:['Muchas de vosotras trabajáis entre semana y nos habéis pedido un horario compatible. Abrimos un <b>grupo semipresencial los sábados por la mañana</b>.',
   'Tendrás exactamente lo mismo que el resto: clases grabadas, materiales, simulacros y tu plan de apoyo individualizado.',
   'Las plazas de este grupo son muy pocas. Si te interesa, resérvala cuanto antes.']},
 {id:'simulacro-presencial',fecha:'2026-11-27',destacada:true,img:'img/n-simulacro.svg',
  titulo:'Simulacros a tiempo real: así los hacemos',
  resumen:'Mismo tiempo, mismo formato y corrección individual. Para que el día del examen no haya sorpresas.',
  texto:['Durante el curso hacemos <b>simulacros online y presenciales</b> con el mismo tiempo y el mismo formato que la prueba real.',
   'Después de cada simulacro recibes tu corrección individual con lo que has hecho bien y lo que tienes que mejorar.',
   'En la recta final, en mayo y junio, hacemos simulacros completos y ensayamos la defensa oral delante de un tribunal.']},
 {id:'como-es-la-prueba',fecha:'2026-11-12',destacada:false,img:'',
  titulo:'¿Cómo es la oposición de PT en Andalucía?',
  resumen:'Una prueba de conocimientos y otra de aptitud pedagógica. Te explicamos cómo trabajamos cada parte.',
  texto:['La oposición al Cuerpo de Maestros en la especialidad de Pedagogía Terapéutica tiene <b>dos pruebas</b>.',
   '<b>Prueba de conocimientos:</b> desarrollo por escrito de un tema y resolución de un supuesto práctico.',
   '<b>Prueba de aptitud pedagógica:</b> presentación y defensa de tu programación didáctica y exposición de una unidad didáctica ante el tribunal.',
   'En el curso trabajamos las dos desde el primer mes, para que llegues a junio con el temario, los supuestos, la programación y la defensa preparados.',
   'Cuando se publique la convocatoria oficial actualizaremos esta información con los detalles.']},
 {id:'pap',fecha:'2026-10-30',destacada:false,img:'',
  titulo:'Qué es el Plan de Apoyo Individualizado (PAP)',
  resumen:'Cada alumna tiene su propio plan: objetivos semanales, seguimiento y ajustes según cómo vaya.',
  texto:['El <b>Plan de Apoyo Individualizado</b> es tu hoja de ruta personal dentro del curso.',
   'Al empezar hacemos un diagnóstico inicial y, a partir de ahí, fijamos objetivos semanales según tu punto de partida y el tiempo que tienes.',
   'Cada pocas semanas revisamos contigo cómo vas y ajustamos el plan.']},
 {id:'programacion',fecha:'2026-10-16',destacada:false,img:'',
  titulo:'Programación y unidades didácticas: empezamos desde el primer mes',
  resumen:'No lo dejes para el final. Te guiamos paso a paso hasta tener tu programación lista para defender.',
  texto:['La programación didáctica es una de las partes que más pesa y a la que más tiempo hay que dedicar.',
   'Por eso empezamos a trabajarla desde el principio, con plantillas, ejemplos y <b>correcciones individuales</b> de cada borrador.',
   'Al final del curso ensayamos la defensa oral para que llegues con seguridad.']},
 {id:'bienvenida',fecha:'2026-10-01',destacada:false,img:'',
  titulo:'Bienvenidas a la nueva web de Oposiciones GARO',
  resumen:'Aquí publicaremos novedades del curso, fechas importantes y avisos de la convocatoria.',
  texto:['Estrenamos web. Aquí iremos publicando las <b>novedades de la academia</b>, fechas importantes y toda la información de la convocatoria en cuanto salga.',
   'Si eres alumna, el acceso al aula está arriba, en el botón “Aula virtual”.']}
];

/* ====== a partir de aquí no hace falta tocar nada ====== */
const MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const fmt=f=>{const [y,m,d]=f.split('-');return `${+d} de ${MESES[m-1]} de ${y}`};
const ordenadas=()=>[...NOTICIAS].sort((a,b)=>b.fecha.localeCompare(a.fecha));
const cover=n=>n.img?`<div class="cv"><img src="${n.img}" alt="" loading="lazy"></div>`:`<div class="cv logo"><img src="logo.svg" alt=""></div>`;
const esNueva=n=>(Date.now()-new Date(n.fecha))/864e5<21;

function tablon(el){
 const o=ordenadas();let d=o.filter(n=>n.destacada).slice(0,3);
 if(d.length<3)d=d.concat(o.filter(n=>!d.includes(n)).slice(0,3-d.length));
 el.innerHTML=d.map(n=>`<article class="pin" data-id="${n.id}">${esNueva(n)?'<span class="new">Nuevo</span>':''}${cover(n)}<div class="bd"><span class="date">${fmt(n.fecha)}</span><h3 class="nt">${n.titulo}</h3><p class="ex">${n.resumen}</p><button class="rm">Ver más</button></div></article>`).join('');
}
function listado(el){
 el.innerHTML=ordenadas().map((n,i)=>`<article class="card-n${i===0?' big':''}" data-id="${n.id}">${cover(n)}<div class="bd"><span class="date">${fmt(n.fecha)}</span><h3 class="nt">${n.titulo}</h3><p class="ex">${n.resumen}</p><button class="rm">Ver más</button></div></article>`).join('');
}

/* lector */
const R=document.createElement('div');R.className='reader';R.innerHTML='<article class="art" role="dialog" aria-modal="true"></article>';
document.body.appendChild(R);
function abrir(id,push=true){
 const n=NOTICIAS.find(x=>x.id===id);if(!n)return;
 R.firstChild.innerHTML=`<button class="x" aria-label="Cerrar">×</button>${cover(n)}<div class="in"><span class="date">${fmt(n.fecha)}</span><h1>${n.titulo}</h1><div class="tx">${n.texto.map(p=>`<p>${p}</p>`).join('')}</div><div class="foot"><a class="more" href="noticias.html">Todas las noticias</a><a class="btn b-gold" href="index.html#reserva">Reserva tu plaza</a></div></div>`;
 R.classList.add('on');document.body.classList.add('lock');R.scrollTop=0;
 if(push)history.pushState(null,'','#'+id);
 R.querySelector('.x').focus();
}
function cerrar(){if(!R.classList.contains('on'))return;R.classList.remove('on');document.body.classList.remove('lock');if(NOTICIAS.some(n=>'#'+n.id===location.hash))history.pushState(null,'',location.pathname)}
R.addEventListener('click',e=>{if(e.target===R||e.target.closest('.x'))cerrar()});
addEventListener('keydown',e=>{if(e.key==='Escape')cerrar()});
document.addEventListener('click',e=>{const c=e.target.closest('[data-id]');if(c&&!R.contains(c))abrir(c.dataset.id)});
const desdeHash=()=>{const id=location.hash.slice(1);NOTICIAS.some(n=>n.id===id)?abrir(id,false):cerrar()};
addEventListener('popstate',desdeHash);addEventListener('DOMContentLoaded',desdeHash);
