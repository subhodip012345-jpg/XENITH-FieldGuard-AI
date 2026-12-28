// Assignments, dashboard charts, photo replace and offline submission queue.
(()=>{
const m=document.querySelector('#m'),card=(t,h)=>`<div class="card pro"><h3>${t}</h3>${h}</div>`;
const bars=c=>{const top=Math.max(1,...Object.values(c));return Object.entries(c).map(([k,v])=>`<div class="bar"><small>${esc(k)}</small><span style="width:${v/top*100}%"></span><b>${v}</b></div>`).join('')||'<p>Nothing yet.</p>'};
const count=(a,f)=>a.reduce((c,x)=>(c[f(x)]=(c[f(x)]||0)+1,c),{});
const local=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;

/* offline queue: checked inspections wait here until the server confirms them */
const load=()=>{try{return JSON.parse(localStorage.fgQueue||'[]')}catch(e){return[]}};
const store=a=>{try{localStorage.fgQueue=JSON.stringify(a)}catch(e){alert('This device could not save the queue.')}chip()};
const tag=document.createElement('div');tag.id='sync';tag.setAttribute('role','status');document.body.append(tag);
function chip(){const n=load().length;tag.hidden=!n&&navigator.onLine;tag.textContent=(navigator.onLine?'Online':'Offline')+(n?`, ${n} waiting to sync`:', drafts stay on this device')}
let busy=false;
async function sync(){if(busy||me?.role!=='worker')return;busy=true;
for(const job of load().filter(j=>j.owner===me.name)){
 try{await api('/api/submit',job.body);alert('Submitted: '+job.body.ref)}
 catch(e){if(!/already submitted/.test(e.message))break}
 store(load().filter(j=>j.body.ref!==job.body.ref))}
busy=false;chip()}
addEventListener('online',sync);addEventListener('offline',chip);setInterval(sync,30000);

const show0=show;show=function(){show0();
const b=[...m.querySelectorAll('button')].find(x=>x.textContent==='Submit to expert');
if(b)b.onclick=async()=>{
 if(!confirm('Send this inspection to an expert?'))return;
 const body={ref:S.id,task:S.task,job:S.job||W[S.w][1],document:S.doc,items:items().map(n=>({item:n,check:S.res[n]?.check}))};
 store([...load().filter(j=>j.body.ref!==body.ref),{owner:me.name,body}]);b.disabled=true;b.textContent='Queued';
 await sync();if(load().some(j=>j.body.ref===body.ref))alert('Saved on this device. It will retry automatically.');else list()};
if(me?.role==='worker'&&m.querySelector('#name')){assigned();sync()}chip()};

async function assigned(){try{const{rows}=await api('/api/assignments',{});
if(!rows.length||!m.querySelector('#name')||m.querySelector('.pro'))return;
(m.querySelector('.steps')||m.querySelector('#name')).insertAdjacentHTML('beforebegin',card('Your assigned work',rows.slice(0,5).map(r=>`<p>${esc(r.task)} at ${esc(r.site)} ${badge(r.status)}</p>`).join('')))}catch(e){}}

const work1=work;work=function(){work1();const names=items();
m.querySelectorAll('[data-i]').forEach(c=>{const n=names[c.dataset.i];c.querySelectorAll('[data-del]').forEach(del=>{
 const l=document.createElement('label');l.className='tile';l.innerHTML='Replace<input type="file" accept="image/*">';del.after(l);
 l.querySelector('input').onchange=async e=>{const f=e.target.files[0];if(!f)return;
  try{S.draft[n].photos[+del.dataset.del]=await shrink(f);delete S.res[n];save();work()}catch(x){alert('That file could not be read as an image.')}}})})};

const list1=list;list=async function(){await list1();
if(me.role==='worker'||!m.querySelector('#find')||m.querySelector('.pro'))return;
try{const{reports:R}=await api('/api/list',{});const team=me.role==='expert'?null:(await api('/api/assignments',{})).rows;
const week={},months={},today=new Date();
for(let i=6;i>=0;i--){const d=new Date(today);d.setDate(d.getDate()-i);week[local(d)]=0}
for(let i=5;i>=0;i--)months[local(new Date(today.getFullYear(),today.getMonth()-i,1)).slice(0,7)]=0;
R.forEach(r=>{const d=r.at.slice(0,10),mo=d.slice(0,7);if(d in week)week[d]++;if(mo in months)months[mo]++});
const recent=R.flatMap(r=>r.audit.map(a=>[a[3],a[0],a[1],r.ref])).sort().reverse().slice(0,6);
let h=`<div class="grid">${card('Last 7 days',bars(week))}${card('Last 6 months',bars(months))}</div>`+
card('Recent activity',recent.map(a=>`<p>${esc(a[0])}: ${esc(a[1])}, ${esc(a[2])} (${esc(a[3])})</p>`).join('')||'<p>Nothing yet.</p>');
if(team)h+=card('Assign work','<input class="full" id="pw" placeholder="Worker username"><input class="full" id="pt" list="tasks-list" placeholder="Task name"><datalist id="tasks-list">'+[...new Set(W.flatMap(w=>Object.keys(w[2])))].map(t=>`<option>${esc(t)}</option>`).join('')+'</datalist><input class="full" id="ps" placeholder="Site"><button class="go" id="pa">Assign task</button>')+
`<div class="grid">${card('Assignments by site',bars(count(team,r=>r.site)))}${card('Open work by worker',bars(count(team.filter(r=>r.status==='Not submitted'),r=>r.worker)))}</div>`+
card('Team progress',team.slice(0,20).map(r=>`<p>${esc(r.worker)}: ${esc(r.task)} at ${esc(r.site)} ${badge(r.status)}</p>`).join('')||'<p>No assignments yet.</p>');
if(m.querySelector('.pro'))return;m.querySelector('#find').insertAdjacentHTML('beforebegin',h);
const a=m.querySelector('#pa');if(a)a.onclick=async()=>{try{await api('/api/assign',{worker:m.querySelector('#pw').value,task:m.querySelector('#pt').value,site:m.querySelector('#ps').value});alert('Task assigned.');list()}catch(e){msg(e)}}}catch(e){msg(e)}};
chip();if(me)show();
})();
