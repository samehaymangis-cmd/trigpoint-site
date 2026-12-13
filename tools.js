/* tools.js — free AutoCAD / GIS tools: data, cards, download pop-up with app promotion, tools page. */
window.FREE_TOOLS = [
 {id:'legend',own:true,featured:true,cat:'lisp',app:'benchmark-gisp',zip:'Trigpoint-LEGEND-Map-Legend.zip',size:'43 KB',cmds:['LEGEND','EXPORTLAYERS','SOSA_CHART'],compat:'AutoCAD 2007+ · LT 2024+',
  ar:['مفتاح الخريطة التلقائي (LEGEND)','ينشئ مفتاح خريطة ثنائي اللغة عربي/إنجليزي من طبقات الرسم في ثوانٍ، مع لوحة فحص للجودة وترجمة تلقائية وتصدير الطبقات إلى CSV.'],
  en:['Automatic map legend (LEGEND)','Builds a bilingual Arabic/English map legend from your drawing layers in seconds, with a QA panel, auto translation and layer export to CSV.']},
 {id:'kml',own:true,featured:true,cat:'gis',app:'benchmark-gisp',zip:'Trigpoint-KML-DWG-for-AutoCAD-LT.zip',size:'24 KB',cmds:['ILT','KML2DWG','DWG2KML'],compat:'AutoCAD LT 2024+ · AutoCAD',
  ar:['KML ↔ DWG وShapefile','استيراد ملفات Google Earth للأوتوكاد وتصدير الرسم إلى KML وShapefile، بواجهة عربية، ويدعم UTM وأحزمة مصر 1907 (الأحمر والبنفسجي والأزرق). يعمل حتى على AutoCAD LT.'],
  en:['KML ↔ DWG and Shapefile','Import Google Earth KML into AutoCAD and export drawings to KML and Shapefile, with an Arabic dialog. Supports UTM and the Egypt 1907 belts. Works even on AutoCAD LT.']},
 {id:'sosa',own:true,featured:true,credit:'م. تامر الشوادفي · Eng. Tamer Elshawadfy',cat:'lisp',app:'benchmark-gisp',zip:'Trigpoint-SOSA-Arabic-Text.zip',size:'47 KB',cmds:['SOSA','SOSAFIX','SOSASEND'],compat:'AutoCAD',
  ar:['الكتابة بخط SOSA بسهولة','اكتب بالعربي عادي وتظهر الكتابة بخط SOSA.SHX الأصلي متصلة صحيحًا، ويقرؤها أي جهاز عليه الخط. الخط مرفق.'],
  en:['Arabic SOSA text, the easy way','Type Arabic normally and get the original SOSA.SHX font, correctly joined and readable anywhere the font exists. Font included.']},
 {id:'geokml',own:true,credit:'م. تامر الشوادفي · Eng. Tamer Elshawadfy',cat:'gis',app:'benchmark-gisp',zip:'Trigpoint-GeoKML-Export.zip',size:'4 KB',cmds:['GEOKML'],compat:'AutoCAD',
  ar:['تصدير سريع إلى Google Earth','حدّد النقاط والخطوط والمضلعات (UTM) فتُفتح مباشرة في Google Earth كملف KML.'],
  en:['Quick export to Google Earth','Select points, lines and polygons (UTM) and open them straight in Google Earth as KML.']},
 {id:'excel2cad',own:true,featured:true,cat:'excel',app:'waypoint107',zip:'Trigpoint-Excel-to-AutoCAD-Points.zip',size:'601 KB',cmds:['Excel'],compat:'Excel 2010+',
  ar:['من الإكسل إلى الأوتوكاد','الصق نقاطك (رقم، شرقي، شمالي، منسوب، وصف) واختر أمر الرسم، فيجهّز لك أوامر جاهزة تلصقها في الأوتوكاد لرسم النقاط وكتابة أرقامها ومناسيبها.'],
  en:['Excel to AutoCAD points','Paste your points (ID, E, N, Z, description), pick the drawing command, and paste the ready commands into AutoCAD to draw and label them.']},
 {id:'coordconv',cat:'excel',app:'waypoint107',zip:'Coordinate-Converter-Excel.zip',size:'247 KB',cmds:['Excel'],compat:'Excel',
  ar:['محوّل الإحداثيات','تحويل جماعي UTM ↔ درجات عشرية، ودرجات/دقائق/ثواني ↔ عشرية على WGS84، لآلاف النقاط مرة واحدة.'],
  en:['Coordinate converter','Batch UTM ↔ decimal degrees and DMS ↔ decimal degrees on WGS84, thousands of points at once.']},
 {id:'dwgkmlvlx',cat:'gis',app:'benchmark-gisp',zip:'DWG-KML-VLX.zip',size:'180 KB',cmds:['APPLOAD'],compat:'AutoCAD',credit:'—',
  ar:['DWG ↔ KML (نسخة VLX)','أداة متداولة ومجرّبة لتحويل الرسم من الأوتوكاد إلى Google Earth والعكس. حمّلها بـ APPLOAD وتابع سطر الأوامر. للأوتوكاد الكامل.'],
  en:['DWG ↔ KML (VLX edition)','A widely used tool to convert AutoCAD drawings to Google Earth KML and back. Load it with APPLOAD and follow the command line. Full AutoCAD.']},
 {id:'ecoor',cat:'lisp',app:'waypoint107',zip:'ECoor-Extract-Coordinates.zip',size:'8 KB',cmds:['COOR','COORN','COORNP','COORT'],compat:'AutoCAD',credit:'Vladimir Azarko (VVA) · CADTutor',
  ar:['استخراج الإحداثيات (ECoor)','صدّر إحداثيات النقاط والبولي لاين إلى Excel أو ملف نصي، مع ترقيم النقاط على الرسم.'],
  en:['Extract coordinates (ECoor)','Export point and polyline coordinates to Excel or a text file, numbering the points on the drawing.']},
 {id:'poa',cat:'lisp',app:'baseline-pmp',zip:'POA1-Coordinates-Table.zip',size:'2 KB',cmds:['POA1'],compat:'AutoCAD',
  ar:['جدول إحداثيات الحدود','ارسم الضلع بين نقطتين واكتب إحداثياتهما على الرسم وفي جدول مرقّم.'],
  en:['Boundary coordinate table','Draw the side between two points, label their coordinates and build a numbered table.']},
 {id:'arearon',cat:'lisp',app:'baseline-pmp',zip:'AreaRon-Polyline-Areas.zip',size:'3 KB',cmds:['AREARON'],compat:'AutoCAD',credit:'Ronald Maneja · Cadalyst',
  ar:['كتابة المساحات تلقائيًا','يكتب مساحة كل قطعة (بولي لاين مغلق) داخلها على طبقة مستقلة، لعدد كبير من القطع مرة واحدة.'],
  en:['Write areas automatically','Writes the area of every closed polyline inside it, on its own layer, for many plots at once.']},
 {id:'autodim',cat:'lisp',app:'baseline-pmp',zip:'Auto-Dim-Polylines.zip',size:'3 KB',cmds:['AD'],compat:'AutoCAD',credit:'Stefan M. · KimProjects',
  ar:['أبعاد الأضلاع تلقائيًا','أبعاد لكل أضلاع البولي لاين من رأس إلى رأس، مع أطوال الأقواس.'],
  en:['Automatic side dimensions','Dimensions every polyline side vertex to vertex, including arc lengths.']},
 {id:'dgrid',cat:'lisp',app:'waypoint107',zip:'DrawGrid-Survey-Grid.zip',size:'3 KB',cmds:['DGRID'],compat:'AutoCAD',credit:'SurveyDrawing.net',
  ar:['شبكة الإحداثيات (Grid)','ارسم شبكة إحداثيات بالفترة التي تختارها مع كتابة القيم على الأطراف للوحات المساحية.'],
  en:['Coordinate grid','Draw a coordinate grid at your interval with edge labels for survey sheets.']}
];

