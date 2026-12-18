
{
const b=document.body,bg=document.getElementById('burger'),mm=document.getElementById('mm');
if(bg){bg.addEventListener('click',()=>{const o=!b.classList.contains('menu');b.classList.toggle('menu',o);bg.setAttribute('aria-expanded',o);mm.setAttribute('aria-hidden',!o)});
 mm.querySelectorAll('a').forEach((a,i)=>{a.style.transitionDelay=(.15+i*.04)+'s';a.addEventListener('click',()=>{b.classList.remove('menu')})})}
document.querySelectorAll('.dd').forEach(d=>{const t=d.querySelector('.ddb');t.addEventListener('click',()=>{const o=!d.classList.contains('open');d.classList.toggle('open',o);t.setAttribute('aria-expanded',o)});
 document.addEventListener('click',e=>{if(!d.contains(e.target)){d.classList.remove('open');t.setAttribute('aria-expanded',false)}})});
const wp=document.getElementById('wp'),rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cur=location.pathname.split('/').pop()||'index.html';
document.querySelectorAll('nav.top .links a,.mm a').forEach(a=>{if(a.getAttribute('href')===cur)a.setAttribute('aria-current','page')});
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||rm||!wp)return;const h=a.getAttribute('href');
 if(!/\.html(#.*)?$/.test(h)||a.target||e.metaKey||e.ctrlKey||e.shiftKey)return;
 const [p,hash]=h.split('#');if((p||cur)===cur&&hash)return;
 e.preventDefault();wp.classList.add('cover');setTimeout(()=>{location.href=h},560)});
addEventListener('pageshow',e=>{if(e.persisted&&wp)wp.classList.remove('cover')});
}
