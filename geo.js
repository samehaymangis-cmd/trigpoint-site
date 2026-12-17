/* geo.js — Waypoint 107: put the visitor's own country first.
   Country comes from locale.js (window.REGION: saved choice › time zone + language), the one region setting for the whole site.
   The app still covers all 7 countries; the others are listed smaller. */
const GEO_ORDER=['SA','AE','QA','KW','BH','EG','US'];
const GEO_TZ={'Asia/Riyadh':'SA','Asia/Dubai':'AE','Asia/Qatar':'QA','Asia/Kuwait':'KW','Asia/Bahrain':'BH','Africa/Cairo':'EG'};
const GEO_AUTH={SA:'GACA',AE:'GCAA',QA:'QCAA',KW:'DGCA',BH:'CAA',EG:'ECAA',US:'FAA Part 107'};
const GEO_T={
ar:{n:{SA:'السعودية',AE:'الإمارات',QA:'قطر',KW:'الكويت',BH:'البحرين',EG:'مصر',US:'أمريكا'},
 h:c=>c==='US'?'استعد لاختبار FAA Part 107 بثقة':['QA','BH'].includes(c)?`استعد لترخيص الدرون في ${GEO_T.ar.n[c]}`:`استعد لاختبار رخصة الدرون في ${GEO_T.ar.n[c]}`,
 by:a=>`مبني على لوائح ${a}`,also:'ويغطي أيضًا:',pick:'بلدك:',all:'كل الدول'},
en:{n:{SA:'Saudi Arabia',AE:'the UAE',QA:'Qatar',KW:'Kuwait',BH:'Bahrain',EG:'Egypt',US:'the USA'},
 s:{SA:'Saudi Arabia',AE:'UAE',QA:'Qatar',KW:'Kuwait',BH:'Bahrain',EG:'Egypt',US:'USA'},
 h:c=>c==='US'?'Prepare for the FAA Part 107 exam with confidence':['QA','BH'].includes(c)?`Get ready for drone licensing in ${GEO_T.en.n[c]}`:`Prepare for the drone license exam in ${GEO_T.en.n[c]}`,
 by:a=>`Built on ${a} rules`,also:'Also covers:',pick:'Your country:',all:'All countries'},
ur:{n:{SA:'سعودی عرب',AE:'متحدہ عرب امارات',QA:'قطر',KW:'کویت',BH:'بحرین',EG:'مصر',US:'امریکہ'},
 h:c=>c==='US'?'FAA Part 107 امتحان کی تیاری اعتماد سے کریں':['QA','BH'].includes(c)?`${GEO_T.ur.n[c]} میں ڈرون لائسنسنگ کی تیاری کریں`:`${GEO_T.ur.n[c]} میں ڈرون لائسنس امتحان کی تیاری کریں`,
 by:a=>`${a} کے قوانین پر مبنی`,also:'یہ بھی شامل:',pick:'آپ کا ملک:',all:'تمام ممالک'}};
function gT(){return GEO_T[currentLang]||GEO_T.en}
function gName(c,short){const t=gT();return(short&&t.s&&t.s[c])||t.n[c]}
let GEO=null;try{const s=localStorage.getItem('tp-country');if(s&&(GEO_ORDER.includes(s)||s==='ALL'))GEO=s}catch{}
function geoGuessTZ(){try{const z=Intl.DateTimeFormat().resolvedOptions().timeZone||'';if(GEO_TZ[z])return GEO_TZ[z];if(/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Boise|Indiana|Kentucky)|^Pacific\/Honolulu/.test(z))return 'US'}catch{}return null}
/* single source of truth: locale.js (window.REGION, stored as tp-region) */
function geoCountry(){try{if(window.REGION){const r=(REGION.get()||'').toUpperCase();return GEO_ORDER.includes(r)?r:null}}catch{}return GEO&&GEO!=='ALL'?GEO:null}
function geoBar(c){const t=gT();const others=GEO_ORDER.filter(x=>x!==c);
 return`<div class="geo-bar"><span class="geo-pin">📍 <b>${gName(c,1)}</b> · ${t.by(GEO_AUTH[c])}</span><span class="geo-also">${t.also} ${others.map(x=>`<button type="button" data-geo="${x}">${gName(x,1)}</button>`).join(' · ')}</span></div>`}
function applyGeo(){
 const c=geoCountry();const t=gT();const app=APPS.find(a=>a.id==='waypoint107');if(!app)return;
 const base=appCopy(app,'appHeadline');
 document.querySelectorAll('.geo-bar').forEach(e=>e.remove());
 // product page title
 document.querySelectorAll('[data-app-title="waypoint107"]').forEach(el=>{el.textContent=c?t.h(c):base;el.insertAdjacentHTML('afterend',c?geoBar(c):`<div class="geo-bar"><span class="geo-also">${t.pick} ${GEO_ORDER.map(x=>`<button type="button" data-geo="${x}">${gName(x,1)}</button>`).join(' · ')}</span></div>`)});
 // browser title follows the same country as the heading
 if(document.body.dataset.page==='product'&&document.querySelector('[data-app-title="waypoint107"]'))document.title=c?`Waypoint 107 | ${t.h(c)}`:(typeof seoTitle==='function'?seoTitle(app):document.title);
 // home card headline (h3 that carries the base headline or a previous country headline)
 document.querySelectorAll('.product-card h3,.mini-card h3').forEach(h=>{const card=h.closest('.product-card,.mini-card');if(!card||!card.querySelector('[href*="waypoint107"],[data-add-cart="waypoint107"]'))return;
  if(h.dataset.geoBase===undefined)h.dataset.geoBase=h.textContent;if(h.dataset.geoBase!==base&&h.textContent!==base&&!GEO_ORDER.some(x=>h.textContent===t.h(x)))return;
  h.textContent=c?t.h(c):base;if(c&&card.classList.contains('product-card'))h.insertAdjacentHTML('afterend',`<div class="geo-bar geo-mini"><span class="geo-pin">📍 ${gName(c,1)} · ${GEO_AUTH[c]}</span><span class="geo-also">+6 ${t.also.replace(':','')}</span></div>`)});
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-geo]');if(!b)return;GEO=b.dataset.geo;if(window.REGION)REGION.set(GEO.toLowerCase());applyGeo()});
(function(){
 const _sl=setLanguage;setLanguage=function(l,s=true){_sl(l,s);applyGeo()};
 const _rp=renderProduct;renderProduct=function(){_rp();applyGeo()};
 window.addEventListener('load',()=>{if(window.REGION&&!REGION._tpWrapped){const _set=REGION.set;REGION.set=function(r){_set.call(REGION,r);applyGeo()};REGION._tpWrapped=1}setTimeout(applyGeo,40)});
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',()=>setTimeout(applyGeo,0));else setTimeout(applyGeo,0);
})();
