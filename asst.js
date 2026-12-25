/* Trigpoint Studio: the assistant on the pages that don't load urllang.js (about, pricing, legal,
   share your tool, 404 and the /learn/ guides). It works like on the other pages: a light chat
   bubble shows straight away, and the assistant itself (the scripts listed in the page as
   <script type="text/x-late" data-src=…>) loads only when the bubble is tapped or the address
   ends in #assistant. A short hint near the bubble says, once per visit, that the assistant is there
   (the same hint is in urllang.js for the other pages). */
(function(){
'use strict';
const H=document.documentElement,LG=['ar','en','ur','tr','fr','de','es'];
const lang=(()=>{const l=(H.getAttribute('data-url-lang')||H.lang||'').slice(0,2).toLowerCase();return LG.includes(l)?l:'ar'})();
let late=0;
function loadLate(then){
 if(late){if(then){if(late.done)setTimeout(then,60);else late.push(then)}return}
 const list=[...document.querySelectorAll('script[type="text/x-late"][data-src]')];
 late=then?[then]:[];if(!list.length)return;
 list.forEach((t,i)=>{const s=document.createElement('script');s.src=t.getAttribute('data-src');s.async=false;
  if(i===list.length-1)s.onload=()=>{const q=late;late=[];late.done=1;q.forEach(f=>setTimeout(f,60))};document.body.appendChild(s)});
}
const openAssistant=b=>()=>{if(window.TPAssistant)TPAssistant.open();else if(b&&b.isConnected)b.click()};
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-open-assistant]');
 if(b)try{localStorage.setItem('tp-hint-off','1')}catch{}
 if(b&&!window.TPAssistant&&!(late&&late.done)){e.preventDefault();e.stopImmediatePropagation();b.setAttribute('aria-busy','true');loadLate(openAssistant(b))}},true);
const FAB={ar:'افتح المساعد',en:'Open assistant',ur:'اسسٹنٹ کھولیں',tr:'Asistanı aç',fr:'Ouvrir l’assistant',de:'Assistent öffnen',es:'Abrir asistente'};
function stubFab(){
 if(!document.querySelector('script[type="text/x-late"][data-src*="assistant.js"]')||document.getElementById('tp-fab'))return;
 const f=document.createElement('button');f.id='tp-fab';f.type='button';f.className='tp-fab';f.dataset.openAssistant='1';f.setAttribute('aria-label',FAB[lang]);f.title=FAB[lang];
 f.innerHTML='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M12 3c5 0 9 3.4 9 7.6 0 4.2-4 7.6-9 7.6-1 0-2-.1-2.9-.4L4.5 20l1.2-3.6C4 15 3 12.9 3 10.6 3 6.4 7 3 12 3z"/><circle cx="8.3" cy="10.7" r="1.3" fill="#d7f16f"/><circle cx="12" cy="10.7" r="1.3" fill="#d7f16f"/><circle cx="15.7" cy="10.7" r="1.3" fill="#d7f16f"/></svg><span class="tp-fab-dot"></span>';
 document.body.appendChild(f);
}
/* hint: once per visit, gone for good after the visitor opens the assistant or closes the hint */
const HINT={ar:['عندك سؤال؟ اسألني هنا 👋','إغلاق'],en:['Got a question? Ask me here 👋','Close'],ur:['کوئی سوال ہے؟ یہاں پوچھیں 👋','بند کریں'],tr:['Sorunuz mu var? Buradan sorun 👋','Kapat'],fr:['Une question ? Posez-la ici 👋','Fermer'],de:['Eine Frage? Fragen Sie hier 👋','Schließen'],es:['¿Tienes una pregunta? Pregúntame aquí 👋','Cerrar']};
function hint(){
 try{if(localStorage.getItem('tp-hint-off')||sessionStorage.getItem('tp-hint'))return}catch{return}
 setTimeout(()=>{
  const fab=document.getElementById('tp-fab');if(!fab||document.querySelector('.tp-hint')||!fab.getBoundingClientRect().width)return;
  try{sessionStorage.setItem('tp-hint','1')}catch{}
  const t=HINT[lang];const h=document.createElement('div');h.className='tp-hint';h.lang=lang;h.dir=lang==='ar'||lang==='ur'?'rtl':'ltr';h.setAttribute('role','status');
  h.innerHTML=`<span>${t[0]}</span><button type="button" class="tp-hint-x" aria-label="${t[1]}">×</button>`;
  const off=()=>{try{localStorage.setItem('tp-hint-off','1')}catch{}};
  let tick=0;const end=()=>{clearInterval(tick);h.remove()};
  const place=()=>{const f=document.getElementById('tp-fab'),r=f&&f.getBoundingClientRect();
   if(!r||!r.width||f.classList.contains('hide')){end();return}
   const left=r.left+r.width/2<innerWidth/2;h.classList.toggle('tp-hl',left);h.classList.toggle('tp-hr',!left);
   h.style.bottom=(innerHeight-r.top+12)+'px';h.style.left=left?r.left+'px':'auto';h.style.right=left?'auto':(innerWidth-r.right)+'px'};
  h.querySelector('button').addEventListener('click',e=>{e.stopPropagation();off();end()});
  h.addEventListener('click',()=>{off();end();const f=document.getElementById('tp-fab');if(f)f.click()});
  document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('#tp-fab,[data-open-assistant]')){off();end()}},true);
  document.body.appendChild(h);place();tick=setInterval(place,400);setTimeout(end,10000);
 },2500);
}
const start=()=>{stubFab();hint()};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
if(location.hash==='#assistant')loadLate(openAssistant(null));
})();
