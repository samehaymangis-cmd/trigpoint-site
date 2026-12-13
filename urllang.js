/* urllang.js — Arabic pages live at /…, English pages at /en/… (made by stamp.py).
   Loaded first. 1) Clears the pre-written page content (<!--pr--> blocks, written for search
   engines) so the other scripts start from the same empty boxes as before. 2) Starts each page
   in the language of its address; a visitor's own choice of Urdu, Turkish, French, German or
   Spanish is still kept. 3) Choosing Arabic or English opens the matching address. 4) Offers a
   one-line bar when the visitor's language has its own version. 5) On /en/ pages, links to
   other pages go to their English versions. 6) Loads the assistant after the page (see below). */
(function(){
'use strict';
const html=document.documentElement;
const urlLang=html.getAttribute('data-url-lang')||'ar';
const KEY='afaqware-language',BAR='tp-langbar-off',PAIR=['ar','en'];
['product-grid','steps-grid','product-content','tools-content','tool-content'].forEach(id=>{
 const el=document.getElementById(id);
 if(el&&el.firstChild&&el.firstChild.nodeType===8&&el.firstChild.data==='pr')el.innerHTML='';
});
const alt=l=>{const a=document.querySelector(`link[rel="alternate"][hreflang="${l}"]`);return a?a.getAttribute('href'):''};
const get=k=>{try{return localStorage.getItem(k)||''}catch(e){return''}};
const set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
function go(l){const u=alt(l);if(!u)return false;const t=new URL(u,location.href);location.href=t.pathname+location.search+location.hash;return true}

/* English pages: send links to other pages to their English versions. */
const EN=/^\/(?:index(?:\.html)?|tools(?:\.html)?|tools\/[a-z0-9-]+(?:\.html)?|products\/[a-z0-9-]+(?:\.html)?)?$/;
function toEn(a){
 const raw=a.getAttribute('href');if(!raw||/^(?:[a-z]+:|\/\/)/i.test(raw)&&!raw.startsWith(location.origin))return;
 let u;try{u=new URL(raw,document.baseURI)}catch(e){return}
 if(u.origin!==location.origin||u.pathname.startsWith('/en/')||!EN.test(u.pathname))return;
 const p=u.pathname==='/'||/^\/index(\.html)?$/.test(u.pathname)?'/en/':'/en'+u.pathname;
 a.setAttribute('href',p+u.search+u.hash);
}
if(urlLang==='en')['click','auxclick','contextmenu'].forEach(ev=>document.addEventListener(ev,e=>{const a=e.target.closest&&e.target.closest('a[href]');if(a)toEn(a)},true));

function bar(){
 const saved=get(KEY),browser=(navigator.language||'').split('-')[0].toLowerCase();
 const want=PAIR.includes(saved)?saved:PAIR.includes(browser)?browser:'';
 if(!want||want===urlLang||!alt(want)||get(BAR))return;
 const msg=want==='en'?['This page is available in English.','Open in English']:['هذه الصفحة متاحة بالعربية.','افتحها بالعربية'];
 const st=document.createElement('style');
 st.textContent='.tp-langbar{position:relative;z-index:60;display:flex;gap:.8rem;align-items:center;justify-content:center;flex-wrap:wrap;padding:.55rem 2.6rem;background:#124735;color:#fff;font-size:.92rem;line-height:1.4}.tp-langbar a{color:#d7f16f;font-weight:700;text-decoration:underline}.tp-langbar button{position:absolute;inset-inline-end:.6rem;top:50%;transform:translateY(-50%);background:none;border:0;color:#fff;font-size:1.3rem;cursor:pointer;line-height:1}';
 const b=document.createElement('div');b.className='tp-langbar';b.setAttribute('role','region');b.setAttribute('aria-label','Language');
 b.lang=want;b.dir=want==='ar'?'rtl':'ltr';
 b.innerHTML=`<span>${msg[0]}</span><a href="${alt(want)}">${msg[1]}</a><button type="button" aria-label="Close">×</button>`;
 b.querySelector('a').addEventListener('click',e=>{e.preventDefault();set(KEY,want);go(want)});
 b.querySelector('button').addEventListener('click',()=>{set(BAR,'1');b.remove()});
 document.head.appendChild(st);document.body.prepend(b);
}

/* The assistant (assistant.js with its knowledge file kb.js and search library) is listed in
   the pages as <script type="text/x-late" data-src=…> and loaded here once the page has
   finished loading, so it no longer delays the first view. Pressing an "ask the assistant"
   button before then loads it at once. */
let late=0;
function loadLate(then){
 if(late){if(then){if(late.done)setTimeout(then,60);else late.push(then)}return}
 const list=[...document.querySelectorAll('script[type="text/x-late"][data-src]')];
 late=then?[then]:[];if(!list.length)return;
 list.forEach((t,i)=>{const s=document.createElement('script');s.src=t.getAttribute('data-src');s.async=false;
  if(i===list.length-1)s.onload=()=>{const q=late;late=[];late.done=1;
   /* the home FAQ adds its group-offer question from kb.js, so draw it again now that kb.js is here */
   const f=document.getElementById('faq');if(f&&typeof renderFAQ==='function')try{renderFAQ(f)}catch(e){}
   q.forEach(f=>setTimeout(f,60))};document.body.appendChild(s)});
}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-open-assistant]');
 if(b&&!window.TPAssistant&&!(late&&late.done)){e.preventDefault();e.stopImmediatePropagation();loadLate(()=>b.click())}},true);
if(document.readyState==='complete')setTimeout(()=>loadLate(),200);else window.addEventListener('load',()=>setTimeout(()=>loadLate(),200));
setTimeout(()=>loadLate(),6000);

/* Runs before site.js's own start-up (this listener is added first), so the page starts
   in the language of its address. */
document.addEventListener('DOMContentLoaded',()=>{
 if(typeof LANGS==='undefined'||typeof setLanguage!=='function'||!alt(urlLang==='ar'?'en':'ar'))return;
 window.fillLanguageSelect=function(){
  const select=document.getElementById('language');if(!select)return;
  select.innerHTML=LANGS.map(([code,name])=>`<option value="${code}">${name}</option>`).join('');
  const has=c=>LANGS.some(x=>x[0]===c);
  const saved=get(KEY),browser=(navigator.language||'en').split('-')[0].toLowerCase();
  const initial=has(saved)&&!PAIR.includes(saved)?saved:!saved&&has(browser)&&!PAIR.includes(browser)?browser:urlLang;
  select.value=initial;
  select.addEventListener('change',()=>{const v=select.value;if(PAIR.includes(v)&&v!==urlLang){set(KEY,v);if(go(v))return}setLanguage(v)});
  setLanguage(initial,false);
  bar();
 };
});
})();