if(typeof APPS!=='undefined')APPS.forEach(a=>{a.icon='assets/icons/'+a.id+'.png'});
/* ============ UI text ============ */
const TOOLS_UI = {
 ar:{pageKicker:'أدوات مجانية',pageTitle:'أدوات مجانية <em>للمساحين ومهندسي GIS.</em>',pageLead:'ليسبات وملفات Excel من تطويرنا، ومعها مختارات احترافية مجانية لبرامج عالمية في المساحة وGNSS والدرون والليزر سكانر وإدارة المشاريع. كل أداة مشروحة بالعربي، بدون تسجيل.',st1:'أداة من تطويرنا',st2:'مختارات احترافية',st3:'بدون تسجيل',all:'الكل',lisp:'ليسبات أوتوكاد',excel:'Excel',gis:'GIS وKML',gnss:'GNSS',drone:'الدرون',pm:'إدارة المشاريع',cad:'أوتوكاد',ownH:'أدوات Trigpoint',ownP:'ليسبات وملفات نستخدمها في شغلنا اليومي، تحمّلها مباشرة من هنا.',extH:'مختارات احترافية مجانية',extP:'برامج مجانية لجهات عالمية، شرحناها بالعربي. التحميل دائمًا من الموقع الرسمي لصاحبها.',commH:'من مجتمع الأوتوكاد',commP:'أدوات نشرها أصحابها مجانًا، نعيد مشاركتها كما هي مع الإبقاء على أسمائهم.',dl:'تحميل مجاني',official:'من الموقع الرسمي',details:'التفاصيل',cmd:'الأوامر',by:'المطوّر',lic:'الرخصة',plat:'يعمل على',howH:'كيف تشغّل الليسب؟',how:['اكتب الأمر APPLOAD في الأوتوكاد.','اختر ملف .lsp ثم اضغط Load.','ليتحمّل تلقائيًا: Contents (Startup Suite) ← Add.','اكتب اسم الأمر في سطر الأوامر.'],thanks:'بدأ التحميل. شكرًا لك!',thanksExt:'فتحنا لك الموقع الرسمي في صفحة جديدة.',thanksSub:'لو لم يبدأ خلال ثوانٍ:',retry:'اضغط هنا',promoK:'من Trigpoint Studio · تحميل مجاني',more:'تطبيقات أخرى مجانية',close:'إغلاق',share:'شارك الأداة مع زميل',appsH:'من نفس المطوّر: <em>تطبيقات مجانية.</em>',appsP:'لو الأدوات وفّرت عليك وقتًا، جرّب تطبيقاتنا للشهادات المهنية. مجانية للتحميل وتعمل دون إنترنت.',view:'التفاصيل',disclaimer:'الأدوات مقدّمة كما هي دون ضمان. احفظ نسخة من الرسم قبل الاستخدام.',back:'كل الأدوات',problem:'المشكلة',solution:'ماذا تقدم الأداة',steps:'طريقة الاستخدام',faq:'أسئلة شائعة',partOf:'خطوتك التالية',related:'اللي حمّلوا الأداة دي حمّلوا كمان',free:'مجاني',ourTool:'من تطويرنا',extTool:'أداة خارجية',credit:'الحقوق لصاحبها',ask:'اسأل المساعد',barTry:'جرّب مجانًا',barFree:'تحميل مجاني · بدون تسجيل'},
 en:{pageKicker:'Free tools',pageTitle:'Free tools <em>for surveyors and GIS engineers.</em>',pageLead:'LISP routines and Excel files we built, plus curated free professional software for surveying, GNSS, drones, laser scanning and project management. Every tool explained, no sign-up.',st1:'tools we built',st2:'curated picks',st3:'no sign-up',all:'All',lisp:'AutoCAD LISP',excel:'Excel',gis:'GIS & KML',gnss:'GNSS',drone:'Drones',pm:'Projects',cad:'AutoCAD',ownH:'Trigpoint tools',ownP:'LISP routines and files we use every day, downloaded directly from here.',extH:'Curated free professional software',extP:'Free software from trusted makers, explained. Always downloaded from the official site.',commH:'From the AutoCAD community',commP:'Tools their authors shared for free; we re-share them unchanged, keeping their names.',dl:'Free download',official:'Official site',details:'Details',cmd:'Commands',by:'Made by',lic:'Licence',plat:'Runs on',howH:'How to load a LISP',how:['Type APPLOAD in AutoCAD.','Pick the .lsp file and click Load.','To load it every time: Contents (Startup Suite) → Add.','Type the command name at the command line.'],thanks:'Your download has started. Thank you!',thanksExt:'We opened the official site in a new tab.',thanksSub:'If it doesn’t start in a few seconds:',retry:'click here',promoK:'From Trigpoint Studio · free download',more:'More free apps',close:'Close',share:'Share this tool with a colleague',appsH:'From the same developer: <em>free apps.</em>',appsP:'If these tools saved you time, try our professional-certification apps. Free to download and they work offline.',view:'Details',disclaimer:'Tools are provided as is, without warranty. Save a copy of your drawing first.',back:'All tools',problem:'The problem',solution:'What it gives you',steps:'How to use it',faq:'FAQ',partOf:'Your next step',related:'People who got this also got',free:'Free',ourTool:'Built by us',extTool:'External tool',credit:'All rights to the author',ask:'Ask the assistant',barTry:'Try it free',barFree:'Free download · no sign-up'}
};
const TOOLS_UI_X = {ur:{pageKicker:'مفت ٹولز',dl:'مفت ڈاؤن لوڈ',all:'سب',details:'تفصیل',official:'آفیشل سائٹ',thanks:'ڈاؤن لوڈ شروع ہو گیا۔ شکریہ!',promoK:'Trigpoint Studio · مفت',close:'بند کریں',barTry:'مفت آزمائیں'},tr:{pageKicker:'Ücretsiz araçlar',dl:'Ücretsiz indir',all:'Tümü',details:'Detaylar',official:'Resmî site',thanks:'İndirme başladı. Teşekkürler!',promoK:'Trigpoint Studio · ücretsiz',close:'Kapat',barTry:'Ücretsiz dene'},fr:{pageKicker:'Outils gratuits',dl:'Télécharger',all:'Tous',details:'Détails',official:'Site officiel',thanks:'Le téléchargement a commencé. Merci !',promoK:'Trigpoint Studio · gratuit',close:'Fermer',barTry:'Essayer gratuitement'},de:{pageKicker:'Kostenlose Tools',dl:'Kostenlos laden',all:'Alle',details:'Details',official:'Offizielle Seite',thanks:'Download gestartet. Danke!',promoK:'Trigpoint Studio · gratis',close:'Schließen',barTry:'Gratis testen'},es:{pageKicker:'Herramientas gratis',dl:'Descargar gratis',all:'Todas',details:'Detalles',official:'Sitio oficial',thanks:'La descarga empezó. ¡Gracias!',promoK:'Trigpoint Studio · gratis',close:'Cerrar',barTry:'Pruébala gratis'}};
const isAr = () => ['ar','ur'].includes(typeof currentLang!=='undefined'?currentLang:'ar');
function tt(k){const l=typeof currentLang!=='undefined'?currentLang:'ar';const base=isAr()?TOOLS_UI.ar:TOOLS_UI.en;return (TOOLS_UI_X[l]||{})[k]??(TOOLS_UI[l]||{})[k]??base[k]}
function doc(id){const d=(window.TOOL_DOCS||{})[id]||{};return isAr()?(d.ar||d.en||{}):(d.en||d.ar||{})}
function toolTxt(t){const d=doc(t.id);if(d.t)return [d.t,d.s];return isAr()?t.ar:t.en}
const TOOL_ICON={lisp:'⌘',excel:'▦',gis:'◎',gnss:'⌖',drone:'✈',pm:'▤',cad:'⌘'};
const APP_PROMO={
 'benchmark-gisp':{ar:['بتشتغل في GIS؟ أثبت خبرتك بشهادة GISP','Benchmark GISP: مسار من 54 درسًا وأكثر من 1,250 سؤالًا بشرح عربي، وأدوات تفاعلية للمساقط والداتوم.'],en:['Work in GIS? Prove it with the GISP','Benchmark GISP: 54 lessons, 1,250+ explained questions and interactive tools for projections and datums.']},
 'waypoint107':{ar:['المساحة بالدرون هي خطوتك الجاية','Waypoint 107: استعد لرخصة طيار الدرون في 7 دول بشرح عربي لكل سؤال، ومسار مهني في الفوتوجرامتري.'],en:['Drone surveying is your next step','Waypoint 107: prepare for the drone pilot licence in 7 countries, with every answer explained and a photogrammetry pro track.']},
 'baseline-pmp':{ar:['من مهندس موقع إلى مدير مشروع','Baseline PMP: 1,926 سؤالًا و7 امتحانات كاملة، وأدوات تدير بها مشاريعك فعلًا.'],en:['From site engineer to project manager','Baseline PMP: 1,926 questions, 7 full mock exams and tools to actually run your projects.']}};
