(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
document.documentElement.classList.add('js');
/* intro: the file opens (home only, once per session) */
const intro=$('.intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('cobb_file')}catch(e){}
 if(RM||seen){intro.remove()}else{try{sessionStorage.setItem('cobb_file','1')}catch(e){}
  intro.hidden=false;let done=false;const end=()=>{if(done)return;done=true;intro.classList.add('out');setTimeout(()=>intro.remove(),480);removeEventListener('keydown',end)};
  intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2150)}}
/* menu */
const bg=$('.burger'),mn=$('#mnav');if(bg)bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);bg.setAttribute('aria-label',o?'Open menu':'Close menu');mn.hidden=o});
/* reveals */
const rv=$$('[data-r]');
if(RM||!('IntersectionObserver'in window))rv.forEach(e=>e.classList.add('in'));else{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});rv.forEach(e=>io.observe(e))}
/* ledger digits */
const lg=$('.ledger');
if(lg){const set=()=>$$('.lrow',lg).forEach(r=>{let k=0;$$('.dg',r).forEach((d,i)=>{const v=r.dataset.v.replace(/\D/g,'')[k++];const s=d.firstElementChild;s.style.setProperty('--d',i);s.style.transform=`translateY(-${v}em)`})});
 if(RM)set();else new IntersectionObserver((es,o)=>es.forEach(e=>{if(e.isIntersecting){set();o.disconnect()}}),{threshold:.3}).observe(lg)}
/* scroll-driven rails (steps / heritage ledger) - lit items stay lit */
const rails=[['.steps','.step'],['.lbook','.lent']].map(([a,b])=>[$(a),b]).filter(x=>x[0]);
/* scroll meter + mobile bar */
const mbar=$('.mbar'),heroEl=$('.hero,.phero,.nf-sec');
let tick=false;const onScroll=()=>{tick=false;const h=document.documentElement,max=h.scrollHeight-innerHeight;h.style.setProperty('--sp',max>0?Math.min(1,scrollY/max):0);
 if(mbar)mbar.classList.toggle('show',scrollY>(heroEl?heroEl.offsetHeight*.55:300));
 rails.forEach(([el,sel])=>{const r=el.getBoundingClientRect(),vh=innerHeight;let q=RM?1:Math.min(1,Math.max(0,(vh*.62-r.top)/r.height));el.style.setProperty('--q',q.toFixed(3));
  $$(sel,el).forEach(s=>{if(RM||s.getBoundingClientRect().top<vh*.7)s.classList.add('on')})})};
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onScroll)}},{passive:true});addEventListener('resize',onScroll);onScroll();
/* tabs (the client file) */
$$('[role=tablist]').forEach(tl=>{const tabs=$$('[role=tab]',tl);const root=tl.closest('.file');let auto=null,user=false;
 const sel=(t,focus)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));if(p)p.hidden=!on});if(focus)t.focus();
  if(innerWidth<=700&&!RM){const sx=tl;const l=t.offsetLeft-sx.clientWidth/2+t.offsetWidth/2;sx.scrollTo({left:l,behavior:'smooth'})}};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>{user=true;stop();sel(t)});t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(i+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(i-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();user=true;stop();sel(tabs[j],true)}})});
 const stop=()=>{clearInterval(auto);auto=null};let vis=true,hov=false;
 const start=()=>{if(RM||user||auto||!root||!root.hasAttribute('data-auto'))return;auto=setInterval(()=>{if(!vis||hov||document.hidden)return;const i=tabs.findIndex(x=>x.getAttribute('aria-selected')==='true');sel(tabs[(i+1)%tabs.length])},6500)};
 if(root){root.addEventListener('mouseenter',()=>hov=true);root.addEventListener('mouseleave',()=>hov=false);root.addEventListener('focusin',()=>hov=true);root.addEventListener('focusout',()=>hov=false);
  new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(root);start()}});
