// One focused task, and a spoken step-by-step guide with follow-up questions.
(()=>{
const m=document.querySelector('#m'),TASK={w:1,name:'Leakage documentation'};
const SAY={en:{note:'What do you see at',photo:'Please take a photo of',seen:'Does the photo look fine, or does it show a fault? Choose it below.',check:'Press check this step.',done:'This step is complete. Go to the next step.',fix:'Please fix this:',expert:'An expert must review this step.'},
hi:{note:'यहाँ आपको क्या दिख रहा है:',photo:'कृपया इसकी फ़ोटो लें:',seen:'फ़ोटो ठीक है या खराबी दिखती है? नीचे चुनें।',check:'इस चरण की जाँच करें।',done:'यह चरण पूरा हुआ। अगले चरण पर जाएँ।',fix:'कृपया इसे ठीक करें:',expert:'इस चरण को विशेषज्ञ देखेंगे।'},
bn:{note:'এখানে কী দেখছেন:',photo:'এটির ছবি তুলুন:',seen:'ছবিটি ঠিক আছে, নাকি ত্রুটি দেখা যাচ্ছে? নিচে বেছে নিন।',check:'এই ধাপটি পরীক্ষা করুন।',done:'এই ধাপ শেষ। পরের ধাপে যান।',fix:'এটি ঠিক করুন:',expert:'একজন বিশেষজ্ঞ এই ধাপটি দেখবেন।'}};
const code=()=>L.find(a=>a[0]===S.lang)?.[2]||'en-IN',t=()=>SAY[code().slice(0,2)]||SAY.en;
function say(text,then){if(!window.speechSynthesis)return then?.();speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang=code();u.onend=()=>then?.();speechSynthesis.speak(u)}
function listen(box,status){const R=window.SpeechRecognition||window.webkitSpeechRecognition;if(!R){status.textContent+=' (Voice input is not supported here. Please type.)';return}
 const r=new R();r.lang=code();r.onresult=e=>{box.value=e.results[0][0].transcript;box.dispatchEvent(new Event('input',{bubbles:true}));box.dispatchEvent(new Event('change',{bubbles:true}));status.textContent='Heard: '+box.value+'. Check the words before continuing.'};
 r.onerror=()=>status.textContent='I could not hear that. Try again or type.';r.start()}
// each press looks at what is still missing and asks for exactly that
function turn(card,n,status){const x=t(),box=card.querySelector('textarea'),res=S.res[n];
 const ask=(q,then)=>{status.textContent=q;say(q,then)};
 if(!box.value.trim())return ask(`${x.note} ${n}?`,()=>listen(box,status));
 if(!card.querySelector('[alt^="Evidence"]'))return ask(`${x.photo} ${n}.`);
 if(!res)return ask(`${x.seen} ${x.check}`);
 if(res.status==='Completed')return ask(x.done);
 ask(res.status==='Requires Expert Review'?`${x.expert} ${res.issues.join('. ')}`:`${x.fix} ${res.issues.join('. ')}`)}
let spoken='';
function checks(card,res){const i=(res.issues||[]).join(' ');const ok=[res.said&&res.said!=='unclear'&&res.said!=='conflict',card.querySelector('[alt^="Evidence"]')&&!/blurred|dark/.test(i),res.seen&&res.seen!=='unclear',!/Contradiction/.test(i)].filter(Boolean).length;return `${ok===4?'High':ok===3?'Medium':'Low'}: ${ok} of 4 checks passed`}
// job details travel with the report in its supporting-document field
function jobForm(){const first=m.querySelector('[data-i]');if(!first||m.querySelector('#job-form'))return;
 const d=document.createElement('div');d.className='card';d.id='job-form';S.jobs||={};const v=S.jobs[S.id]||={};
 d.innerHTML='<h3>Job details</h3>'+[['no','Job number'],['place','Location'],['notes','Job notes']].map(([k,l])=>`<input class="full" data-k="${k}" placeholder="${l}" aria-label="${l}">`).join('')+'<p aria-live="polite"></p>';
 const p=d.querySelector('p'),inputs=[...d.querySelectorAll('input')];
 const update=()=>{const miss=inputs.filter(i=>!(v[i.dataset.k]||'').trim()).map(i=>i.placeholder);p.textContent=miss.length?'Missing: '+miss.join(', '):'Job details complete.';
  S.doc=inputs.map(i=>`${i.placeholder}: ${v[i.dataset.k]||'MISSING'}`).join('\n');save()};
 inputs.forEach(i=>{i.value=v[i.dataset.k]||'';i.oninput=()=>{v[i.dataset.k]=i.value;update()}});
 first.before(d);update()}
const work0=work;work=function(){work0();jobForm();const names=items();
 m.querySelectorAll('[data-i]').forEach(card=>{const n=names[card.dataset.i],res=S.res[n],b=document.createElement('button'),p=document.createElement('p');
  b.textContent='Guide me';b.className='go';p.setAttribute('aria-live','polite');b.onclick=()=>turn(card,n,p);card.querySelector('h3').after(b,p);
  if(res){const row=(k,v,s)=>`<tr><td>${k}</td><td>${esc(v)}</td><td>${s}</td></tr>`;
   card.insertAdjacentHTML('beforeend',`<table class="facts"><tr><th>Field</th><th>Value</th><th>Evidence</th></tr>${row('Observation',res.said||'unclear','Worker note')}${row('Photo result',res.seen||'unclear',res.judge==='AI'?'AI, from photo':'Worker choice')}${row('Confidence',res.confidence||checks(card,res),res.confidence?'AI':'Count of evidence checks, not a probability')}${row('Unresolved',(res.issues||[]).join('; ')||'None','Validation rules')}</table>`);
   const key=S.id+n+res.check+res.status;if(card.offsetParent&&key!==spoken){spoken=key;turn(card,n,p)}}})};
let all=false;
function focusHome(){const frame=m.querySelector('.frame');if(!frame||m.querySelector('#focus'))return;
 const find=m.querySelector('input[type=search]'),head=find?.previousElementSibling;if(!find)return;
 const d=document.createElement('div');d.id='focus';d.className='card';
 d.innerHTML='<h3>Your task: Leakage documentation</h3><p>Three steps: leak location, affected area and valve. Each needs a note and a photo, then an expert reviews it.</p><button class="go">Start inspection</button> <button></button>';
 const [start,more]=d.querySelectorAll('button');head.before(d);
 const show_=()=>{[head,find,frame].forEach(e=>e.style.display=all?'':'none');more.textContent=all?'Hide other work types':'Other work types'};
 more.onclick=()=>{all=!all;show_()};show_();
 start.onclick=()=>{frame.querySelector(`[data-w="${TASK.w}"]`).click();setTimeout(()=>document.querySelector(`#tasks [data-t="${TASK.name}"]`)?.click(),50)}}
new MutationObserver(focusHome).observe(m,{childList:true});focusHome();
})();