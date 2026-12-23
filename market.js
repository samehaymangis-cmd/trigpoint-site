/* market.js — market-specific touch. Priority: Egypt, Saudi Arabia, USA; then the Gulf.
   Adds an "Exam at a glance" card on each app page (official body, format, where to test)
   and a short market ribbon on the home page. Country comes from geo.js (geoCountry()). */
const MK_PRI=['EG','SA','US','AE','QA','KW','BH'];
const GLANCE={
 'waypoint107':{
  US:{en:{body:'FAA · Part 107 Remote Pilot Certificate',rows:[['Test','Unmanned Aircraft General – Small (UAG)'],['Questions','60 scored multiple-choice (+ 5 unscored)'],['Time','2 hours'],['Passing score','70% (42 of 60)'],['Where','FAA-approved PSI testing centers · about $175'],['After you pass','Free FAA online recurrent training every 24 months']],note:'Questions use feet, statute miles and U.S. sectional charts — exactly what you practice in the app.'},
      ar:{body:'FAA · شهادة الطيار عن بُعد Part 107',rows:[['الاختبار','Unmanned Aircraft General – Small (UAG)'],['الأسئلة','60 سؤال اختيار من متعدد محسوب (+ 5 أسئلة تجريبية غير محسوبة)'],['المدة','ساعتان'],['النجاح','70% (42 من 60)'],['المكان','مراكز PSI المعتمدة من FAA · حوالي 175 دولارًا'],['بعد النجاح','تدريب FAA مجاني أونلاين كل 24 شهرًا']],note:'الأسئلة بالقدم والميل وخرائط الطيران الأمريكية — نفس ما تتدرب عليه في التطبيق.'}},
  SA:{ar:{body:'الهيئة العامة للطيران المدني GACA · شهادة الطيار عن بُعد (RPC)',rows:[['اللائحة','GACAR Part 107'],['المراحل','اختبار نظري للمعرفة + اختبار طيران عملي'],['التطبيق يجهّزك لـ','الاختبار النظري: اللوائح، المجال الجوي، الأرصاد، الأداء والسلامة']],note:'تأكد من آخر متطلبات التسجيل والرسوم من منصة GACA الرسمية قبل الحجز.'},
      en:{body:'GACA · Remote Pilot Certificate (RPC)',rows:[['Regulation','GACAR Part 107'],['Steps','Theoretical knowledge exam + practical flight test'],['The app prepares you for','The theory exam: rules, airspace, weather, performance and safety']],note:'Check GACA’s official portal for the latest registration steps and fees before booking.'}},
  EG:{ar:{body:'سلطة الطيران المدني المصري ECAA',rows:[['التطبيق يجهّزك لـ','الجزء النظري: القوانين، المجال الجوي، الأرصاد، الأداء والسلامة'],['شرح','بالعربي لكل سؤال، والأسئلة بالإنجليزي زي الاختبار']],note:'تصاريح الطيران في مصر بتحتاج موافقات رسمية؛ راجع آخر الإجراءات من الجهات المختصة قبل ما تبدأ.'},
      en:{body:'Egyptian Civil Aviation Authority (ECAA)',rows:[['The app prepares you for','The theory part: rules, airspace, weather, performance and safety'],['Explanations','Arabic explanations for every question; questions in English as on the test']],note:'Drone flights in Egypt need official approvals; check the latest procedure with the authorities before you start.'}}},
 'benchmark-gisp':{
  ALL:{en:{body:'GISCI · Geospatial Core Technical Knowledge Exam®',rows:[['Questions','100 scored + unscored pretest items'],['Time','4 hours'],['Where','Pearson VUE test centers worldwide · windows every June and December'],['Fee','$250 per attempt, same in every country'],['Pass mark','Scaled score of 73; results are pass/fail'],['Also required','GISP portfolio review']],note:'Software-agnostic and built on a four-year experience level — the app follows the same knowledge categories.'},
       ar:{body:'GISCI · اختبار المعرفة التقنية الجيومكانية الأساسية',rows:[['الأسئلة','100 سؤال محسوب + أسئلة تجريبية غير محسوبة'],['المدة','4 ساعات'],['المكان','مراكز Pearson VUE حول العالم · نافذتان كل سنة: يونيو وديسمبر'],['الرسوم','250 دولارًا للمحاولة، موحّدة لكل الدول'],['درجة النجاح','73 (درجة موزونة)، والنتيجة ناجح أو راسب فقط'],['مطلوب أيضًا','مراجعة ملف الخبرة (Portfolio)']],note:'الاختبار لا يرتبط ببرنامج معيّن ومبني على مستوى خبرة 4 سنوات — والتطبيق يتبع نفس محاور المعرفة.'}},
  US:{en:{extra:'Test at a Pearson VUE center near you in the U.S.'}},
  SA:{ar:{extra:'قبل الدفع: تأكد مع GISCI من توفر مركز Pearson VUE في مدينتك بالمملكة.'}},
  EG:{ar:{extra:'قبل ما تدفع: اتأكد مع GISCI إن فيه مركز Pearson VUE متاح في مصر في النافذة اللي عايزها.'}}},
 'baseline-pmp':{
  ALL:{en:{body:'PMI · PMP® exam (updated 9 July 2026)',rows:[['Questions','180 (170 scored + 10 unscored)'],['Time','240 minutes, two 10-minute breaks'],['Domains','People 33% · Process 41% · Business Environment 26%'],['Approach','About 40% predictive, 60% agile and hybrid'],['Outline','26 tasks in the new Exam Content Outline']],note:'Built for the current outline: 26 lessons, one for each task.'},
       ar:{body:'PMI · اختبار PMP (المحدَّث في 9 يوليو 2026)',rows:[['الأسئلة','180 (170 محسوبة + 10 غير محسوبة)'],['المدة','240 دقيقة مع استراحتين 10 دقائق'],['المجالات','الأفراد 33% · العمليات 41% · بيئة الأعمال 26%'],['المنهجيات','حوالي 40% تنبؤية و60% أجايل وهجين'],['المخطط','26 مهمة في مخطط الامتحان الجديد']],note:'مبني على المخطط الحالي: 26 درسًا، درس لكل مهمة.'}},
  US:{en:{extra:'Take it at a Pearson VUE center or online-proctored from home.'}},
  SA:{ar:{extra:'متاح في مراكز Pearson VUE بالمملكة أو أونلاين من البيت بمراقبة عن بُعد.'}},
  EG:{ar:{extra:'متاح في مراكز Pearson VUE في مصر أو أونلاين من البيت بمراقبة عن بُعد.'}}}};