const ALL_TOOLS=()=>[...(window.FREE_TOOLS||[]).map(t=>({...t,kind:'own'})),...(window.EXT_TOOLS||[]).map(t=>({...t,kind:'ext'}))];
const findTool=id=>ALL_TOOLS().find(t=>t.id===id);
const appOf=t=>APPS.find(a=>a.id===t.app);
function toolHref(t){return assetUrl('assets/tools/'+t.zip)}
function toolPage(t){return assetUrl('tools/'+t.id+'.html')}
function cover(t){return assetUrl('assets/tools/covers/'+t.id+'.jpg')}
function count(k){try{window.TPCount&&window.TPCount(k)}catch{}}

/* ============ cards ============ */
function actionBtn(t,small){const cls=`button button-dark ${small?'button-small':''} tool-dl`;
 return t.kind==='ext'?`<a class="${cls}" href="${t.url}" target="_blank" rel="noopener" data-ext="${t.id}">↗ ${tt('official')}</a>`:`<a class="${cls}" href="${toolHref(t)}" download data-tool="${t.id}">↓ ${tt('dl')}</a>`}
function toolCardHTML(t,compact){t=t.kind?t:{...t,kind:'own'};const [h,d]=toolTxt(t);const a=appOf(t);
 return `<article class="tool-card${t.kind==='ext'?' is-ext':''}" data-cat="${t.cat}"><a class="tool-cover" href="${toolPage(t)}"><img loading="lazy" src="${cover(t)}" alt="${h}"></a><div class="tool-top"><span class="tool-ico tool-${t.cat}">${TOOL_ICON[t.cat]||'◎'}</span><span class="tool-cat">${tt(t.cat)}</span>${t.own?'<span class="tool-own">Trigpoint</span>':''}${t.kind==='ext'?`<span class="tool-lic">${t.license}</span>`:''}</div><h3><a href="${toolPage(t)}">${h}</a></h3><p>${d}</p>${compact?'':(t.kind==='ext'?`<div class="tool-meta"><span>${tt('by')}: ${t.maker}</span><span dir="ltr">${t.platform}</span></div>`:`<div class="tool-meta"><span dir="ltr">${t.compat}</span><span>ZIP · ${t.size}</span>${t.credit&&t.credit!=='—'?`<span>${tt('by')}: ${t.credit}</span>`:''}</div>`)}${a?`<a class="tool-app" href="${assetUrl(a.slug)}"><img src="${assetUrl(a.icon||a.image)}" alt="">${a.name}</a>`:''}<div class="tool-acts">${actionBtn(t,true)}<a class="text-link" href="${toolPage(t)}">${tt('details')} <span>↗</span></a></div></article>`}