/* open-a-file picker: no data leaves the page */
const fc=$('.folder-card');
if(fc){const A=JSON.parse(fc.dataset.areas),area=$('.fc-area',fc),sub=$('.fc-sub',fc),q=$('.fc-q',fc),lk=$('.fc-link',fc);let tm=null;
 $$('.pick').forEach(b=>b.addEventListener('click',()=>{$$('.pick').forEach(x=>x.setAttribute('aria-pressed',x===b));const id=b.dataset.area,[name,short]=A[id];
  const label=name.toUpperCase();sub.textContent=short;q.textContent=`“Hello, I’d like to make an appointment about ${name.toLowerCase().replace('wills & trusts','a will or trust').replace('lifetime documents','lifetime documents like a power of attorney')}.”`;
  lk.href=A[id][2]||('practice-areas.html#'+id);$('span',lk).textContent='Read about '+name;
  clearInterval(tm);if(RM){area.textContent=label;return}area.textContent='';area.classList.add('typing');let i=0;tm=setInterval(()=>{area.textContent=label.slice(0,++i);if(i>=label.length){clearInterval(tm);area.classList.remove('typing')}},38)}))}
/* CTA stamp */
const ctas=$$('.cta');if(RM)ctas.forEach(c=>c.classList.add('in'));else{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.35});ctas.forEach(c=>io.observe(c))}
/* practice index current */
const idx=$$('.idx a');if(idx.length&&'IntersectionObserver'in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)idx.forEach(a=>a.classList.toggle('cur',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-40% 0px -55% 0px'});$$('.doc').forEach(d=>io.observe(d))}
/* appointment book: today in Orange Park (America/New_York) */
const ab=$('.ab-days');if(ab){const d=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short'}).format(new Date());const li=$(`li[data-day="${d}"]`,ab);
 if(li){li.classList.add('today');const t=$('.ab-today');if(t)t.textContent='Today is '+$('.dn',li).textContent+(/Closed/.test(li.textContent)?' · office closed':' · office open, call first')}}
/* practice-areas dropdown: hover + focus on desktop, tap on mobile, Esc closes */
$$('.dd').forEach(dd=>{const b=$('.dd-btn',dd),m=$('.dd-menu',dd);let t=null;
 const set=o=>{dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Hide practice areas':'Show practice areas')};
 const hover=matchMedia('(hover:hover)');
 dd.addEventListener('mouseenter',()=>{if(!hover.matches)return;clearTimeout(t);set(true)});
 dd.addEventListener('mouseleave',()=>{if(!hover.matches)return;t=setTimeout(()=>{if(!dd.contains(document.activeElement))set(false)},160)});
 let esc=false;dd.addEventListener('focusin',()=>{clearTimeout(t);if(esc){esc=false;return}set(true)});
 dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget))set(false)});
 b.addEventListener('click',()=>set(!dd.classList.contains('open')));
 dd.addEventListener('keydown',e=>{if(e.key==='Escape'&&dd.classList.contains('open')){e.preventDefault();set(false);esc=true;b.focus({preventScroll:true});esc=false}
  if(e.key==='ArrowDown'&&(e.target===b||e.target===dd.firstElementChild)){e.preventDefault();set(true);const f=$('a',m);if(f)f.focus()}});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&dd.classList.contains('open')&&!dd.contains(document.activeElement))set(false)});
 document.addEventListener('click',e=>{if(!dd.contains(e.target))set(false)})});
$$('.mdd-btn').forEach(b=>{const m=document.getElementById(b.getAttribute('aria-controls'));
 b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Hide practice areas':'Show practice areas');m.hidden=!o});
 b.closest('.mdd').addEventListener('keydown',e=>{if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){b.click();b.focus()}})});
/* demo pill */
const dm=$('.demo');if(dm)$('button',dm).addEventListener('click',()=>dm.remove());
/* ledger easter egg: type 1984 */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;buf=(buf+e.key).slice(-4);if(buf==='1984'){buf='';if($('.egg'))return;const n=document.createElement('div');n.className='egg';n.setAttribute('role','status');n.innerHTML='<b>Ledger entry · 1984</b>Richard W. Cobb, Esq. opens his solo practice. The file has been kept ever since.';document.body.appendChild(n);requestAnimationFrame(()=>requestAnimationFrame(()=>n.classList.add('show')));setTimeout(()=>{n.classList.remove('show');setTimeout(()=>n.remove(),600)},4200)}});
})();
