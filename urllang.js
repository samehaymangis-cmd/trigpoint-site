/* urllang.js — Arabic pages live at /…, the other six languages at /en/, /ur/, /tr/, /fr/, /de/,
   /es/… (made by stamp.py). Loaded first. 1) Clears the pre-written page content (<!--pr--> blocks,
   written for search engines) so the other scripts start from the same empty boxes as before (each box keeps its height
   until the page has loaded, so the footer does not jump up and back).
   2) Starts each page in the language of its address. 3) Choosing a language opens the matching
   address. 4) Offers a one-line bar when the visitor's language has its own version (it floats over the page,
   so it never pushes the content down). 5) On a
   /<lang>/ page, links to other pages go to that language's versions. 6) Loads the assistant when it
   is asked for (see below). */
/* Screen-reader labels in each language (copied from a11y_i18n.py by stamp.py). tpL('close') or tpL('shot',{a:'Waypoint 107'}). */
window.TPL={"en":{"menu":"Open menu","lang":"Choose language","langLabel":"Language","home":"Trigpoint Studio home","crumb":"Breadcrumb","illus":"Trigpoint Studio product suite illustration","zoomIn":"Zoom in","zoomOut":"Zoom out","prev":"Previous","next":"Next","close":"Close","send":"Send","shot":"{a} app screenshot","screen":"{a}, screen {n}","cover":"{a}","video":"{a} intro video","plus":"Add one","minus":"Remove one","vidSum":"Video transcript","reviews":"What customers say"},"ar":{"menu":"فتح القائمة","lang":"اختر اللغة","langLabel":"اللغة","home":"الصفحة الرئيسية لـ Trigpoint Studio","crumb":"مسار التنقل","illus":"رسم توضيحي لتطبيقات Trigpoint Studio","zoomIn":"تكبير","zoomOut":"تصغير","prev":"السابق","next":"التالي","close":"إغلاق","send":"إرسال","shot":"لقطة شاشة من تطبيق {a}","screen":"{a}، الشاشة {n}","cover":"{a}","video":"فيديو تعريفي بتطبيق {a}","plus":"زيادة واحد","minus":"إنقاص واحد","vidSum":"نص الفيديو","reviews":"آراء العملاء"},"ur":{"menu":"مینو کھولیں","lang":"زبان منتخب کریں","langLabel":"زبان","home":"Trigpoint Studio ہوم پیج","crumb":"صفحے کا راستہ","illus":"Trigpoint Studio ایپس کی تصویر","zoomIn":"بڑا کریں","zoomOut":"چھوٹا کریں","prev":"پچھلا","next":"اگلا","close":"بند کریں","send":"بھیجیں","shot":"{a} ایپ کا اسکرین شاٹ","screen":"{a}، اسکرین {n}","cover":"{a}","video":"{a} کی تعارفی ویڈیو","plus":"ایک بڑھائیں","minus":"ایک کم کریں","vidSum":"ویڈیو کا متن","reviews":"صارفین کی رائے"},"tr":{"menu":"Menüyü aç","lang":"Dil seçin","langLabel":"Dil","home":"Trigpoint Studio ana sayfa","crumb":"Sayfa yolu","illus":"Trigpoint Studio uygulamaları çizimi","zoomIn":"Yakınlaştır","zoomOut":"Uzaklaştır","prev":"Önceki","next":"Sonraki","close":"Kapat","send":"Gönder","shot":"{a} uygulamasından ekran görüntüsü","screen":"{a}, ekran {n}","cover":"{a}","video":"{a} tanıtım videosu","plus":"Bir artır","minus":"Bir azalt","vidSum":"Video metni","reviews":"Müşteri yorumları"},"fr":{"menu":"Ouvrir le menu","lang":"Choisir la langue","langLabel":"Langue","home":"Accueil Trigpoint Studio","crumb":"Fil d’Ariane","illus":"Illustration des applications Trigpoint Studio","zoomIn":"Zoom avant","zoomOut":"Zoom arrière","prev":"Précédent","next":"Suivant","close":"Fermer","send":"Envoyer","shot":"Capture d’écran de l’application {a}","screen":"{a}, écran {n}","cover":"{a}","video":"Vidéo de présentation de {a}","plus":"Ajouter un","minus":"Retirer un","vidSum":"Texte de la vidéo","reviews":"Avis des clients"},"de":{"menu":"Menü öffnen","lang":"Sprache wählen","langLabel":"Sprache","home":"Trigpoint Studio Startseite","crumb":"Brotkrumen-Navigation","illus":"Illustration der Trigpoint Studio Apps","zoomIn":"Vergrößern","zoomOut":"Verkleinern","prev":"Zurück","next":"Weiter","close":"Schließen","send":"Senden","shot":"Screenshot der App {a}","screen":"{a}, Bildschirm {n}","cover":"{a}","video":"Einführungsvideo zu {a}","plus":"Eins mehr","minus":"Eins weniger","vidSum":"Text zum Video","reviews":"Kundenstimmen"},"es":{"menu":"Abrir menú","lang":"Elegir idioma","langLabel":"Idioma","home":"Inicio de Trigpoint Studio","crumb":"Ruta de navegación","illus":"Ilustración de las apps de Trigpoint Studio","zoomIn":"Acercar","zoomOut":"Alejar","prev":"Anterior","next":"Siguiente","close":"Cerrar","send":"Enviar","shot":"Captura de pantalla de la app {a}","screen":"{a}, pantalla {n}","cover":"{a}","video":"Vídeo de presentación de {a}","plus":"Añadir uno","minus":"Quitar uno","vidSum":"Texto del vídeo","reviews":"Opiniones de clientes"}};/*/TPL*/
window.TP_REVIEWS={};/*/REV*/
window.tpL=function(k,v){const d=window.TPL[document.documentElement.lang]||window.TPL.en||{};let t=d[k]||(window.TPL.en||{})[k]||k;if(v)for(const x in v)t=t.split('{'+x+'}').join(v[x]);return t};
(function(){const BACK={};for(const l in window.TPL)for(const k of ['menu','lang','home','crumb','illus','zoomIn','zoomOut','prev','next','close','send'])if(!(window.TPL[l][k] in BACK))BACK[window.TPL[l][k]]=k;
 const relabel=()=>{document.querySelectorAll('[aria-label]').forEach(el=>{const k=BACK[el.getAttribute('aria-label')];if(k){const v=window.tpL(k);if(el.getAttribute('aria-label')!==v)el.setAttribute('aria-label',v)}});const lb=document.querySelector('label.sr-only[for="language"]');if(lb)lb.textContent=window.tpL('langLabel')};
 new MutationObserver(relabel).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});document.addEventListener('DOMContentLoaded',relabel)})();