/* ============ pop-up after a download / official link ============ */
function toolModal(t,ext){const app=appOf(t);if(!app)return;const P=APP_PROMO[app.id][isAr()?'ar':'en'];const others=APPS.filter(a=>a.id!==app.id);
 let m=document.getElementById('tool-modal');if(!m){m=document.createElement('div');m.id='tool-modal';m.className='tool-modal';document.body.appendChild(m)}
 m.innerHTML=`<div class="tm-back" data-tm-close></div><div class="tm-box" role="dialog" aria-modal="true"><button type="button" class="tm-x" data-tm-close aria-label="${tt('close')}">×</button><div class="tm-ok"><span>✓</span><div><b>${ext?tt('thanksExt'):tt('thanks')}</b>${ext?'':`<small>${tt('thanksSub')} <a href="${toolHref(t)}" download>${tt('retry')}</a></small>`}</div></div>
 <div class="tm-promo"><img src="${assetUrl(app.image)}" alt="${app.name}"><div><span class="section-kicker">${tt('promoK')}</span><h3>${P[0]}</h3><p>${P[1]}</p><div class="tm-acts"><a class="button button-dark button-small" href="${assetUrl(app.slug)}#download">↓ ${text('dlFree')} · ${app.name}</a><a class="text-link" href="${assetUrl(app.slug)}">${tt('view')} <span>↗</span></a></div></div></div>
 <div class="tm-more"><small>${tt('more')}:</small>${others.map(a=>`<a href="${assetUrl(a.slug)}">${a.name} ↗</a>`).join('')}<a class="tm-share" href="https://wa.me/?text=${encodeURIComponent(toolTxt(t)[0]+' — '+location.origin+'/tools/'+t.id+'.html')}" target="_blank" rel="noopener">${tt('share')} ↗</a></div></div>`;
 m.classList.add('open');document.body.style.overflow='hidden';setTimeout(()=>m.querySelector('.tm-x')?.focus(),50)}
