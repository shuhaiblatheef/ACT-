
{
const $=i=>document.getElementById(i);
const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine=matchMedia('(pointer:fine)').matches;
function split(el,base=0,stagger=.06){
 const walk=n=>{[...n.childNodes].forEach(c=>{
  if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.append(' ');return}
   const o=document.createElement('span');o.className='sw';const i=document.createElement('span');i.textContent=w;i.style.transitionDelay=(base+stagger*(el._k=(el._k||0)+1))+'s';o.append(i);f.append(o)});c.replaceWith(f)}
  else if(c.nodeType===1&&c.tagName!=='BR')walk(c)})};walk(el)}

document.querySelectorAll('h2').forEach(h=>split(h));
document.querySelectorAll('h1.sp').forEach(h=>split(h,.3,.08));
document.querySelectorAll('[data-lit]').forEach(p=>{const ws=p.textContent.split(' ');p.innerHTML=ws.map(w=>'<span class="k">'+w.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</span>').join(' ')});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.id==='stats')count()}}),{threshold:.15,rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv,.ri,.lab,h2,#stats,.tl,.map').forEach(el=>io.observe(el));
function count(){document.querySelectorAll('[data-n]').forEach(b=>{const n=+b.dataset.n;if(rm){b.innerHTML=n+'<sup>+</sup>';return}
 const t0=performance.now();const f=t=>{const p=Math.min(1,(t-t0)/1600),v=Math.round(n*(1-Math.pow(1-p,4)));b.innerHTML=String(v).padStart(2,'0')+(p===1?'<sup>+</sup>':'');if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)})}
const nav=$('nav'),bar=$('bar');let lastY=0;
const lits=[...document.querySelectorAll('[data-lit]')];
function onScroll(){const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
 bar.style.transform='scaleX('+(h>0?y/h:0)+')';nav.classList.toggle('solid',y>40);nav.classList.toggle('hide',y>600&&y>lastY&&!document.body.classList.contains('menu'));lastY=y;
 lits.forEach(st=>{const ks=[...st.querySelectorAll('.k')],r=st.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight*.85-r.top)/(r.height+innerHeight*.3)));const lit=Math.round(p*ks.length);ks.forEach((k,i)=>k.classList.toggle('lit',i<lit||rm))});
 document.querySelectorAll('.pl').forEach(pl=>{const pr=pl.getBoundingClientRect(),q=Math.min(1,Math.max(0,(innerHeight*.75-pr.top)/(pr.width*.55)));pl.querySelector('.fill').style.transform='scaleX('+q+')';pl.querySelectorAll('.st').forEach((s,i)=>s.classList.toggle('lit',q>=i/2-.02||rm))});}
