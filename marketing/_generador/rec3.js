const { chromium } = require('playwright');
const fs=require('fs');
const B='http://localhost:3000', CO='5a279e59-d107-4341-80a2-f33bb5f71b24';
const VP={width:390,height:844}, FPS=30;
(async()=>{const b=await chromium.launch();
 let ctx=await b.newContext({viewport:VP,locale:'es-ES',timezoneId:'Europe/Madrid'});let p=await ctx.newPage();p.setDefaultTimeout(90000);
 await p.goto(B+'/login');await p.waitForLoadState('networkidle');await p.fill('input[type=email]',process.env.ZZ_EMAIL);await p.fill('input[type=password]',process.env.ZZ_PASSWORD);
 await p.press('input[type=password]','Enter');await p.waitForURL(u=>!u.pathname.startsWith('/login'));
 const state=await ctx.storageState();await ctx.close();
 const c=await b.newContext({viewport:VP,deviceScaleFactor:3,locale:'es-ES',timezoneId:'Europe/Madrid',storageState:state,isMobile:true,hasTouch:true});
 const pg=await c.newPage();pg.setDefaultTimeout(90000);
 let dir,n;
 const shot=async()=>{await pg.screenshot({path:`${dir}/${String(n++).padStart(5,'0')}.jpg`,type:'jpeg',quality:92})};
 const hold=async(sec)=>{const last=`${dir}/${String(n-1).padStart(5,'0')}.jpg`;for(let i=0;i<Math.round(sec*FPS);i++){fs.copyFileSync(last,`${dir}/${String(n++).padStart(5,'0')}.jpg`)}};
 const ease=t=>t<.5?4*t*t*t:1-(-2*t+2)**3/2;
 const scroll=async(dy,sec)=>{const y0=await pg.evaluate(()=>scrollY);const N=Math.round(sec*FPS);for(let i=1;i<=N;i++){await pg.evaluate(y=>scrollTo(0,y),y0+dy*ease(i/N));await shot()}};
 const tap=async(loc)=>{await loc.scrollIntoViewIfNeeded();const bb=await loc.boundingBox();const x=bb.x+bb.width/2,y=bb.y+bb.height/2;
   await pg.evaluate(([x,y])=>{const d=document.createElement('div');d.id='zzt';d.style.cssText=`position:fixed;left:${x}px;top:${y}px;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(47,156,224,.35);border:3px solid rgba(47,156,224,.95);z-index:2147483647;pointer-events:none`;document.body.appendChild(d)},[x,y]);
   for(let i=0;i<9;i++){const t=i/8;await pg.evaluate(([s,o])=>{const d=document.getElementById('zzt');d.style.transform=`scale(${s})`;d.style.opacity=o},[0.6+0.6*t,1-0.5*t]);await shot()}
   await pg.evaluate(()=>document.getElementById('zzt')?.remove());await loc.click()};
 const go=async(r)=>{await pg.goto(B+r);await pg.waitForLoadState('networkidle');await pg.waitForTimeout(500)};
 const seg=async(name,fn)=>{dir='rec2/'+name;fs.mkdirSync(dir,{recursive:true});n=0;await fn();console.log('ok',name,n)};

 if(0)await seg('agenda',async()=>{await go('/citas?view=day&day=2026-12-07');await shot();await hold(1.0);await scroll(330,1.3);await hold(0.5);
   const nx=pg.locator('a:visible').filter({hasText:'→'}).first();const h=await nx.getAttribute('href');await tap(nx);await pg.waitForTimeout(1200);if(!pg.url().includes('2026-12-08'))await pg.goto(B+h);await pg.waitForLoadState('networkidle');await pg.waitForTimeout(500);await pg.evaluate(()=>scrollTo(0,330));await shot();await hold(1.2)});
 if(0)await seg('pacientes',async()=>{await go('/contactos');await shot();await hold(1.0);await scroll(420,1.5);await hold(1.0)});
 await seg('reserva',async()=>{await c.clearCookies();await go('/reservar/'+CO);await shot();await hold(1.0);
   const d=pg.locator('a:visible[href*="day=2026-12-09"]').first();let h=await d.getAttribute('href');await tap(d);await pg.waitForTimeout(1200);if(!pg.url().includes('day=2026-12-09'))await pg.goto(B+h);await pg.waitForLoadState('networkidle');await pg.waitForTimeout(500);await shot();await hold(1.0);
   const t=pg.locator('a:visible[href*="at="]').nth(2);h=await t.getAttribute('href');await tap(t);await pg.waitForTimeout(1200);if(!pg.url().includes('at='))await pg.goto(B+h);await pg.waitForLoadState('networkidle');await pg.waitForTimeout(500);await shot();await hold(0.6);
   const inputs=pg.locator('input:visible:not([type=checkbox]):not([type=hidden])');const cnt=await inputs.count();console.log('inputs',cnt);
   const vals=['Lucía Navarro','612 345 678'];for(let k=0;k<Math.min(2,cnt);k++){const inp=inputs.nth(k);await inp.scrollIntoViewIfNeeded();for(const ch of vals[k]){await inp.pressSequentially(ch);await shot()}await hold(0.2)}
   const btn=pg.getByRole('button',{name:'Confirmar cita'});await btn.scrollIntoViewIfNeeded();await shot();await hold(0.8);
   const bb=await btn.boundingBox();await pg.evaluate(([x,y])=>{const d=document.createElement('div');d.id='zzt';d.style.cssText=`position:fixed;left:${x}px;top:${y}px;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(47,156,224,.35);border:3px solid rgba(47,156,224,.95);z-index:2147483647;pointer-events:none`;document.body.appendChild(d)},[bb.x+bb.width/2,bb.y+bb.height/2]);
   for(let i=0;i<9;i++){const t=i/8;await pg.evaluate(([s,o])=>{const d=document.getElementById('zzt');d.style.transform=`scale(${s})`;d.style.opacity=o},[0.6+0.6*t,1-0.5*t]);await shot()}});
 await b.close()})();
