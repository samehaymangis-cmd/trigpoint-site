/* locale.js — guesses the visitor's region from the browser (time zone + language),
   with no location permission and nothing sent anywhere. The visitor can change it. */
(function(){
'use strict';
const RKEY='tp-region';
const TZ={'Asia/Riyadh':'sa','Africa/Cairo':'eg','Asia/Dubai':'ae','Asia/Kuwait':'kw','Asia/Qatar':'qa','Asia/Bahrain':'bh','Asia/Muscat':'om','Asia/Karachi':'pk','Asia/Amman':'jo','Asia/Baghdad':'iq','Africa/Casablanca':'ma','Africa/Algiers':'dz','Africa/Tunis':'tn','Europe/Istanbul':'tr','Asia/Kolkata':'in','Europe/Berlin':'de','Europe/Vienna':'at','Europe/Zurich':'ch','Europe/Paris':'fr','Europe/Brussels':'be','Europe/Madrid':'es','America/Mexico_City':'mx','America/Bogota':'co','America/Argentina/Buenos_Aires':'ar','Europe/London':'gb','America/Toronto':'ca','America/Vancouver':'ca','Australia/Sydney':'au','Australia/Melbourne':'au'};
const R={
 sa:{f:'🇸🇦',n:{ar:'السعودية',en:'Saudi Arabia',ur:'سعودی عرب',tr:'Suudi Arabistan',fr:'Arabie saoudite',de:'Saudi-Arabien',es:'Arabia Saudí'},cur:'SAR',lic:'sa_license',pay:'pay_sa',dial:'sa'},
 eg:{f:'🇪🇬',n:{ar:'مصر',en:'Egypt',ur:'مصر',tr:'Mısır',fr:'Égypte',de:'Ägypten',es:'Egipto'},cur:'EGP',lic:'eg_license',pay:'pay_eg',dial:'eg'},
 ae:{f:'🇦🇪',n:{ar:'الإمارات',en:'UAE',ur:'امارات',tr:'BAE',fr:'EAU',de:'VAE',es:'EAU'},cur:'AED',gulf:1,dial:'sa'},
 kw:{f:'🇰🇼',n:{ar:'الكويت',en:'Kuwait',ur:'کویت',tr:'Kuveyt',fr:'Koweït',de:'Kuwait',es:'Kuwait'},cur:'KWD',gulf:1,dial:'sa'},
 qa:{f:'🇶🇦',n:{ar:'قطر',en:'Qatar',ur:'قطر',tr:'Katar',fr:'Qatar',de:'Katar',es:'Catar'},cur:'QAR',gulf:1,dial:'sa'},
 bh:{f:'🇧🇭',n:{ar:'البحرين',en:'Bahrain',ur:'بحرین',tr:'Bahreyn',fr:'Bahreïn',de:'Bahrain',es:'Baréin'},cur:'BHD',gulf:1,dial:'sa'},
 om:{f:'🇴🇲',n:{ar:'عُمان',en:'Oman',ur:'عمان',tr:'Umman',fr:'Oman',de:'Oman',es:'Omán'},cur:'OMR',gulf:1,dial:'sa'},
 us:{f:'🇺🇸',n:{ar:'أمريكا',en:'USA',ur:'امریکہ',tr:'ABD',fr:'États-Unis',de:'USA',es:'EE. UU.'},cur:'USD',lic:'wp_part107'},
 pk:{f:'🇵🇰',n:{ar:'باكستان',en:'Pakistan',ur:'پاکستان',tr:'Pakistan',fr:'Pakistan',de:'Pakistan',es:'Pakistán'},cur:'PKR'},
 tr:{f:'🇹🇷',n:{ar:'تركيا',en:'Türkiye',ur:'ترکی',tr:'Türkiye',fr:'Turquie',de:'Türkei',es:'Turquía'},cur:'TRY',eu:'tr'},
 de:{f:'🇩🇪',n:{ar:'ألمانيا',en:'Germany',ur:'جرمنی',tr:'Almanya',fr:'Allemagne',de:'Deutschland',es:'Alemania'},cur:'EUR',eu:'de'},
 at:{f:'🇦🇹',n:{ar:'النمسا',en:'Austria',ur:'آسٹریا',tr:'Avusturya',fr:'Autriche',de:'Österreich',es:'Austria'},cur:'EUR',eu:'de'},
 ch:{f:'🇨🇭',n:{ar:'سويسرا',en:'Switzerland',ur:'سوئٹزرلینڈ',tr:'İsviçre',fr:'Suisse',de:'Schweiz',es:'Suiza'},cur:'CHF',eu:'de'},
 fr:{f:'🇫🇷',n:{ar:'فرنسا',en:'France',ur:'فرانس',tr:'Fransa',fr:'France',de:'Frankreich',es:'Francia'},cur:'EUR',eu:'fr'},
 be:{f:'🇧🇪',n:{ar:'بلجيكا',en:'Belgium',ur:'بیلجیم',tr:'Belçika',fr:'Belgique',de:'Belgien',es:'Bélgica'},cur:'EUR',eu:'fr'},
 es:{f:'🇪🇸',n:{ar:'إسبانيا',en:'Spain',ur:'اسپین',tr:'İspanya',fr:'Espagne',de:'Spanien',es:'España'},cur:'EUR',eu:'es'},
 mx:{f:'🇲🇽',n:{ar:'المكسيك',en:'Mexico',ur:'میکسیکو',tr:'Meksika',fr:'Mexique',de:'Mexiko',es:'México'},cur:'MXN',eu:'es'},
 co:{f:'🇨🇴',n:{ar:'كولومبيا',en:'Colombia',ur:'کولمبیا',tr:'Kolombiya',fr:'Colombie',de:'Kolumbien',es:'Colombia'},cur:'COP',eu:'es'},
 ma:{f:'🇲🇦',n:{ar:'المغرب',en:'Morocco',ur:'مراکش',tr:'Fas',fr:'Maroc',de:'Marokko',es:'Marruecos'},cur:'MAD',mag:1},
 dz:{f:'🇩🇿',n:{ar:'الجزائر',en:'Algeria',ur:'الجزائر',tr:'Cezayir',fr:'Algérie',de:'Algerien',es:'Argelia'},cur:'DZD',mag:1},
 tn:{f:'🇹🇳',n:{ar:'تونس',en:'Tunisia',ur:'تیونس',tr:'Tunus',fr:'Tunisie',de:'Tunesien',es:'Túnez'},cur:'TND',mag:1},
 jo:{f:'🇯🇴',n:{ar:'الأردن',en:'Jordan',ur:'اردن',tr:'Ürdün',fr:'Jordanie',de:'Jordanien',es:'Jordania'},cur:'JOD'},
 iq:{f:'🇮🇶',n:{ar:'العراق',en:'Iraq',ur:'عراق',tr:'Irak',fr:'Irak',de:'Irak',es:'Irak'},cur:'IQD'},
 gb:{f:'🇬🇧',n:{ar:'بريطانيا',en:'United Kingdom',ur:'برطانیہ',tr:'Birleşik Krallık',fr:'Royaume-Uni',de:'Vereinigtes Königreich',es:'Reino Unido'},cur:'GBP'},
 ca:{f:'🇨🇦',n:{ar:'كندا',en:'Canada',ur:'کینیڈا',tr:'Kanada',fr:'Canada',de:'Kanada',es:'Canadá'},cur:'CAD'},
 au:{f:'🇦🇺',n:{ar:'أستراليا',en:'Australia',ur:'آسٹریلیا',tr:'Avustralya',fr:'Australie',de:'Australien',es:'Australia'},cur:'AUD'},
 in:{f:'🇮🇳',n:{ar:'الهند',en:'India',ur:'بھارت',tr:'Hindistan',fr:'Inde',de:'Indien',es:'India'},cur:'INR'},
 other:{f:'🌍',n:{ar:'دولة أخرى',en:'Other country',ur:'دوسرا ملک',tr:'Diğer ülke',fr:'Autre pays',de:'Anderes Land',es:'Otro país'},cur:''}};
const MSG={
 sa:{ar:'جاهز لاختبار الهيئة العامة للطيران المدني (60 سؤالاً · النجاح 75%) · حمّل مجاناً',en:'Ready for the GACA drone exam (60 questions · 75% to pass) · free download',ur:'سعودی GACA امتحان کی مکمل تیاری (60 سوالات · 75%) · مفت ڈاؤن لوڈ'},
 eg:{ar:'أهلاً بك من مصر 👋 التطبيقات مجانية للتحميل · أدوات أوتوكاد بأحزمة مصر مجاناً · دعم مباشر على واتساب',en:'Welcome from Egypt · free app downloads · free AutoCAD tools with Egypt belts',ur:'مصر سے خوش آمدید · مفت ڈاؤن لوڈ'},
 gulf:{ar:'قوانين الدرون لدولتك داخل التطبيق · حمّل مجاناً وجرّب بنفسك',en:'Your country’s drone rules inside the app · download free and try it',ur:'آپ کے ملک کے ڈرون قوانین ایپ میں · مفت ڈاؤن لوڈ'},
 us:{en:'FAA Part 107 ready: 60 scored questions, 70% pass mark · free download',ar:'جاهز لاختبار FAA Part 107 الأمريكي: 60 سؤالاً محسوباً والنجاح 70% · حمّل مجاناً',ur:'FAA Part 107 کی تیاری: 60 سوالات، 70% · مفت ڈاؤن لوڈ'},
 eu_tr:{tr:'Baseline PMP Türkçe · ücretsiz indirin ve deneyin',en:'Baseline PMP is available in Turkish · free download',ar:'Baseline PMP متاح بالتركية · حمّل مجاناً'},
 eu_de:{de:'Baseline PMP auf Deutsch · kostenlos laden und testen',en:'Baseline PMP is available in German · free download',ar:'Baseline PMP متاح بالألمانية · حمّل مجاناً'},
 eu_fr:{fr:'Baseline PMP en français · téléchargement gratuit',en:'Baseline PMP is available in French · free download',ar:'Baseline PMP متاح بالفرنسية · حمّل مجاناً'},
 eu_es:{es:'Baseline PMP en español · descarga gratis',en:'Baseline PMP is available in Spanish · free download',ar:'Baseline PMP متاح بالإسبانية · حمّل مجاناً'},
 mag:{ar:'شرح بالعربية وتطبيق PMP بالفرنسية · حمّل مجاناً',fr:'Explications en arabe et Baseline PMP en français · téléchargement gratuit',en:'Arabic explanations and Baseline PMP in French · free download'},
 generic:{ar:'كل التطبيقات مجانية للتحميل · بدون تسجيل · دعم مباشر على واتساب',en:'All apps are free to download · no sign-up · direct WhatsApp support',ur:'تمام ایپس مفت ڈاؤن لوڈ · رجسٹریشن نہیں · WhatsApp پر مدد',tr:'Tüm uygulamalar ücretsiz indirilebilir · kayıt yok',fr:'Toutes les applis sont gratuites à télécharger · sans inscription',de:'Alle Apps kostenlos laden · ohne Anmeldung',es:'Todas las apps se descargan gratis · sin registro'},
 pk:{ur:'اردو میں مکمل وضاحت · خلیج میں کام کے لیے سعودی اور اماراتی قوانین · مفت ڈاؤن لوڈ',en:'Full Urdu explanations · Saudi and UAE rules for Gulf jobs · free download',ar:'شرح كامل بالأردية · قوانين السعودية والإمارات للعمل في الخليج · حمّل مجاناً'}};
const CHANGE={ar:'تغيير',en:'Change',ur:'تبدیل',tr:'Değiştir',fr:'Modifier',de:'Ändern',es:'Cambiar'};
const SHOWN={ar:'العرض لـ',en:'Showing for',ur:'برائے',tr:'Gösterilen',fr:'Affiché pour',de:'Angezeigt für',es:'Mostrando para'};

function guess(){try{const s=localStorage.getItem(RKEY);if(s&&R[s])return s}catch{}
 let tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch{}
 if(TZ[tz]&&R[TZ[tz]])return TZ[tz];
 const langs=(navigator.languages||[navigator.language||'']).map(x=>x.toLowerCase());
 for(const l of langs){const m=l.split('-')[1];if(m&&R[m])return m}
 if(/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Indiana|Boise)/.test(tz)||/^Pacific\/Honolulu/.test(tz))return'us';
 return'other'}
let region=guess();
window.REGION={get:()=>region,info:()=>R[region],set(r){if(!R[r])return;region=r;try{localStorage.setItem(RKEY,r)}catch{}apply()},list:R};

function lang(){return(typeof currentLang!=='undefined'&&currentLang)||'en'}
function msgFor(){const r=R[region];const k=r.gulf?'gulf':r.eu?'eu_'+r.eu:r.mag?'mag':region;const m=MSG[k]||MSG.generic;return m[lang()]||MSG.generic[lang()]||m.en||''}
function bar(){let b=document.getElementById('region-bar');const hdr=document.querySelector('.site-header');if(!hdr)return;
 if(!b){b=document.createElement('div');b.id='region-bar';b.className='region-bar';hdr.after(b)}
 const l=lang(),info=R[region];const m=msgFor();
 b.innerHTML=`<div class="shell region-inner"><span class="region-flag">${info.f}</span><span class="region-msg">${m?m:`${SHOWN[l]||SHOWN.en}: ${info.n[l]||info.n.en}`}</span><label class="region-pick"><span class="sr-only">${CHANGE[l]||CHANGE.en}</span><select id="region-select" aria-label="${CHANGE[l]||CHANGE.en}">${Object.entries(R).map(([k,v])=>`<option value="${k}"${k===region?' selected':''}>${v.f} ${v.n[l]||v.n.en}</option>`).join('')}</select></label></div>`;
 b.querySelector('#region-select').addEventListener('change',e=>window.REGION.set(e.target.value))}
function apply(){bar();
 // Waypoint: put the right video language first (Urdu for Pakistan, English for the USA)
 try{const wp=APPS.find(a=>a.id==='waypoint107');if(wp){wp.regionVideo=region==='pk'?'ur':region==='us'?'en':''}}catch{}
 // the assistant follows the region: Saudi/Gulf or Egyptian voice, local starter questions
 try{const st=window.TPAssistant&&TPAssistant.state();if(st&&!st.dialectLocked&&R[region].dial&&!st.dialect)st.dialect=R[region].dial}catch{}
 document.documentElement.dataset.region=region;
 document.dispatchEvent(new CustomEvent('regionchange',{detail:region}))}
// first visit with no saved language: Pakistan → Urdu, USA → English, Arab regions → Arabic
(function firstLang(){try{if(localStorage.getItem('afaqware-language'))return}catch{return}
 const r=R[region]||{};const want=region==='pk'?'ur':['us','gb','ca','au','in'].includes(region)?'en':r.eu?r.eu:(['sa','eg','ae','kw','qa','bh','om','jo','iq'].includes(region)?'ar':'');
 const nav=(navigator.language||'').toLowerCase().split('-')[0];
 if(want&&(nav===want||!['ar','en','ur','tr','fr','de','es'].includes(nav)))try{localStorage.setItem('afaqware-language',want)}catch{}})();
document.addEventListener('DOMContentLoaded',()=>{apply();if(typeof setLanguage==='function'){const _s=setLanguage;window.setLanguage=setLanguage=function(a,b){_s(a,b);bar()}}});
})();