addEventListener('scroll',onScroll,{passive:true});onScroll();
if(fine&&!rm){document.querySelectorAll('.mg').forEach(b=>{b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();b.style.transform='translate('+(e.clientX-r.left-r.width/2)*.18+'px,'+(e.clientY-r.top-r.height/2)*.3+'px)'});b.addEventListener('mouseleave',()=>b.style.transform='')});
 const im=document.querySelector('.phi .mask');if(im)document.querySelector('.ph').addEventListener('mousemove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;im.style.transform='translate('+(x*-14)+'px,'+(y*-10)+'px)'});}
const mailto=f=>{const d=Object.fromEntries(new FormData(f));const sub='Enquiry: '+(d.pr||'Products')+(d.co?' ('+d.co+')':'');
 const body=['Name: '+(d.nm||''),'Company: '+(d.co||''),'Email: '+(d.em||''),'Phone: '+(d.ph||''),'Product family: '+(d.pr||''),'Service: '+(d.sv||''),'','Message:',(d.ms||'')].join('\n');
 location.href='mailto:info@actgulf.com?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(body)};
document.querySelectorAll('form.f').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();mailto(f);f.querySelector('.ok').style.display='block'}));
function waves(cv,o){
 const cx=cv.getContext('2d');let W=0,H=0,t=0,vis=true,mx=-9999,my=-9999,smx=-9999,smy=-9999,intro=o.intro?0:1;
 const mols=Array.from({length:o.mols},(_,k)=>({x:Math.random(),y:.12+Math.random()*.6,s:16+Math.random()*24,r:Math.random()*6,v:.00006+Math.random()*.00012,sp:(Math.random()-.5)*.002,b:k%3===0,ox:0,oy:0}));
 const size=()=>{const d=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)};
 new ResizeObserver(()=>{size();if(rm)draw()}).observe(cv);size();
 cv.parentElement.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});
 cv.parentElement.addEventListener('pointerleave',()=>{mx=my=-9999});
 function hex(x,y,s,rot,a,dbl){cx.save();cx.translate(x,y);cx.rotate(rot);cx.strokeStyle=`rgba(31,191,143,${a})`;cx.lineWidth=1.2;cx.beginPath();
  for(let i=0;i<=6;i++){const g=i*Math.PI/3;i?cx.lineTo(Math.cos(g)*s,Math.sin(g)*s):cx.moveTo(s,0)}cx.stroke();
  if(dbl){cx.beginPath();cx.arc(0,0,s*.55,0,Math.PI*2);cx.stroke()}
  cx.fillStyle=`rgba(127,227,194,${a+.12})`;for(let i=0;i<6;i++){const g=i*Math.PI/3;cx.beginPath();cx.arc(Math.cos(g)*s,Math.sin(g)*s,2.2,0,Math.PI*2);cx.fill()}
  cx.beginPath();cx.moveTo(s,0);cx.lineTo(s*1.9,0);cx.stroke();cx.beginPath();cx.arc(s*1.9,0,2.6,0,Math.PI*2);cx.fill();cx.restore()}
 function draw(){
  cx.clearRect(0,0,W,H);smx+=(mx-smx)*.08;smy+=(my-smy)*.08;
  const ease=1-Math.pow(1-Math.min(1,intro),3);
  if(smx>-999){const g=cx.createRadialGradient(smx,smy,0,smx,smy,260);g.addColorStop(0,'rgba(31,191,143,.16)');g.addColorStop(1,'rgba(31,191,143,0)');cx.fillStyle=g;cx.fillRect(0,0,W,H)}
  const rows=o.rows;
  for(let j=0;j<rows;j++){const p=j/rows,amp=H*(.05+.11*p)*o.amp,y0=H*o.base-H*.22+p*H*.5;
   cx.strokeStyle=`rgba(31,191,143,${(.05+.24*(1-Math.abs(p-.5)*1.6))*ease})`;cx.lineWidth=1;cx.beginPath();
   const reach=W*ease;
   for(let x=0;x<=reach;x+=8){const u=x/W;
    let y=y0+Math.sin(u*5.2+t*.6+p*2.4)*amp*.55+Math.sin(u*2.1-t*.35+p*4)*amp*.8+Math.cos(u*9+t*.9)*amp*.08;
    const dx=x-smx,dy=y-smy,d2=dx*dx+dy*dy;if(d2<52000)y+=(dy>0?1:-1)*(1-d2/52000)*38;
    x?cx.lineTo(x,y):cx.moveTo(x,y)}
   cx.stroke()}
  for(const m of mols){let x=((m.x+t*m.v*60)%1.15-.07)*W,y=m.y*H+Math.sin(t*.8+m.r)*14;
   const dx=x-smx,dy=y-smy,d=Math.hypot(dx,dy);if(d<180){m.ox+=dx/d*2.2;m.oy+=dy/d*2.2}m.ox*=.94;m.oy*=.94;
   hex(x+m.ox,y+m.oy,m.s*ease,m.r+t*m.sp*60,.3*ease,m.b)}
  if(o.pipe){const py=H*.88,pulse=((t*.12)%1)*W;
   cx.strokeStyle=`rgba(31,191,143,${.25*ease})`;cx.lineWidth=2;cx.beginPath();cx.moveTo(0,py);cx.lineTo(W*ease,py);cx.stroke();
   for(let k=0;k<2;k++){const ps=(pulse+k*W*.5)%W;const g=cx.createLinearGradient(ps-180,0,ps,0);g.addColorStop(0,'rgba(31,191,143,0)');g.addColorStop(1,'rgba(127,227,194,.95)');
    cx.strokeStyle=g;cx.lineWidth=3;cx.beginPath();cx.moveTo(ps-180,py);cx.lineTo(ps,py);cx.stroke();cx.fillStyle='#BFF5E2';cx.beginPath();cx.arc(ps,py,3,0,Math.PI*2);cx.fill()}}
 }
 new IntersectionObserver(e=>{vis=e[0].isIntersecting}).observe(cv);
 const loop=()=>{if(vis){t+=.016;if(o.go())intro+=.012;draw()}requestAnimationFrame(loop)};
 if(rm){intro=1;draw()}else loop();
}

let ready=false;
const ph=document.querySelector('.fxp');if(ph)waves(ph,{rows:28,mols:5,amp:.8,base:.66,pipe:true,intro:true,go:()=>ready});
document.querySelectorAll('.fxc').forEach(c=>waves(c,{rows:22,mols:3,amp:.8,base:.7,pipe:false,intro:false,go:()=>true}));
requestAnimationFrame(()=>requestAnimationFrame(()=>{document.body.classList.add('shown');setTimeout(()=>{document.querySelectorAll('h1.sp').forEach(h=>h.classList.add('in'));ready=true},350)}));
}
