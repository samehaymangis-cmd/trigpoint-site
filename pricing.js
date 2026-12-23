/* pricing.js — the pricing page: approximate local-currency amounts and the payment-link slot.
   Prices themselves are written into the page by static_pages.py from site.js / shop.js (USD).
   Exchange rates: ExchangeRate-API open access (https://www.exchangerate-api.com), cached 12 hours
   in the browser; attribution is shown under the prices as its terms require. If the rates cannot
   be loaded, the page simply shows US dollars. */

/* Online payment links, one per app, added later. Leave an app out (or empty) to hide its button.
   Example: 'waypoint107':'https://pay.example.com/...'  */
const PAY_LINKS={
};

(function(){
'use strict';
const D=window.TP_PRICING||{lang:'en'};const L=D.lang;
const loc={ar:'ar-EG-u-nu-latn',ur:'ur-PK-u-nu-latn',en:'en-US',tr:'tr-TR',fr:'fr-FR',de:'de-DE',es:'es-ES'}[L]||'en-US';
const CURS=['USD','SAR','AED','QAR','KWD','BHD','OMR','EGP','JOD','IQD','MAD','DZD','TND','PKR','INR','TRY','EUR','GBP','CHF','CAD','AUD','MXN','COP'];
const REG={sa:'SAR',eg:'EGP',ae:'AED',kw:'KWD',qa:'QAR',bh:'BHD',om:'OMR',us:'USD',pk:'PKR',tr:'TRY',de:'EUR',at:'EUR',ch:'CHF',fr:'EUR',be:'EUR',es:'EUR',mx:'MXN',co:'COP',ma:'MAD',dz:'DZD',tn:'TND',jo:'JOD',iq:'IQD',gb:'GBP',ca:'CAD',au:'AUD',in:'INR'};
const TZ={'Asia/Riyadh':'SAR','Africa/Cairo':'EGP','Asia/Dubai':'AED','Asia/Kuwait':'KWD','Asia/Qatar':'QAR','Asia/Bahrain':'BHD','Asia/Muscat':'OMR','Asia/Karachi':'PKR','Asia/Amman':'JOD','Asia/Baghdad':'IQD','Africa/Casablanca':'MAD','Africa/Algiers':'DZD','Africa/Tunis':'TND','Europe/Istanbul':'TRY','Asia/Kolkata':'INR','Asia/Calcutta':'INR','Europe/London':'GBP','Europe/Zurich':'CHF','Europe/Berlin':'EUR','Europe/Paris':'EUR','Europe/Madrid':'EUR','Europe/Vienna':'EUR','Europe/Brussels':'EUR','Europe/Rome':'EUR','Europe/Amsterdam':'EUR','America/Mexico_City':'MXN','America/Bogota':'COP','America/Toronto':'CAD','Australia/Sydney':'AUD'};
const get=k=>{try{return localStorage.getItem(k)}catch(e){return null}};
const put=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
function guess(){
  const s=get('tp-cur');if(s&&CURS.includes(s))return s;
  const r=get('tp-region');if(r&&REG[r])return REG[r];
  let tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
  if(TZ[tz])return TZ[tz];
  return{tr:'TRY',ur:'PKR',fr:'EUR',de:'EUR',es:'EUR',ar:'SAR'}[L]||'USD'}
let cur=guess(),rates=null,updated='';
const names=(()=>{try{return new Intl.DisplayNames([loc],{type:'currency'})}catch(e){return null}})();
const sel=document.getElementById('cur');
if(sel){sel.innerHTML=CURS.map(c=>`<option value="${c}">${c}${names?' · '+names.of(c):''}</option>`).join('');sel.value=cur;
  sel.addEventListener('change',()=>{cur=sel.value;put('tp-cur',cur);paint()})}
function fmt(v,c){const d=v<20?2:0;try{return new Intl.NumberFormat(loc,{style:'currency',currency:c,maximumFractionDigits:d,minimumFractionDigits:0}).format(v)}catch(e){return v.toFixed(d)+' '+c}}
function paint(){
  document.querySelectorAll('[data-loc]').forEach(el=>{const usd=parseFloat(el.dataset.loc);
    el.textContent=(cur!=='USD'&&rates&&rates[cur])?'≈ '+fmt(usd*rates[cur],cur):''});
  const src=document.getElementById('rates-src');if(!src)return;
  if(cur==='USD'){src.textContent='';return}
  if(!rates){src.textContent=D.rateFail||'';return}
  src.innerHTML=`<a href="https://www.exchangerate-api.com" rel="noopener" target="_blank">Rates By Exchange Rate API</a> · ${D.rateSrc||''}: ${updated}`}
function setRates(j){rates=j.rates;let d=new Date((j.time_last_update_unix||0)*1000);
  try{updated=new Intl.DateTimeFormat(loc,{dateStyle:'medium'}).format(d)}catch(e){updated=d.toISOString().slice(0,10)}paint()}
function load(){
  try{const c=JSON.parse(get('tp-rates')||'null');if(c&&c.rates&&Date.now()-c.t<12*3600e3){setRates(c);return}}catch(e){}
  fetch('https://open.er-api.com/v6/latest/USD').then(r=>r.json()).then(j=>{
    if(j&&j.result==='success'&&j.rates){const c={t:Date.now(),rates:j.rates,time_last_update_unix:j.time_last_update_unix};put('tp-rates',JSON.stringify(c));setRates(c)}else{paint()}
  }).catch(()=>paint())}
/* launch prices: show the date in the page language, hide them once the date has passed */
const today=new Date().toISOString().slice(0,10);
document.querySelectorAll('[data-until]').forEach(el=>{if(today>el.dataset.until){el.remove();return}
  el.querySelectorAll('[data-date]').forEach(s=>{try{s.textContent=new Intl.DateTimeFormat(loc,{dateStyle:'long',timeZone:'UTC'}).format(new Date(s.dataset.date+'T00:00:00Z'))}catch(e){}})});
/* a discount code the visitor typed earlier on the site or came with (?code=), kept 30 days: added to the WhatsApp message */
let promoCode='';try{const u=new URLSearchParams(location.search);promoCode=(u.get('code')||u.get('ref')||'').toUpperCase().replace(/[^A-Z0-9-]/g,'').slice(0,40);
 if(promoCode)localStorage.setItem('tp-code',JSON.stringify({c:promoCode,t:Date.now()}));else{const v=JSON.parse(localStorage.getItem('tp-code')||'null');if(v&&v.c&&Date.now()-v.t<30*864e5)promoCode=v.c}}catch(e){}
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="wa.me/"]');if(!a||!promoCode)return;try{const u=new URL(a.href);const t=u.searchParams.get('text')||'';if(t.includes(promoCode))return;
 a.href=u.origin+u.pathname+'?text='+encodeURIComponent((t?t+'\n':'')+({ar:'كود الخصم',ur:'ڈسکاؤنٹ کوڈ',tr:'İndirim kodu',fr:'Code promo',de:'Rabattcode',es:'Código de descuento'}[document.documentElement.lang.slice(0,2)]||'Discount code')+': '+promoCode)}catch(e){}},true);
/* payment links (empty for now: buttons stay hidden) */
document.querySelectorAll('[data-pay]').forEach(a=>{const u=PAY_LINKS[a.dataset.pay];if(u&&/^https:\/\//.test(u))a.href=u});
/* Egypt: show the EGP line on each card and move the "Paying from Egypt" block up for visitors in Egypt
   (region chosen on the site, or the Cairo time zone). The block itself is always on the page. */
let eg=get('tp-region')==='eg';
if(!get('tp-region')){try{eg=Intl.DateTimeFormat().resolvedOptions().timeZone==='Africa/Cairo'}catch(e){}}
const egSec=document.getElementById('egypt');
if(eg&&egSec){document.documentElement.classList.add('tp-eg');const grid=document.querySelector('.price-grid');if(grid)grid.before(egSec)}
paint();load();
})();