const MK_UI={ar:{k:'الاختبار في سطور',src:'المصدر: الجهة الرسمية — راجع موقعها للتحديثات'},en:{k:'Exam at a glance',src:'Source: the official body — check its site for updates'}};
const MK_RIB={
 US:{en:'Built for U.S. test-takers: FAA Part 107 · GISP® · PMP® — free download, no sign-up, no credit card.',ar:'من أمريكا؟ تطبيقاتنا مبنية على اختبارات FAA Part 107 وGISP® وPMP® — حمّل مجانًا بدون تسجيل.'},
 SA:{ar:'من المملكة؟ رخصة الدرون من GACA وشهادتا GISP® وPMP® — حمّل مجانًا وجرّب بنفسك، بالتوفيق.',en:'In Saudi Arabia? GACA drone license, GISP® and PMP® prep — free download, try it yourself.'},
 EG:{ar:'من مصر؟ حمّل ببلاش وجرّب بنفسك — رخصة الدرون وGISP® وPMP®، وكلها بتشتغل من غير نت.',en:'In Egypt? Drone license, GISP® and PMP® prep — free download, works offline.'},
 GULF:{ar:'من {c}؟ رخصة الدرون من {a} وشهادتا GISP® وPMP® — حمّل مجانًا وجرّب بنفسك.',en:'In {c}? {a} drone license, GISP® and PMP® prep — free download.'}};
