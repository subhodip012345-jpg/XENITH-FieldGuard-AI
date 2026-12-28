// Dashboard, step wizard, photo checks, draft status and review queue.
const U={
en:['Step','Back','Next','Draft saved on this device','Continue your inspection','Inspection history','Search history','No inspections yet. Choose your work below to start one.','Blurred, retake','Too dark or bright','Quality looks OK','All statuses','Resume'],
bn:['ধাপ','পিছনে','পরবর্তী','খসড়া এই ডিভাইসে সংরক্ষিত','আপনার পরিদর্শন চালিয়ে যান','পরিদর্শনের ইতিহাস','ইতিহাস খুঁজুন','এখনও কোনো পরিদর্শন নেই। শুরু করতে নিচে আপনার কাজ বেছে নিন।','ঝাপসা, আবার তুলুন','খুব অন্ধকার বা উজ্জ্বল','ছবির মান ঠিক আছে','সব অবস্থা','চালিয়ে যান'],
hi:['चरण','पीछे','आगे','ड्राफ़्ट इस डिवाइस पर सहेजा गया','अपना निरीक्षण जारी रखें','निरीक्षण इतिहास','इतिहास खोजें','अभी कोई निरीक्षण नहीं है। शुरू करने के लिए नीचे अपना काम चुनें।','धुंधली, दोबारा लें','बहुत अंधेरी या तेज़','फ़ोटो की गुणवत्ता ठीक है','सभी स्थितियाँ','जारी रखें']};
const u=i=>(U[S.lang]||U.en)[i];
const tone=s=>/Completed|approved|^Ready/i.test(s)?'good':/Rejected|Escalat|Expert Review/i.test(s)?'bad':'wait';
const badge=s=>`<span class="badge ${tone(s)}">${esc(s)}</span>`;
const home0=home,work0=work,list0=list;
home=function(){home0();const at=$('#name');
at.insertAdjacentHTML('beforebegin',(S.task?`<div class="card"><b>${u(4)}</b>: ${esc(x(S.task))} <button class="go" id="resume">${u(12)}</button></div>`:'')+
`<div class="card"><h3>${u(5)}</h3>${S.hist.length?`<input class="full" id="hq" placeholder="${u(6)}">`+S.hist.slice().reverse().map(a=>`<p class="row">${esc(a.id)}, ${esc(a.task)} (${esc(a.date)}) ${badge(a.state)}</p>`).join(''):`<p>${u(7)}</p>`}</div>`);
if($('#resume'))$('#resume').onclick=()=>{S.view='work';save();show()};
if($('#hq'))$('#hq').oninput=e=>document.querySelectorAll('.row').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(e.target.value.toLowerCase()))};
work=function(){work0();const steps=items(),cards=[...document.querySelectorAll('#m [data-i]')];
S.step=Math.min(S.step||0,cards.length-1);
cards[0].insertAdjacentHTML('beforebegin',`<nav class="wiz">${steps.map((n,i)=>`<button data-s="${i}" class="${S.res[n]?tone(S.res[n].status):''}">${i+1}. ${esc(x(n))}</button>`).join('')}</nav>`);
cards.at(-1).insertAdjacentHTML('afterend',`<p class="wiz"><button id="prev">${u(1)}</button><button class="go" id="next">${u(2)}</button><small id="saved" role="status">${u(3)}</small></p>`);
const go=i=>{S.step=Math.max(0,Math.min(i,cards.length-1));save();cards.forEach((c,k)=>c.hidden=k!==S.step);
document.querySelectorAll('[data-s]').forEach((b,k)=>b.setAttribute('aria-current',k===S.step?'step':'false'));
$('#prev').disabled=!S.step;$('#next').disabled=S.step===cards.length-1};
document.querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>go(+b.dataset.s));
$('#prev').onclick=()=>go(S.step-1);$('#next').onclick=()=>go(S.step+1);go(S.step);
cards.forEach((c,i)=>c.querySelectorAll('img').forEach((img,k)=>{const p=S.draft[steps[i]]?.photos[k]?.photo;if(!p)return;
const m=p.blur<60?8:p.light<40||p.light>220?9:10;img.insertAdjacentHTML('afterend',`<span class="badge ${m<10?'bad':'good'}">${u(m)}</span>`)}))};
list=async function(){await list0();const all=[...document.querySelectorAll('#m details')];if(!all.length)return;
const status=d=>d.querySelector('summary').textContent.split(': ').pop().trim();
all.forEach(d=>{d.dataset.st=status(d);d.querySelector('summary').insertAdjacentHTML('beforeend',' '+badge(d.dataset.st))});
all.slice().sort((a,b)=>(b.dataset.st==='Submitted')-(a.dataset.st==='Submitted')).forEach(d=>$('#m').append(d));
const q=$('#find');q.insertAdjacentHTML('afterend',`<select class="full" id="sf"><option value="">${u(11)}</option>${[...new Set(all.map(d=>d.dataset.st))].map(s=>`<option>${esc(s)}</option>`).join('')}</select>`);
const apply=()=>all.forEach(d=>d.hidden=!d.querySelector('summary').textContent.toLowerCase().includes(q.value.toLowerCase())||!!$('#sf').value&&d.dataset.st!==$('#sf').value);
q.oninput=$('#sf').onchange=apply};
if(me)show();