document.addEventListener('click',e=>{
 const d=e.target.closest('[data-tool]');if(d&&d.tagName==='A'){const t=findTool(d.dataset.tool);if(t){count('dl:tool:'+t.id);setTimeout(()=>toolModal(t,false),400)}}
 const x=e.target.closest('[data-ext]');if(x){const t=findTool(x.dataset.ext);if(t){count('out:'+t.id);setTimeout(()=>toolModal(t,true),400)}}
 if(e.target.closest('[data-tm-close]')){document.getElementById('tool-modal')?.classList.remove('open');document.body.style.overflow=''}
 const f=e.target.closest('[data-tfilter]');if(f){document.querySelectorAll('[data-tfilter]').forEach(b=>b.classList.toggle('on',b===f));const c=f.dataset.tfilter;document.querySelectorAll('.tools-page .tool-card').forEach(x=>x.hidden=!(c==='all'||x.dataset.cat===c));document.querySelectorAll('.tools-page .tool-group').forEach(g=>g.hidden=![...g.querySelectorAll('.tool-card')].some(x=>!x.hidden))}
 if(e.target.closest('[data-bar-close]')){document.getElementById('app-bar')?.remove();try{sessionStorage.setItem('tp-bar','off')}catch{}}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.getElementById('tool-modal')?.classList.remove('open');document.body.style.overflow=''}});

