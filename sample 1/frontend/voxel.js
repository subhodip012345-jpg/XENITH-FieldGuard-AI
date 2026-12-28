// Original block-style 3D icons. Each model is a list of boxes: [x,y,z,width,height,depth,colour]; y points up.
(()=>{
const Y='#ffc928',O='#ff7a1a',R='#e8433f',G='#3fb950',D='#1f7a3d',B='#2f7de1',C='#35c6e8',W='#f4f6f8',S='#aeb9c4',K='#3a4149',N='#9a6337',P='#9b5de5',F='#f2b98a',M='#ff5d9e';
const V={
zap:[[5,9,1,5,2,2,Y],[4,7,1,4,2,2,Y],[3,5,1,7,2,2,Y],[5,3,1,3,2,2,O],[3,2,1,3,1,2,O],[2,0,1,2,2,2,O]],
wrench:[[4,0,1,2,6,2,S],[2,6,1,6,2,2,S],[2,8,1,2,3,2,S],[6,8,1,2,3,2,S],[4,1,1,2,3,2,R]],
wheat:[[4,0,1,1,8,1,D],[1,0,1,1,6,1,D],[7,0,1,1,6,1,D],[3,6,1,3,4,2,Y],[0,4,1,3,4,2,Y],[6,4,1,3,4,2,Y],[2,2,1,2,1,1,G],[5,3,1,2,1,1,G]],
hat:[[0,0,0,10,1,6,O],[1,1,1,8,3,4,Y],[2,4,1,6,2,4,Y],[4,1,0,2,6,6,O]],
factory:[[0,0,0,10,4,4,R],[0,4,0,3,2,4,S],[4,4,0,3,2,4,S],[7,4,1,2,6,2,K],[7,8,1,2,1,2,W],[1,1,4,2,2,1,Y],[4,1,4,2,2,1,Y],[7,1,4,2,2,1,Y]],
nut:[[2,0,1,6,2,2,S],[0,2,1,3,6,2,S],[7,2,1,3,6,2,S],[2,8,1,6,2,2,S],[3,2,1,1,1,2,K],[6,2,1,1,1,2,K],[3,7,1,1,1,2,K],[6,7,1,1,1,2,K]],
bike:[[0,1,1,3,3,2,K],[8,1,1,3,3,2,K],[1,2,3,1,1,1,S],[9,2,3,1,1,1,S],[2,3,1,7,2,2,R],[0,5,0,4,4,4,O],[8,5,1,1,3,2,S],[7,8,0,3,1,4,K]],
box:[[0,0,0,8,8,6,N],[3,0,6,2,8,1,Y],[3,8,0,2,1,7,Y],[5,1,6,2,2,1,W]],
health:[[0,0,1,10,8,3,W],[3,8,1,4,2,3,R],[4,1,4,2,6,1,R],[2,3,4,6,2,1,R]],
shield:[[1,4,1,8,6,2,B],[2,2,1,6,2,2,B],[3,1,1,4,1,2,B],[4,0,1,2,1,2,B],[4,3,3,2,6,1,Y],[2,6,3,6,2,1,Y],[4,3,0,2,6,1,Y],[2,6,0,6,2,1,Y]],
clean:[[4,5,1,2,6,2,N],[2,3,0,6,2,4,B],[1,0,0,8,3,4,Y],[2,0,4,1,2,1,O],[5,0,4,1,2,1,O]],
pin:[[4,0,1,2,2,2,R],[3,2,1,4,2,2,R],[2,4,1,6,2,2,R],[1,6,1,8,3,2,R],[2,9,1,6,2,2,R],[4,6,3,2,3,1,W]],
gear:[[2,2,1,6,6,2,P],[4,0,1,2,10,2,P],[0,4,1,10,2,2,P],[1,1,1,2,2,2,P],[7,1,1,2,2,2,P],[1,7,1,2,2,2,P],[7,7,1,2,2,2,P],[4,4,3,2,2,1,Y]],
screen:[[0,3,1,11,7,2,K],[1,4,3,9,5,1,C],[2,6,4,3,2,1,W],[4,1,1,3,2,2,S],[2,0,0,7,1,4,S]],
user:[[2,6,0,6,5,5,F],[2,10,0,6,1,5,N],[3,8,5,1,1,1,K],[6,8,5,1,1,1,K],[1,0,1,8,6,3,G],[4,3,4,2,3,1,Y]],
tools:[[0,0,0,10,5,5,R],[0,5,0,10,1,5,K],[3,6,2,1,2,1,S],[6,6,2,1,2,1,S],[3,8,2,4,1,1,S],[4,3,5,2,2,1,Y]],
};
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const still=matchMedia('(prefers-reduced-motion: reduce)');
const sides=[[[1,0,0],[[1,0,0],[1,1,0],[1,1,1],[1,0,1]]],[[-1,0,0],[[0,0,0],[0,0,1],[0,1,1],[0,1,0]]],[[0,1,0],[[0,1,0],[0,1,1],[1,1,1],[1,1,0]]],[[0,0,1],[[0,0,1],[1,0,1],[1,1,1],[0,1,1]]],[[0,0,-1],[[0,0,0],[0,1,0],[1,1,0],[1,0,0]]]];
const lerp=(q,a,b)=>q[0].map((_,i)=>(q[0][i]*(1-a)+q[1][i]*a)*(1-b)+(q[3][i]*(1-a)+q[2][i]*a)*b);
function build(boxes){const m=new Map();for(const [x,y,z,w,h,d,c] of boxes)for(let i=x;i<x+w;i++)for(let j=y;j<y+h;j++)for(let k=z;k<z+d;k++)m.set(`${i},${j},${k}`,c);
const all=[...m.keys()].map(k=>k.split(',').map(Number)),lo=[0,1,2].map(a=>Math.min(...all.map(p=>p[a]))),hi=[0,1,2].map(a=>Math.max(...all.map(p=>p[a]))+1),mid=lo.map((v,a)=>(v+hi[a])/2);
const faces=[];
for(const p of all){const c=rgb(m.get(p.join()));sides.forEach(([n,q],s)=>{const inner=m.has(p.map((v,a)=>v+n[a]).join());if(inner&&n[1]!==1)return;
const vs=q.map(o=>o.map((v,a)=>v+p[a]-mid[a]));
// 3x3 pixel texture on each block face
for(let i=0;i<3;i++)for(let j=0;j<3;j++){const h=Math.abs((p[0]*73+p[1]*179+p[2]*283+s*41+i*97+j*59)*2654435761%7);
faces.push({n,inner,rise:(p[1]-lo[1])/(hi[1]-lo[1]),c:c.map(v=>v*(.84+h*.045)),v:[[i,j],[i+1,j],[i+1,j+1],[i,j+1]].map(([a,b])=>lerp(vs,a/3,b/3))})}})}
return faces}
const cache={};
function draw(cv,yaw,t=1){const k=cv.dataset.v,f=cache[k]||=build(V[k]||V.tools),g=cv.getContext('2d'),S=cv.width,u=S/15.5,
cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(.5),sp=Math.sin(.5),
rot=([x,y,z])=>{const X=x*cy+z*sy,Z=-x*sy+z*cy;return[X,y*cp-Z*sp,y*sp+Z*cp]};
g.clearRect(0,0,S,S);const list=[];
for(const a of f){if(a.inner&&t>=1)continue;const n=rot(a.n);if(n[2]<=0)continue;
const q=Math.max(0,Math.min(1,(t-a.rise*.6)/.4));if(!q)continue;const drop=(1-q)**3*9;
const p=a.v.map(([x,y,z])=>rot([x,y+drop,z]));list.push({a,n,p,d:p[0][2]+p[1][2]+p[2][2]+p[3][2]})}
list.sort((a,b)=>a.d-b.d);
for(const {a,n,p} of list){const l=.62+.3*Math.max(0,n[1])+.22*Math.max(0,n[2])+.1*Math.max(0,-n[0]);
g.fillStyle=g.strokeStyle=`rgb(${a.c.map(v=>Math.min(255,v*l)|0)})`;g.lineWidth=.8;g.beginPath();p.forEach((q,i)=>g[i?'lineTo':'moveTo'](S/2+q[0]*u,S/2-q[1]*u));g.closePath();g.fill();g.stroke()}}
window.vox=(k,cls='')=>`<canvas class="vox ${cls}" data-v="${k}" width="220" height="220" aria-hidden="true"></canvas>`;
const REST=-.5,ease=x=>x<.5?4*x*x*x:1-(-2*x+2)**3/2;
// each logo builds itself once, then turns a full circle on hover, focus or selection
(function tick(now){requestAnimationFrame(tick);
document.querySelectorAll('canvas.vox').forEach((c,i)=>{
if(still.matches){if(!c.done){draw(c,REST);c.done=1}return}
const boot=c.closest('#boot');c.born??=now+(boot?0:Math.min(i,17)*60);
const t=(now-c.born)/(boot?1700:900);
const hot=!!c.closest('button')?.matches(':hover,:focus-visible,[aria-pressed=true]');
if(hot&&!c.hot&&!c.spin)c.spin=now;c.hot=hot;
if(boot)return draw(c,REST+ease(Math.min(1,Math.max(0,now-c.born)/2600))*Math.PI*2,t);
if(t<1.05){draw(c,REST,t);return}
if(c.spin){const s=Math.min(1,(now-c.spin)/1100);draw(c,REST+ease(s)*Math.PI*2);if(s===1)c.spin=0;return}
if(!c.rest){draw(c,REST);c.rest=1}})})(0);
})();