(function(){
'use strict';
const html=document.documentElement;
const urlLang=html.getAttribute('data-url-lang')||'ar';
const KEY='afaqware-language',BAR='tp-langbar-off',PAIR=['ar','en','ur','tr','fr','de','es'];
['product-grid','steps-grid','product-content','tools-content','tool-content'].forEach(id=>{
 const el=document.getElementById(id);
 if(el&&el.firstChild&&el.firstChild.nodeType===8&&el.firstChild.data==='pr'){const h=el.offsetHeight;if(h)el.style.minHeight=h+'px';el.innerHTML='';if(h){const rel=()=>requestAnimationFrame(()=>setTimeout(()=>{el.style.minHeight=''},0));if(document.readyState==='complete')rel();else addEventListener('load',rel,{once:true})}}
});
const alt=l=>{const a=document.querySelector(`link[rel="alternate"][hreflang="${l}"]`);return a?a.getAttribute('href'):''};
const get=k=>{try{return localStorage.getItem(k)||''}catch(e){return''}};
const set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
function go(l){const u=alt(l);if(!u)return false;const t=new URL(u,location.href);location.href=t.pathname+location.search+location.hash;return true}

/* Pages in another language: send links to other pages to that language's versions. */
const EN=/^\/(?:index(?:\.html)?|tools(?:\.html)?|about(?:\.html)?|pricing(?:\.html)?|legal(?:\.html)?|tools\/[a-z0-9-]+(?:\.html)?|products\/[a-z0-9-]+(?:\.html)?)?$/;
function toEn(a){
 const raw=a.getAttribute('href');if(!raw||/^(?:[a-z]+:|\/\/)/i.test(raw)&&!raw.startsWith(location.origin))return;
 let u;try{u=new URL(raw,document.baseURI)}catch(e){return}
 if(u.origin!==location.origin||/^\/(?:en|ur|tr|fr|de|es)\//.test(u.pathname)||!EN.test(u.pathname))return;
 const p=u.pathname==='/'||/^\/index(\.html)?$/.test(u.pathname)?'/'+urlLang+'/':'/'+urlLang+u.pathname;
 a.setAttribute('href',p+u.search+u.hash);
}
if(urlLang!=='ar')['click','auxclick','contextmenu'].forEach(ev=>document.addEventListener(ev,e=>{const a=e.target.closest&&e.target.closest('a[href]');if(a)toEn(a)},true));
/* Search engines read the page after the scripts run and do not click, so fix every link up front:
   the visitor's language version of the page, at its clean address (no .html, which only redirects). */
function cleanLink(a){
 if(!/^https?:$/.test(location.protocol))return;
 const raw=a.getAttribute('href');if(!raw||raw[0]==='#'||a.hasAttribute('download')||/^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(raw)&&!raw.startsWith(location.origin))return;
 let u;try{u=new URL(raw,document.baseURI)}catch(e){return}
 if(u.origin!==location.origin)return;
 let p=u.pathname;const isHtml=/\.html$/.test(p);
 const toLang=urlLang!=='ar'&&!/^\/(?:en|ur|tr|fr|de|es)\//.test(p)&&EN.test(p);
 if(!isHtml&&!toLang)return;
 if(toLang)p=p==='/'||/^\/index(\.html)?$/.test(p)?'/'+urlLang+'/':'/'+urlLang+p;
 p=p.replace(/\/index\.html$/,'/').replace(/\.html$/,'');
 const n=p+u.search+u.hash;if(n!==raw)a.setAttribute('href',n);
}
const cleanIn=n=>{if(n.nodeType!==1)return;if(n.matches('a[href]'))cleanLink(n);n.querySelectorAll('a[href]').forEach(cleanLink)};
document.addEventListener('DOMContentLoaded',()=>{cleanIn(document.documentElement);new MutationObserver(ms=>{for(const m of ms)m.addedNodes.forEach(cleanIn)}).observe(document.documentElement,{childList:true,subtree:true})});

function bar(){
 const saved=get(KEY),browser=(navigator.language||'').split('-')[0].toLowerCase();
 const want=PAIR.includes(saved)?saved:PAIR.includes(browser)?browser:'';
 if(!want||want===urlLang||!alt(want)||get(BAR))return;
 const M={ar:['هذه الصفحة متاحة بالعربية.','افتحها بالعربية'],en:['This page is available in English.','Open in English'],ur:['یہ صفحہ اردو میں دستیاب ہے۔','اردو میں کھولیں'],tr:['Bu sayfa Türkçe olarak da var.','Türkçe aç'],fr:['Cette page existe en français.','Ouvrir en français'],de:['Diese Seite gibt es auf Deutsch.','Auf Deutsch öffnen'],es:['Esta página está disponible en español.','Abrir en español']};
 const msg=M[want]||M.en;
 const st=document.createElement('style');
 st.textContent='.tp-langbar{position:fixed;z-index:60;left:50%;transform:translateX(-50%);bottom:16px;width:min(560px,calc(100% - 20px));box-sizing:border-box;border-radius:14px;box-shadow:0 10px 30px #0004;display:flex;gap:.8rem;align-items:center;justify-content:center;flex-wrap:wrap;padding:.6rem 2.6rem;background:#124735;color:#fff;font-size:.92rem;line-height:1.4}@media(max-width:720px){.tp-langbar{bottom:84px}}.tp-langbar a{color:#d7f16f;font-weight:700;text-decoration:underline}.tp-langbar button{position:absolute;inset-inline-end:.6rem;top:50%;transform:translateY(-50%);background:none;border:0;color:#fff;font-size:1.3rem;cursor:pointer;line-height:1}';
 const b=document.createElement('div');b.className='tp-langbar';b.setAttribute('role','region');b.setAttribute('aria-label',tpL('langLabel'));
 b.lang=want;b.dir=want==='ar'||want==='ur'?'rtl':'ltr';
 b.innerHTML=`<span>${msg[0]}</span><a href="${alt(want)}">${msg[1]}</a><button type="button" aria-label="${tpL('close')}">×</button>`;
 b.querySelector('a').addEventListener('click',e=>{e.preventDefault();set(KEY,want);go(want)});
 b.querySelector('button').addEventListener('click',()=>{set(BAR,'1');b.remove()});
 document.head.appendChild(st);document.body.prepend(b);
 const lb=()=>{if(b.isConnected)html.style.setProperty('--tp-lb',b.offsetHeight+'px')};lb();addEventListener('resize',lb);
}

/* Pictures: give each app picture its width and height (sizes written here by stamp.py), so the
   browser keeps their space before they load and the page does not jump. */
const IMG_DIMS={"480x960":["drone/guide/ar/assist.jpg","drone/guide/ar/assist.webp","drone/guide/ar/cards.jpg","drone/guide/ar/cards.webp","drone/guide/ar/country.jpg","drone/guide/ar/country.webp","drone/guide/ar/exam.jpg","drone/guide/ar/exam.webp","drone/guide/ar/home.jpg","drone/guide/ar/home.webp","drone/guide/ar/listen.jpg","drone/guide/ar/listen.webp","drone/guide/ar/mistakes.jpg","drone/guide/ar/mistakes.webp","drone/guide/ar/pick.jpg","drone/guide/ar/pick.webp","drone/guide/ar/practice.jpg","drone/guide/ar/practice.webp","drone/guide/ar/pro.jpg","drone/guide/ar/pro.webp","drone/guide/ar/settings.jpg","drone/guide/ar/settings.webp","drone/guide/ar/topic.jpg","drone/guide/ar/topic.webp","drone/guide/ar/visual.jpg","drone/guide/ar/visual.webp","drone/guide/ar/wx.jpg","drone/guide/ar/wx.webp","drone/guide/en/assist.jpg","drone/guide/en/assist.webp","drone/guide/en/cards.jpg","drone/guide/en/cards.webp","drone/guide/en/country.jpg","drone/guide/en/country.webp","drone/guide/en/exam.jpg","drone/guide/en/exam.webp","drone/guide/en/home.jpg","drone/guide/en/home.webp","drone/guide/en/listen.jpg","drone/guide/en/listen.webp","drone/guide/en/mistakes.jpg","drone/guide/en/mistakes.webp","drone/guide/en/pick.jpg","drone/guide/en/pick.webp","drone/guide/en/practice.jpg","drone/guide/en/practice.webp","drone/guide/en/pro.jpg","drone/guide/en/pro.webp","drone/guide/en/settings.jpg","drone/guide/en/settings.webp","drone/guide/en/topic.jpg","drone/guide/en/topic.webp","drone/guide/en/visual.jpg","drone/guide/en/visual.webp","drone/guide/en/wx.jpg","drone/guide/en/wx.webp","drone/guide/ur/assist.jpg","drone/guide/ur/assist.webp","drone/guide/ur/cards.jpg","drone/guide/ur/cards.webp","drone/guide/ur/country.jpg","drone/guide/ur/country.webp","drone/guide/ur/exam.jpg","drone/guide/ur/exam.webp","drone/guide/ur/home.jpg","drone/guide/ur/home.webp","drone/guide/ur/listen.jpg","drone/guide/ur/listen.webp","drone/guide/ur/mistakes.jpg","drone/guide/ur/mistakes.webp","drone/guide/ur/pick.jpg","drone/guide/ur/pick.webp","drone/guide/ur/practice.jpg","drone/guide/ur/practice.webp","drone/guide/ur/pro.jpg","drone/guide/ur/pro.webp","drone/guide/ur/settings.jpg","drone/guide/ur/settings.webp","drone/guide/ur/topic.jpg","drone/guide/ur/topic.webp","drone/guide/ur/visual.jpg","drone/guide/ur/visual.webp","drone/guide/ur/wx.jpg","drone/guide/ur/wx.webp"],"540x960":["drone/img/ar-1.jpg","drone/img/ar-1.webp","drone/img/ar-2.jpg","drone/img/ar-2.webp","drone/img/ar-3.jpg","drone/img/ar-3.webp","drone/img/ar-4.jpg","drone/img/ar-4.webp","drone/img/ar-5.jpg","drone/img/ar-5.webp","drone/img/ar-6.jpg","drone/img/ar-6.webp","drone/img/en-1.jpg","drone/img/en-1.webp","drone/img/en-2.jpg","drone/img/en-2.webp","drone/img/en-3.jpg","drone/img/en-3.webp","drone/img/en-4.jpg","drone/img/en-4.webp","drone/img/en-5.jpg","drone/img/en-5.webp","drone/img/en-6.jpg","drone/img/en-6.webp","drone/img/ur-1.jpg","drone/img/ur-1.webp","drone/img/ur-2.jpg","drone/img/ur-2.webp","drone/img/ur-3.jpg","drone/img/ur-3.webp","drone/img/ur-4.jpg","drone/img/ur-4.webp","drone/img/ur-5.jpg","drone/img/ur-5.webp","drone/img/ur-6.jpg","drone/img/ur-6.webp","drone/vid/intro-ar.jpg","drone/vid/intro-ar.webp","drone/vid/intro-en.jpg","drone/vid/intro-en.webp","drone/vid/intro-ur.jpg","drone/vid/intro-ur.webp","tools/vid/geokml-ar.webp","tools/vid/geokml-en.webp","tools/vid/kml-ar.webp","tools/vid/kml-en.webp","tools/vid/legend-ar.webp","tools/vid/legend-en.webp","tools/vid/sosa-ar.webp","tools/vid/sosa-en.webp","tools/vid/survey-ar.webp"],"512x512":["drone/img/icon.png","icons/baseline-pmp.png","icons/benchmark-gisp.png","icons/waypoint107.png"],"1200x630":["drone/img/og.jpg","drone/img/og.webp","tools/covers/arearon.jpg","tools/covers/arearon.webp","tools/covers/autodim.jpg","tools/covers/autodim.webp","tools/covers/b4ufly.jpg","tools/covers/b4ufly.webp","tools/covers/cloudcompare.jpg","tools/covers/cloudcompare.webp","tools/covers/coordconv.jpg","tools/covers/coordconv.webp","tools/covers/dgrid.jpg","tools/covers/dgrid.webp","tools/covers/dwgkmlvlx.jpg","tools/covers/dwgkmlvlx.webp","tools/covers/ecoor.jpg","tools/covers/ecoor.webp","tools/covers/emlid.jpg","tools/covers/emlid.webp","tools/covers/excel2cad.jpg","tools/covers/excel2cad.webp","tools/covers/ganttproject.jpg","tools/covers/ganttproject.webp","tools/covers/geoconvert.jpg","tools/covers/geoconvert.webp","tools/covers/geoformats.jpg","tools/covers/geoformats.webp","tools/covers/geokml.jpg","tools/covers/geokml.webp","tools/covers/kml.jpg","tools/covers/kml.webp","tools/covers/leemac.jpg","tools/covers/leemac.webp","tools/covers/legend.jpg","tools/covers/legend.webp","tools/covers/mapshaper.jpg","tools/covers/mapshaper.webp","tools/covers/missionplanner.jpg","tools/covers/missionplanner.webp","tools/covers/poa.jpg","tools/covers/poa.webp","tools/covers/projectlibre.jpg","tools/covers/projectlibre.webp","tools/covers/qfield.jpg","tools/covers/qfield.webp","tools/covers/rtklib.jpg","tools/covers/rtklib.webp","tools/covers/sosa.jpg","tools/covers/sosa.webp","tools/covers/swmaps.jpg","tools/covers/swmaps.webp","tools/covers/tppts.jpg","tools/covers/tppts.webp","tools/covers/webodm.jpg","tools/covers/webodm.webp","tools/covers/whitebox.jpg","tools/covers/whitebox.webp","tools/covers/xyz2cad.jpg","tools/covers/xyz2cad.webp"],"600x1298":["gisp/ar-check.webp","gisp/ar-exam-2027.webp","gisp/ar-home.webp","gisp/ar-lesson.webp","gisp/ar-path.webp","gisp/ar-practice.webp","gisp/ar-tool.webp","gisp/ar-train.webp","gisp/ar-visual.webp","gisp/en-check.webp","gisp/en-exam-2027.webp","gisp/en-home.webp","gisp/en-lesson.webp","gisp/en-path.webp","gisp/en-practice.webp","gisp/en-tool.webp","gisp/en-train.webp","gisp/en-visual.webp"],"1600x1000":["gisp/ar-desk-home.webp","gisp/ar-desk-lesson.webp","gisp/en-desk-home.webp","gisp/en-desk-lesson.webp"],"540x1168":["gisp/guide/ar/check.jpg","gisp/guide/ar/check.webp","gisp/guide/ar/exam-2027.jpg","gisp/guide/ar/exam-2027.webp","gisp/guide/ar/home.jpg","gisp/guide/ar/home.webp","gisp/guide/ar/lesson.jpg","gisp/guide/ar/lesson.webp","gisp/guide/ar/path.jpg","gisp/guide/ar/path.webp","gisp/guide/ar/practice.jpg","gisp/guide/ar/practice.webp","gisp/guide/ar/tool.jpg","gisp/guide/ar/tool.webp","gisp/guide/ar/train.jpg","gisp/guide/ar/train.webp","gisp/guide/ar/visual.jpg","gisp/guide/ar/visual.webp","gisp/guide/en/check.jpg","gisp/guide/en/check.webp","gisp/guide/en/exam-2027.jpg","gisp/guide/en/exam-2027.webp","gisp/guide/en/home.jpg","gisp/guide/en/home.webp","gisp/guide/en/lesson.jpg","gisp/guide/en/lesson.webp","gisp/guide/en/path.jpg","gisp/guide/en/path.webp","gisp/guide/en/practice.jpg","gisp/guide/en/practice.webp","gisp/guide/en/tool.jpg","gisp/guide/en/tool.webp","gisp/guide/en/train.jpg","gisp/guide/en/train.webp","gisp/guide/en/visual.jpg","gisp/guide/en/visual.webp"],"1600x856":["pmp/guide/ar/01-home.webp","pmp/guide/ar/02-projects.webp","pmp/guide/ar/03-study.webp","pmp/guide/ar/04-flashcards.webp","pmp/guide/ar/05-practice.webp","pmp/guide/ar/06-focus.webp","pmp/guide/ar/07-final-exam.webp","pmp/guide/ar/08-tools.webp","pmp/guide/ar/09-templates.webp","pmp/guide/ar/10-ai-assistant.webp","pmp/guide/ar/11-resources.webp","pmp/guide/en/01-home.webp","pmp/guide/en/02-projects.webp","pmp/guide/en/03-study.webp","pmp/guide/en/04-flashcards.webp","pmp/guide/en/05-practice.webp","pmp/guide/en/06-focus.webp","pmp/guide/en/07-final-exam.webp","pmp/guide/en/08-tools.webp","pmp/guide/en/09-templates.webp","pmp/guide/en/10-ai-assistant.webp","pmp/guide/en/11-resources.webp"],"1280x800":["pmp/img/analysis-ar.jpg","pmp/img/analysis-ar.webp","pmp/img/analysis-en.jpg","pmp/img/analysis-en.webp","pmp/img/exam-ar.jpg","pmp/img/exam-ar.webp","pmp/img/exam-en.jpg","pmp/img/exam-en.webp","pmp/img/home-ar.jpg","pmp/img/home-ar.webp","pmp/img/home-en.jpg","pmp/img/home-en.webp","pmp/img/project-ar.jpg","pmp/img/project-ar.webp","pmp/img/project-en.jpg","pmp/img/project-en.webp"],"1280x720":["pmp/vid/tour-ar.webp","pmp/vid/tour-de.webp","pmp/vid/tour-en.webp","pmp/vid/tour-es.webp","pmp/vid/tour-fr.webp","pmp/vid/tour-tr.webp"],"1320x780":["tools/shots/arearon-1.jpg","tools/shots/autodim-1.jpg","tools/shots/dgrid-1.jpg","tools/shots/ecoor-1.jpg","tools/shots/poa-1.jpg","tools/shots/tppts-1.jpg"],"1160x721":["tools/shots/geoconvert-1.jpg"],"1160x1236":["tools/shots/geoformats-1.jpg"],"1160x600":["tools/shots/xyz2cad-1.jpg"],"1160x1335":["tools/shots/xyz2cad-2.jpg"],"960x540":["tools/vid/geoconvert-ar.webp","tools/vid/geoconvert-en.webp","tools/vid/geoformats-ar.webp","tools/vid/geoformats-en.webp","tools/vid/survey-en.webp","tools/vid/xyz2cad-ar.webp","tools/vid/xyz2cad-en.webp"]};/*/IMG_DIMS*/
const DIM={};for(const k in IMG_DIMS){const [w,h]=k.split('x');IMG_DIMS[k].forEach(p=>DIM[p]=[w,h])}
function sizeImgs(n){if(n.nodeType!==1)return;const list=n.tagName==='IMG'?[n]:n.getElementsByTagName?n.getElementsByTagName('img'):[];
 for(const im of list){if(im.hasAttribute('width'))continue;const m=/assets\/([^?#]+)/.exec(im.getAttribute('src')||'');const d=m&&DIM[m[1]];if(d){im.setAttribute('width',d[0]);im.setAttribute('height',d[1]);im.setAttribute('data-sized','')}}}
new MutationObserver(ms=>{for(const m of ms)m.addedNodes.forEach(sizeImgs)}).observe(html,{childList:true,subtree:true});
document.addEventListener('DOMContentLoaded',()=>sizeImgs(document.body));

/* The assistant (assistant.js with its knowledge file kb.js and search library) is listed in
   the pages as <script type="text/x-late" data-src=…> and loaded only when the visitor taps the
   chat bubble or an "ask the assistant" button (or opens a link ending in #assistant). Until
   then a light copy of the bubble stands in its place. */
let late=0;
function loadLate(then){
 if(late){if(then){if(late.done)setTimeout(then,60);else late.push(then)}return}
 const list=[...document.querySelectorAll('script[type="text/x-late"][data-src]')];
 late=then?[then]:[];if(!list.length)return;
 list.forEach((t,i)=>{const s=document.createElement('script');s.src=t.getAttribute('data-src');s.async=false;
  if(i===list.length-1)s.onload=()=>{const q=late;late=[];late.done=1;
   q.forEach(f=>setTimeout(f,60))};document.body.appendChild(s)});
}
const openAssistant=b=>()=>{if(window.TPAssistant)TPAssistant.open();else if(b&&b.isConnected)b.click()};
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-open-assistant]');
 if(b)try{localStorage.setItem('tp-hint-off','1')}catch{}
 if(b&&!window.TPAssistant&&!(late&&late.done)){e.preventDefault();e.stopImmediatePropagation();b.setAttribute('aria-busy','true');loadLate(openAssistant(b))}},true);
const FAB={ar:'افتح المساعد',en:'Open assistant',ur:'اسسٹنٹ کھولیں',tr:'Asistanı aç',fr:'Ouvrir l’assistant',de:'Assistent öffnen',es:'Abrir asistente'};
function stubFab(){
 if(!document.querySelector('script[type="text/x-late"][data-src*="assistant.js"]')||document.getElementById('tp-fab'))return;
 const f=document.createElement('button');f.id='tp-fab';f.type='button';f.className='tp-fab';f.dataset.openAssistant='1';f.setAttribute('aria-label',FAB[urlLang]||FAB.en);f.title=FAB[urlLang]||FAB.en;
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
  const lang=(typeof currentLang!=='undefined'&&HINT[currentLang])?currentLang:(HINT[urlLang]?urlLang:'en');const t=HINT[lang];const h=document.createElement('div');h.className='tp-hint';h.lang=lang;h.dir=lang==='ar'||lang==='ur'?'rtl':'ltr';h.setAttribute('role','status');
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
/* the light bubble follows a language change made on the page (the real one does it in assistant.js) */
new MutationObserver(()=>{const f=document.getElementById('tp-fab'),l=html.lang;if(f&&f.dataset.openAssistant&&FAB[l]){f.setAttribute('aria-label',FAB[l]);f.title=FAB[l]}}).observe(html,{attributes:true,attributeFilter:['lang']});
const startFab=()=>{stubFab();hint()};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',startFab);else startFab();
if(location.hash==='#assistant')loadLate(openAssistant(null));

/* Runs before site.js's own start-up (this listener is added first), so the page starts
   in the language of its address. */
document.addEventListener('DOMContentLoaded',()=>{
 if(typeof LANGS==='undefined'||typeof setLanguage!=='function'||!alt(urlLang==='ar'?'en':'ar'))return;
 window.fillLanguageSelect=function(){
  const select=document.getElementById('language');if(!select)return;
  select.innerHTML=LANGS.map(([code,name])=>`<option value="${code}">${name}</option>`).join('');
  const initial=urlLang;
  select.value=initial;
  select.addEventListener('change',()=>{const v=select.value;if(PAIR.includes(v)&&v!==urlLang){set(KEY,v);if(go(v))return}setLanguage(v)});
  setLanguage(initial,false);
  bar();
 };
});
})();