/* ============ tools list page ============ */
function appsStripHTML(){return `<section class="detail-section cross-sell"><div class="shell"><div class="section-heading"><div><span class="section-kicker">${tt('promoK')}</span><h2>${tt('appsH')}</h2><p>${tt('appsP')}</p></div></div><div class="mini-grid">${APPS.map(a=>`<article class="mini-card"><a class="mini-img" href="${assetUrl(a.slug)}"><img loading="lazy" src="${assetUrl(a.image)}" alt="${a.name}"></a><div><span class="product-category">${a.name}</span><h3>${appCopy(a,'appHeadline')}</h3><p>${appCopy(a,'appSummary')}</p><div class="mini-foot"><a class="button button-dark button-small" href="${assetUrl(a.slug)}#download">↓ ${text('dlFree')}</a><a class="text-link" href="${assetUrl(a.slug)}">${tt('view')} <span>↗</span></a></div></div></article>`).join('')}</div></div></section>`}
function appInlineHTML(app){const P=APP_PROMO[app.id][isAr()?'ar':'en'];return `<aside class="app-inline"><img src="${assetUrl(app.image)}" alt="${app.name}"><div><span class="section-kicker">${tt('promoK')}</span><h3>${P[0]}</h3><p>${P[1]}</p><a class="button button-lime button-small" href="${assetUrl(app.slug)}#download">↓ ${text('dlFree')} · ${app.name}</a></div></aside>`}
function renderToolsPage(){const main=document.getElementById('tools-content');if(!main)return;const T=ALL_TOOLS();const own=T.filter(t=>t.kind==='own'&&t.own),comm=T.filter(t=>t.kind==='own'&&!t.own),ext=T.filter(t=>t.kind==='ext');
 const cats=['all',...new Set(T.map(t=>t.cat))];
 main.innerHTML=`<section class="tools-hero shell"><div class="tools-hero-copy"><span class="eyebrow"><span class="status-dot"></span>${tt('pageKicker')}</span><h1>${tt('pageTitle')}</h1><p class="hero-lead">${tt('pageLead')}</p><div class="tools-stats"><span><b>${own.length+comm.length}</b>${tt('st1')}</span><span><b>${ext.length}</b>${tt('st2')}</span><span><b>0</b>${tt('st3')}</span></div></div><div class="cad-term" dir="ltr" aria-hidden="true"><div class="cad-bar"><i></i><i></i><i></i><span>AutoCAD — Command line</span></div><pre><span class="c-dim">Command:</span> APPLOAD\n<span class="c-ok">LEGEND.lsp successfully loaded.</span>\n<span class="c-dim">Command:</span> LEGEND\n  ✓ Arabic / English legend created\n<span class="c-dim">Command:</span> ILT\n  KML → DWG · Egypt 1907 / Red Belt\n<span class="c-dim">Command:</span> COORN\n  ✓ Coordinates exported to Excel\n<span class="c-dim">Command:</span> <b class="c-cur">▌</b></pre></div></section>
 <section class="shell tools-page"><div class="tool-filters">${cats.map((c,i)=>`<button type="button" data-tfilter="${c}" class="${i?'':'on'}">${tt(c)}</button>`).join('')}</div>
 <div class="tool-group"><h2 class="tool-h">${tt('ownH')}</h2><p class="tool-note">${tt('ownP')}</p><div class="tool-grid">${own.map(t=>toolCardHTML(t)).join('')}</div></div>
 ${appInlineHTML(APPS.find(a=>a.id==='benchmark-gisp'))}
 <div class="tool-group"><h2 class="tool-h">${tt('extH')}</h2><p class="tool-note">${tt('extP')}</p><div class="tool-grid">${ext.map(t=>toolCardHTML(t)).join('')}</div></div>
 ${appInlineHTML(APPS.find(a=>a.id==='waypoint107'))}
 <div class="tool-group"><h2 class="tool-h">${tt('commH')}</h2><p class="tool-note">${tt('commP')}</p><div class="tool-grid">${comm.map(t=>toolCardHTML(t)).join('')}</div></div>
 <div class="tool-how"><h3>${tt('howH')}</h3><ol>${tt('how').map(x=>`<li>${x}</li>`).join('')}</ol><small>${tt('disclaimer')}</small></div></section>${appsStripHTML()}`;
 document.title=(isAr()?'أدوات مجانية للمساحين ومهندسي GIS':'Free tools for surveyors and GIS engineers')+' | Trigpoint Studio'}

