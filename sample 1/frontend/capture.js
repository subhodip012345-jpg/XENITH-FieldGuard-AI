// Live camera for evidence photos, and the branded PDF report (saved through the browser's print dialog).
(()=>{
const m=document.querySelector('#m');
let native=false;

async function camera(input){
let stream,facing='environment';
const d=document.createElement('div');d.id='cam';d.setAttribute('role','dialog');d.setAttribute('aria-label','Take a photo');
d.innerHTML='<div class="card"><video autoplay playsinline muted></video><p><button class="go" data-a="shot" disabled>Take photo</button> <button data-a="flip">Switch camera</button> <button data-a="file">Choose a file</button> <button data-a="no">Cancel</button></p></div>';
document.body.append(d);
const v=d.querySelector('video'),shot=d.querySelector('[data-a=shot]');
const stop=()=>stream?.getTracks().forEach(t=>t.stop());
const close=()=>{stop();d.remove();removeEventListener('keydown',esc_)};
const esc_=e=>{if(e.key==='Escape')close()};addEventListener('keydown',esc_);
const pickFile=()=>{close();native=true;input.click();native=false};
const start=async()=>{stop();shot.disabled=true;
 const s=await navigator.mediaDevices.getUserMedia({video:{facingMode:facing,width:{ideal:1280}},audio:false});
 if(!d.isConnected)return s.getTracks().forEach(t=>t.stop());
 stream=v.srcObject=s;v.onloadedmetadata=()=>shot.disabled=false};
const fail=e=>{close();alert((e.name==='NotAllowedError'?'Camera permission was blocked. Allow it in your browser settings.':'The camera could not start.')+' You can use Gallery instead.')};
d.onclick=e=>{const a=e.target.dataset.a;
 if(a==='no')close();
 if(a==='file')pickFile();
 if(a==='flip'){facing=facing==='user'?'environment':'user';start().catch(fail)}
 if(a==='shot'){const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;c.getContext('2d').drawImage(v,0,0);
  c.toBlob(b=>{const t=new DataTransfer();t.items.add(new File([b],'photo.jpg',{type:'image/jpeg'}));close();input.files=t.files;input.onchange()},'image/jpeg',.9)}};
start().then(()=>shot.focus()).catch(fail)}

// Without a secure page (https or localhost) the browser's own file/camera picker is used instead.
m.addEventListener('click',e=>{if(!native&&e.target.matches('input.cam')&&navigator.mediaDevices?.getUserMedia){e.preventDefault();camera(e.target)}},true);

const photos=a=>(a||[]).filter(Boolean).map(p=>`<img src="${esc(p.img||p)}" alt="Evidence">`).join('');
function sheet(r){
return `<header class="rh"><div><b>FieldGuard AI</b><small>by XENITH</small></div><div>Inspection report<br><b>${esc(r.ref)}</b></div></header>
<table>${[['Task',r.task],['Occupation',r.job],['Worker',r.worker],['Status',r.status],['Submitted',r.at||'Not submitted'],['Generated',new Date().toLocaleString()]].map(([k,v])=>`<tr><th>${k}</th><td>${esc(v)}</td></tr>`).join('')}</table>
${r.items.map((i,n)=>`<section><h2>${n+1}. ${esc(i.item)}</h2><p><b>Result:</b> ${esc(i.status||'Pending')}</p><p><b>Worker observation:</b> ${esc(i.note||'None')}</p><p><b>Issues:</b> ${esc((i.issues||[]).join('; ')||'None recorded')}</p>
${i.finding?`<div class="af"><b>AI finding, not confirmed by an expert</b><p>${esc(i.finding)} ${esc(i.explanation)}</p><p>Confidence: ${esc(i.confidence||'not given')}<br>Evidence: ${esc(i.evidence)}<br>Suggested next step: ${esc(i.action)}</p></div>`:''}
<div class="ph">${photos(i.images||i.photos)||'<i>No photo attached</i>'}</div></section>`).join('')}
<section><h2>Supporting document</h2><p>${esc(r.document||'None')}</p></section>
<section><h2>Review history</h2>${r.audit?.length?`<table>${r.audit.map(a=>`<tr><td>${esc(a[3])}</td><td>${esc(a[0])}</td><td>${esc(a[1])}${a[2]?': '+esc(a[2]):''}</td></tr>`).join('')}</table>`:'<p>Not yet submitted for expert review.</p>'}</section>
<p class="dis">AI-assisted documentation. This report is not a safety certification.</p><p class="sig">Reviewer signature: ______________________ &nbsp; Date: ____________</p>`}

async function print_(r){
document.querySelector('#print')?.remove();
const p=document.createElement('div');p.id='print';p.innerHTML=sheet(r);document.body.append(p);
await Promise.all([...p.querySelectorAll('img')].map(i=>i.decode().catch(()=>{})));
const old=document.title;document.title='FieldGuard-'+r.ref;document.body.classList.add('printing');
addEventListener('afterprint',()=>{document.title=old;document.body.classList.remove('printing');p.remove()},{once:true});
print()}

m.addEventListener('click',async e=>{
const b=e.target.closest('#pdf,[data-pdf]');if(!b)return;
e.stopPropagation();e.preventDefault();
let all=[];try{all=(await api('/api/list',{})).reports}catch(x){if(b.dataset.pdf)return msg(x)}
if(b.dataset.pdf){const r=all.find(r=>r.id===+b.dataset.pdf);return r&&print_(r)}
const sent=all.find(r=>r.ref===S.id);
// the submitted record is the official one; an unsent draft is printed from this device
print_(sent||{ref:S.id,task:S.task,job:S.w===14&&S.job||W[S.w][1],worker:S.name,status:'Draft',document:S.doc,
 items:items().map(n=>({status:'Pending',issues:['Step not checked'],...S.res[n],item:n}))})},true);
})();
