// Animated scenes plus layout and feedback improvements.
(()=>{
const SCENE={zap:'zap',wrench:'wrench',wheat:'wheat',hat:'hat',factory:'factory',nut:'nut',bike:'bike',box:'box',health:'health',shield:'shield',clean:'clean',pin:'pin',gear:'gear',screen:'screen'};
const sceneOf=i=>SCENE[W[i]?.[0]]||'tools', root=document.documentElement, m=document.querySelector('#m'), q=s=>m.querySelector(s);

/* ---------- animated background ---------- */
const cv=document.createElement('canvas');cv.id='scene';cv.setAttribute('aria-hidden','true');document.body.prepend(cv);
const g=cv.getContext('2d'),calm=matchMedia('(prefers-reduced-motion: reduce)'),imgs={};
let info={},cur='village',prev=null,fade=1,mx=0,my=0,px=0,py=0,parts=[],last=0,still=false;
try{still=localStorage.fgStill==='1'}catch(e){}
const moving=()=>!still&&!calm.matches;
const load=n=>imgs[n]||=Object.assign(new Image(),{src:`/bg/${n}.webp`,onload:()=>paint(performance.now())});
// kind: [count, colours, speed x, speed y, size]
const FX={village:[30,['#7fc14a','#e8c84a'],22,26,6],gate:[60,['#c58bff','#7df3ee'],0,-22,5],team:[45,['#c58bff','#7df3ee'],0,-18,5],
library:[40,['#ffe9b0'],4,6,3],zap:[40,['#ffe14d','#fff'],0,90,3],wrench:[45,['#8fd4ff'],0,210,3],wheat:[35,['#fff3a0'],26,-6,4],
hat:[45,['#e8d3a0'],60,5,4],factory:[55,['#ff8a3d','#ffd166'],8,-55,4],nut:[35,['#ffb347'],0,110,3],bike:[35,['#fff27a'],10,-8,4],
box:[40,['#e6d3a8'],5,10,3],health:[28,['#d8fbff'],3,-10,4],shield:[45,['#d9ff7a'],8,-6,4],clean:[35,['#e6fbff'],0,-35,6],
pin:[30,['#7fc14a','#fff'],30,20,5],gear:[35,['#dfe6ea'],6,-40,7],screen:[55,['#6ff7e8'],0,35,4],tools:[35,['#ff9d4d'],3,-28,3]};
const rnd=(n,i)=>{const v=Math.sin(n*12.9+i*78.2)*43758.5;return v-Math.floor(v)};
function seed(n){const f=FX[n];parts=Array.from({length:f[0]},(_,i)=>({x:Math.random(),y:Math.random(),p:Math.random()*7,c:f[1][i%f[1].length],s:.5+Math.random()}))}
function set(n){if(n===cur)return;prev=cur;cur=n;fade=moving()?0:1;load(n);seed(n);paint(performance.now())}
function size(){cv.width=innerWidth;cv.height=innerHeight;paint(performance.now())}
function layer(n,t,a){
const im=load(n),d=info[n];if(!im.complete||!im.width||!d)return;
const W_=cv.width,H=cv.height,z=moving()?1.07+Math.sin(t/9000)*.015:1.06,k=Math.max(W_/1280,H/720)*z,w=1280*k,h=720*k,
x=(W_-w)/2-px*18,y=(H-h)/2-py*12,dark=root.dataset.theme==='dark';
g.globalAlpha=a;
if(d.sky!=='in'){
 const night=dark||d.sky==='night',c=night?['#060a1c','#263a63']:d.sky==='dusk'?['#3f3876','#fa9664']:['#5296e8','#cce4fa'];
 const gr=g.createLinearGradient(0,0,0,H*.7);gr.addColorStop(0,c[0]);gr.addColorStop(1,c[1]);g.fillStyle=gr;g.fillRect(0,0,W_,H);
 if(night){g.fillStyle='#fff';for(let i=0;i<110;i++){g.globalAlpha=a*(.35+.65*Math.abs(Math.sin(t/900+i)));g.fillRect(rnd(i,1)*W_,rnd(i,2)*H*.55,2,2)}g.globalAlpha=a;g.fillStyle='#e8ecff';g.fillRect(W_*.78-px*6,H*.13,52,52)}
 else{g.fillStyle=d.sky==='dusk'?'#ffd9b8':'#fff';g.fillRect(W_*.76-px*6,H*.12,58,58)}
 g.fillStyle=night?'#8b97c4':'#fff';g.globalAlpha=a*(night?.25:.8);
 for(let i=0;i<9;i++){const cw=90+rnd(i,3)*140,cx=((rnd(i,4)*(W_+400)+t*(.006+rnd(i,5)*.012))%(W_+400))-200,cy=20+rnd(i,6)*H*.3;g.fillRect(cx,cy,cw,22);g.fillRect(cx+cw*.2,cy-16,cw*.5,16)}
 g.globalAlpha=a}
g.drawImage(im,x,y,w,h);
if(dark){g.fillStyle='#000';g.globalAlpha=a*.38;g.fillRect(0,0,W_,H)}
// lamps flicker where they are in the picture
g.globalCompositeOperation='lighter';
d.glows.forEach(([gx,gy,r,c],i)=>{const cx=x+gx*w,cy=y+gy*h,R=r*w*(1+(moving()?.12*Math.sin(t/170+i*9)+.08*Math.sin(t/61+i):0)),gr=g.createRadialGradient(cx,cy,0,cx,cy,R);
gr.addColorStop(0,`rgba(${c},.34)`);gr.addColorStop(1,`rgba(${c},0)`);g.globalAlpha=a;g.fillStyle=gr;g.fillRect(cx-R,cy-R,R*2,R*2)});
g.globalCompositeOperation='source-over';g.globalAlpha=1}
function paint(t){
if(prev&&fade<1)layer(prev,t,1);layer(cur,t,fade);
if(!moving())return;const f=FX[cur];
parts.forEach(p=>{const x=(p.x*cv.width+Math.sin(t/900+p.p)*14),y=p.y*cv.height,s=f[4]*p.s;
g.globalAlpha=(.35+.45*Math.abs(Math.sin(t/700+p.p)))*fade;g.fillStyle=p.c;g.fillRect(x,y,s,cur==='wrench'?s*4:s)});g.globalAlpha=1}
function tick(t){requestAnimationFrame(tick);const dt=Math.min(.1,(t-last)/1000);if(dt<.033)return;last=t;if(!moving())return;
const f=FX[cur];parts.forEach(p=>{p.x=(p.x+f[2]*p.s*dt/cv.width+1)%1;p.y=(p.y+f[3]*p.s*dt/cv.height+1)%1});
fade=Math.min(1,fade+dt*1.6);px+=(mx-px)*.06;py+=(my-py)*.06;paint(t)}
addEventListener('pointermove',e=>{mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1});
addEventListener('resize',size);
fetch('/bg/scenes.json').then(r=>r.json()).then(d=>{info=d;seed(cur);size();requestAnimationFrame(tick)});

/* ---------- motion switch, messages ---------- */
const mo=document.createElement('button');mo.id='motion';
const label=()=>{mo.innerHTML=(still?'▶':'❚❚')+`<span>${still?'Play':'Pause'} motion</span>`;mo.setAttribute('aria-label',still?'Play background motion':'Pause background motion')};
mo.onclick=()=>{still=!still;try{localStorage.fgStill=still?'1':''}catch(e){}fade=1;label();paint(performance.now())};label();
document.querySelector('#theme').after(mo);
document.querySelector('#theme').addEventListener('click',()=>paint(performance.now()));
const box=document.createElement('div');box.id='toast';box.setAttribute('role','alert');document.body.append(box);
window.alert=t=>{const d=document.createElement('div');d.textContent=t;box.append(d);setTimeout(()=>d.remove(),4500)};

/* ---------- layout ---------- */
const steps=n=>`<ol class="steps">${['Choose work','Choose task','Inspect','Report'].map((s,i)=>`<li ${i===n?'aria-current="step"':''}>${s}</li>`).join('')}</ol>`;
const nav=id=>['home','rep','rev'].forEach(i=>document.getElementById(i).setAttribute('aria-current',i===id?'page':'false'));
function arrangeHome(){
const h2=[...m.children].find(e=>e.tagName==='H2'),frame=q('.frame'),tasks=q('#tasks'),name=q('#name'),resume=q('#resume')?.closest('.card');
const stats=[...m.children].find(e=>e.classList.contains('grid')),history=[...m.children].find(e=>e.classList.contains('card')&&e.querySelector('h3'));
const find=document.createElement('input');find.className='full';find.type='search';find.placeholder='Search your work, for example plumber or crop';find.setAttribute('aria-label','Search work types');
find.oninput=()=>frame.querySelectorAll('[data-w]').forEach(c=>c.hidden=!c.textContent.toLowerCase().includes(find.value.toLowerCase()));
const more=document.createElement('details');more.className='more';more.innerHTML='<summary>Your details and inspection history</summary>';
more.append(name,...[stats,history].filter(Boolean));
h2.insertAdjacentHTML('beforebegin',steps(0));
if(resume)q('.steps').before(resume);
h2.after(find,frame,tasks,more);
new MutationObserver(()=>{if(!tasks.firstChild||tasks.querySelector('.close'))return;
 const c=document.createElement('button');c.className='close';c.textContent='Close';c.onclick=()=>{tasks.innerHTML='';set('village')};tasks.prepend(c);
 tasks.setAttribute('role','dialog');tasks.setAttribute('aria-label','Choose a task');(tasks.querySelector('#job')||tasks.querySelector('.go'))?.focus()}).observe(tasks,{childList:true});
}
addEventListener('keydown',e=>{if(e.key==='Escape'&&q('#tasks .close'))q('#tasks .close').click()});
let key='';
function arrange(){
m.querySelectorAll('[data-w]').forEach(c=>c.style.setProperty('--thumb',`url(/bg/${sceneOf(+c.dataset.w)}.webp)`));
let k='';
if(q('.login')){k='login';set('gate');nav()}
else if(q('#find')){k='list';set(me?.role==='worker'?'library':'team');nav('rev')}
else if(q('#pdf,#ok')){k='report';set('library');nav('rep');if(!q('.steps'))q('h1').insertAdjacentHTML('afterend',steps(3))}
else if(q('[data-i]')){k='work'+S.task;set(sceneOf(S.w));nav();if(!q('.steps'))q('h1').insertAdjacentHTML('afterend',steps(2))}
else if(q('#name')){k='home';set('village');nav('home');if(!q('.more'))arrangeHome()}
if(k&&k!==key){key=k;scrollTo(0,0);if(moving()){m.classList.remove('pop');void m.offsetWidth;m.classList.add('pop')}}
}
new MutationObserver(arrange).observe(m,{childList:true});
m.addEventListener('click',e=>{const c=e.target.closest('[data-w]');if(c){set(sceneOf(+c.dataset.w));const li=m.querySelectorAll('.steps li');li.forEach((l,i)=>i===1?l.setAttribute('aria-current','step'):l.removeAttribute('aria-current'))}});
arrange();
})();