/* ============ single tool page ============ */
function renderToolPage(){const main=document.getElementById('tool-content');if(!main)return;const t=findTool(document.body.dataset.tool);if(!t)return;const d=doc(t.id);const app=appOf(t);
 const rel=ALL_TOOLS().filter(x=>x.id!==t.id).sort((a,b)=>((b.app===t.app)+(b.cat===t.cat)*2)-((a.app===t.app)+(a.cat===t.cat)*2)).slice(0,3);
 const meta=t.kind==='ext'?[[tt('by'),t.maker],[tt('lic'),t.license],[tt('plat'),t.platform]]:[[tt('cmd'),t.cmds.join(' · ')],[tt('plat'),t.compat],['ZIP',t.size]].concat(t.credit&&t.credit!=='—'?[[tt('by'),t.credit]]:[]);
 main.innerHTML=`<section class="tool-hero shell"><nav class="breadcrumbs"><a href="${assetUrl('tools.html')}">${tt('back')}</a><span>›</span><span>${d.t}</span></nav>
 <div class="tool-hero-grid"><div><span class="eyebrow"><span class="status-dot"></span>${tt('free')} · ${t.kind==='ext'?tt('extTool'):(t.own?tt('ourTool'):tt('commH'))}</span><h1>${d.t}</h1><p class="lead">${d.s}</p>
 <dl class="tool-facts">${meta.map(([k,v])=>`<div><dt>${k}</dt><dd dir="auto">${v}</dd></div>`).join('')}</dl>
 <div class="download-actions" id="download">${actionBtn(t)}<button type="button" class="button button-light" data-open-assistant="1">${tt('ask')}</button></div>${t.kind==='ext'?`<p class="tool-credit">${tt('credit')}: ${t.maker} · ${t.license}</p>`:''}</div>
 <div class="tool-hero-media"><img src="${cover(t)}" alt="${d.t}"></div></div></section>
 <section class="detail-section shell tool-body"><div class="tool-main">
  <div class="tool-block"><span class="section-kicker">${tt('problem')}</span><p class="tool-problem">${d.p}</p></div>
  <div class="tool-block"><span class="section-kicker">${tt('solution')}</span><ul class="tool-feats">${d.f.map(x=>`<li>${x}</li>`).join('')}</ul></div>
  ${app?`<div class="tool-hook"><span class="section-kicker">${tt('partOf')}</span><p>${d.h}</p></div>`:''}
  <div class="tool-block"><span class="section-kicker">${tt('steps')}</span><ol class="tool-steps">${d.u.map(x=>`<li>${x}</li>`).join('')}</ol></div>
  <div class="tool-block"><span class="section-kicker">${tt('faq')}</span><div class="faq-list">${d.q.map(([q,a])=>`<details><summary>${q}</summary><p>${a}</p></details>`).join('')}</div></div>
 </div><aside class="tool-side">${app?appInlineHTML(app):''}</aside></section>
 <section class="detail-section shell"><div class="section-heading"><div><span class="section-kicker">${tt('related')}</span></div></div><div class="tool-grid">${app?`<article class="tool-card rel-app"><a class="tool-cover" href="${assetUrl(app.slug)}"><img src="${assetUrl(app.image)}" alt="${app.name}"></a><div class="tool-top"><span class="tool-own">Trigpoint</span><span class="tool-cat">${tt('free')}</span></div><h3><a href="${assetUrl(app.slug)}">${app.name}</a></h3><p>${appCopy(app,'appHeadline')}</p><div class="tool-acts"><a class="button button-dark button-small" href="${assetUrl(app.slug)}#download">↓ ${text('dlFree')}</a></div></article>`:''}${rel.map(x=>toolCardHTML(x,true)).join('')}</div></section>${appsStripHTML()}`;
 document.title=d.t+' | Trigpoint Studio';
 const s=document.createElement('script');s.type='application/ld+json';s.textContent=JSON.stringify({'@context':'https://schema.org','@type':'SoftwareApplication',name:d.t,applicationCategory:'UtilitiesApplication',operatingSystem:t.kind==='ext'?t.platform:'AutoCAD / Windows',offers:{'@type':'Offer',price:'0',priceCurrency:'USD'},publisher:{'@type':'Organization',name:t.kind==='ext'?t.maker:'Trigpoint Studio'}});document.head.appendChild(s)}