const MK_LEGAL={ar:'PMP® وPMI® علامتان مسجلتان لمعهد إدارة المشاريع (Project Management Institute, Inc.). GISP® وGISCI علامتان لـ GIS Certification Institute. Trigpoint Studio جهة مستقلة وغير تابعة أو معتمدة من PMI أو GISCI أو FAA أو GACA أو ECAA أو أي جهة طيران مدني.',
 en:'PMP® and PMI® are registered marks of the Project Management Institute, Inc. GISP® is a registered mark of the GIS Certification Institute (GISCI). Trigpoint Studio is independent and is not affiliated with or endorsed by PMI, GISCI, the FAA, GACA, ECAA or any civil aviation authority.'};
function mkL(){return currentLang}
function mkF(){return['ar','ur'].includes(currentLang)?'ar':'en'}
function mkCountry(){try{return typeof geoCountry==='function'?geoCountry():null}catch{return null}}
function glanceFor(appId,cc){const G=GLANCE[appId];if(!G)return null;const L=mkL();
 if(appId==='waypoint107'){const k=cc&&G[cc]?cc:(cc?null:'US');const g=k&&G[k];if(!g)return null;return g[L]||g[mkF()]||g.en||g.ar}
 const base=G.ALL[L]||G.ALL[mkF()]||G.ALL.en;const ex=cc&&G[cc]&&(G[cc][L]||G[cc][mkF()]||null);return Object.assign({},base,ex?{extra:ex.extra}:{})}
function glanceHTML(g){const U=MK_UI[mkL()]||MK_UI[mkF()];return`<section class="glance shell"><div class="glance-card"><h2 class="section-kicker">${U.k}</h2><h3>${g.body}</h3><dl>${g.rows.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>${g.extra?`<p class="glance-extra">📍 ${g.extra}</p>`:''}${g.note?`<p class="glance-note">${g.note}</p>`:''}<small>${U.src}</small></div></section>`}
function applyMarket(){
 const cc=mkCountry();const L=mkL();
 // product page
 const app=typeof appFromPage==='function'?appFromPage():null;const main=document.getElementById('product-content');
 document.querySelectorAll('.glance').forEach(x=>x.remove());
 if(app&&main){const g=glanceFor(app.id,cc);const hero=main.querySelector('.product-page-hero');if(g&&hero){const ts=main.querySelector('.trust-strip');(ts||hero).insertAdjacentHTML('afterend',glanceHTML(g))}}
 // home ribbon
 document.getElementById('mk-ribbon')?.remove();
 if(false){/* locale.js already shows a per-region bar at the top; no second ribbon */let t=MK_RIB[cc]?(MK_RIB[cc][L]||MK_RIB[cc].en):(MK_RIB.GULF[L]||MK_RIB.GULF.en);
  if(!MK_RIB[cc]&&typeof gName==='function')t=t.replace('{c}',gName(cc,1)).replace('{a}',(typeof GEO_AUTH!=='undefined'?GEO_AUTH[cc]:''));
  const hero=document.querySelector('.hero');if(hero)hero.insertAdjacentHTML('afterend',`<div id="mk-ribbon" class="mk-ribbon shell"><span>${t}</span></div>`)}
 // legal line (all pages, all markets)
 let foot=document.querySelector('footer')||document.querySelector('.mk-legal-wrap');if(!foot){foot=document.createElement('div');foot.className='mk-legal-wrap';document.body.appendChild(foot)}if(foot){let l=foot.querySelector('.mk-legal');if(!l){l=document.createElement('p');l.className='mk-legal';foot.appendChild(l)}l.textContent=MK_LEGAL[L]||MK_LEGAL[mkF()]}
}
(function(){
 const _sl=setLanguage;setLanguage=function(l,s=true){_sl(l,s);applyMarket()};
 if(typeof renderProduct==='function'){const _rp=renderProduct;renderProduct=function(){_rp();applyMarket()}}
 if(typeof applyGeo==='function'){const _ag=applyGeo;applyGeo=function(){_ag();applyMarket()}}
 window.addEventListener('load',()=>setTimeout(applyMarket,80));
})();