/* ============ sticky app bar (phones) ============ */
function barApp(){const pg=document.body.dataset.page;if(pg==='product')return null;if(pg==='tool'){const t=findTool(document.body.dataset.tool);return t&&appOf(t)}
 let r='';try{r=window.REGION?REGION.get():''}catch{}const info=(window.REGION&&REGION.info())||{};
 const id=(['sa','us'].includes(r)||info.gulf)?'waypoint107':info.eu?'baseline-pmp':'benchmark-gisp';return APPS.find(a=>a.id===id)}
function renderBar(){document.getElementById('app-bar')?.remove();try{if(sessionStorage.getItem('tp-bar')==='off')return}catch{}const a=barApp();if(!a)return;
 const b=document.createElement('div');b.id='app-bar';b.className='app-bar';b.innerHTML=`<img src="${assetUrl(a.icon||a.image)}" alt=""><div><b>${a.name}</b><small>${tt('barFree')}</small></div><a class="button button-lime button-small" href="${assetUrl(a.slug)}#download">${tt('barTry')}</a><button type="button" data-bar-close aria-label="${tt('close')}">×</button>`;document.body.appendChild(b)}

document.addEventListener('DOMContentLoaded',()=>{const p=document.body.dataset.page;if(p==='tools')renderToolsPage();if(p==='tool')renderToolPage();setTimeout(renderBar,50)});
if(typeof setLanguage==='function'){const _sl=setLanguage;setLanguage=function(l,s=true){_sl(l,s);const p=document.body.dataset.page;if(p==='tools')renderToolsPage();if(p==='tool')renderToolPage();renderBar()}}
