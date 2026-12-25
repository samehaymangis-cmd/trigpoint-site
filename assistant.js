/* Trigpoint Studio — smart assistant (client-side, offline, no server).
   Knowledge: kb.js (7 languages × 2 levels) + guides.js. Search: MiniSearch (MIT).
   Memory: this visitor's browser only (localStorage), until they choose to send it. */
(function(){
'use strict';
/* screen-reader labels come from urllang.js (tpL); pages without it (about, pricing, legal, guides) use these */
const CLOSE={ar:'إغلاق',en:'Close',ur:'بند کریں',tr:'Kapat',fr:'Fermer',de:'Schließen',es:'Cerrar'};
const tpL=(k,v)=>typeof window.tpL==='function'?window.tpL(k,v):k==='send'?T('send'):k==='close'?(CLOSE[uiLang()]||CLOSE.en):k;
const KEY='tp-assistant-v1', OWNER_WA=(typeof WHATSAPP!=='undefined'?WHATSAPP:'201119034758'), OWNER_MAIL=(typeof EMAIL!=='undefined'?EMAIL:'info@trigpointstudio.com');
const LANGS7=['ar','en','ur','tr','fr','de','es'];
const APP_IDS=['waypoint107','benchmark-gisp','baseline-pmp'];
const APP_NAME={'waypoint107':'Waypoint 107','benchmark-gisp':'Benchmark GISP','baseline-pmp':'Baseline PMP'};
const PRICE={'waypoint107':35,'benchmark-gisp':39,'baseline-pmp':32};
const BUNDLE_PCT=(typeof BUNDLE!=='undefined'?BUNDLE:{2:30,3:40});
/* Egypt wallet details are never in the page: the worker sends them when an Egyptian visitor asks (POST /pay/eg). */
const PAY_API='https://count.trigpointstudio.com/pay/eg';
/* InstaPay is paused for now: it stays in the list, and choosing it says to pay by Vodafone Cash. Set to false to show its details again. */
const INSTAPAY_PAUSED=true;
const EGU={ar:{show:'🇪🇬 أنا من مصر، اعرض وسائل الدفع',vf:'فودافون كاش',ip:'إنستاباي',got:'وسائل الدفع من مصر:',after:'بعد ما تحوّل، ابعت صورة الإيصال ورقم جهازك من صفحة التفعيل في التطبيق على واتساب، ونبعتلك التفعيل في نفس المحادثة. ولو التطبيق ما اشتغلش على جهازك ومقدرناش نصلحه، بترجعلك فلوسك كاملة خلال 7 أيام.',prices:'الأسعار بالجنيه:',all3:'التلاتة مع بعض',cur:'جنيه',receipt:'حوّلت، هبعت الإيصال',receiptMsg:'السلام عليكم، أنا من مصر وحوّلت المبلغ، وده الإيصال ورقم جهازي:',fail:'مقدرتش أجيب وسائل الدفع دلوقتي. ابعتلنا على واتساب ونرد عليك بيها على طول.',wa:'اطلب وسائل الدفع على واتساب',ipOff:'متوقفة مؤقتاً (دوس «الدفع بإنستاباي» تحت)',ipChip:'الدفع بإنستاباي',ipMsg:'إنستاباي خارج الخدمة دلوقتي بشكل مؤقت، وبنظبطها. لحد ما ترجع، تقدر تدفع بفودافون كاش على الرقم اللي فوق، وبعدها ابعت الإيصال ورقم جهازك على واتساب.'},
 en:{show:'🇪🇬 I\'m in Egypt, show the payment details',vf:'Vodafone Cash',ip:'InstaPay',got:'Payment options from Egypt:',after:'After you send it, send the receipt and your device ID from the app\'s activation page on WhatsApp, and we send your activation in the same chat. If the app doesn\'t work on your device and we can\'t fix it, you get a full refund within 7 days.',prices:'Prices in pounds:',all3:'All 3 apps',cur:'EGP',receipt:'I\'ve paid, send the receipt',receiptMsg:'Hello, I\'m in Egypt and have sent the amount. Here is the receipt and my device ID:',fail:'I couldn\'t load the payment details right now. Message us on WhatsApp and we\'ll send them straight away.',wa:'Ask on WhatsApp',ipOff:'paused for now (tap «Pay by InstaPay» below)',ipChip:'Pay by InstaPay',ipMsg:'InstaPay is out of service for now while we sort it out. Until it\'s back, you can pay by Vodafone Cash to the number above, then send the receipt and your device ID on WhatsApp.'}};
const EGT=(k,l)=>((EGU[l]||EGU[l==='ur'?'ar':'en'])[k]);
function egPay(l){fetch(PAY_API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({country:'eg'})}).then(r=>r.json()).then(j=>{
  if(!j||!j.ok||!(j.vodafone||(j.instapay&&!INSTAPAY_PAUSED)))throw 0;const lines=[EGT('got',l)];if(j.vodafone)lines.push(`• ${EGT('vf',l)}: ${j.vodafone}`);if(INSTAPAY_PAUSED)lines.push(`• ${EGT('ip',l)}: ${EGT('ipOff',l)}`);else if(j.instapay)lines.push(`• ${EGT('ip',l)}: ${j.instapay}`);const rate=(typeof EGP!=='undefined'&&EGP.rate)||50,eg=v=>Math.round(v*rate).toLocaleString('en');lines.push('',EGT('prices',l),...APP_IDS.map(a=>`• ${APP_NAME[a]}: ${eg(PRICE[a])} ${EGT('cur',l)}`),`• ${EGT('all3',l)}: ${eg(totals(APP_IDS).total)} ${EGT('cur',l)}`,'',EGT('after',l));
  /* shown once, not kept in this browser's saved chat */
  const m={r:'b',t:lines.join('\n'),o:{chips:[{t:EGT('receipt',l),act:'egReceipt'},...(INSTAPAY_PAUSED?[{t:EGT('ipChip',l),act:'egInsta'}]:[]),{t:T('start',l),act:'order'}]},ts:Date.now()};render(m,true)
 }).catch(()=>bot(EGT('fail',l),{chips:[{t:EGT('wa',l),act:'handoff'}]}))}

/* ---------- UI text (7 languages) ---------- */
const U={
ar:{title:'مساعد Trigpoint',sub:'يرد فوراً · يفهم أسلوبك',tabChat:'المحادثة',tabBrowse:'كل الأسئلة',ph:'اكتب سؤالك هنا…',send:'إرسال',lvl:'أسلوب الرد',auto:'تلقائي',simple:'مبسّط',pro:'تفصيلي',clear:'محادثة جديدة',notSure:'مش متأكد إني فهمت قصدك بالضبط. تقصد واحد من دول؟',askOwner:'اسأل صاحب التطبيق مباشرة',related:'أسئلة قريبة',start:'ابدأ طلب الشراء',pick:'اختر التطبيقات اللي تهمك:',all3:'الثلاثة معاً (خصم 40%)',next:'التالي ←',dev:'على أي جهاز هتستخدمه؟',both:'Android + Windows',android:'Android فقط',windows:'Windows فقط',phone:'ورقم واتساب أو موبايل للتواصل (مع كود الدولة)؟',phoneBad:'الرقم مش واضح. اكتبه بالأرقام مع كود الدولة، مثال: 966500000000 أو 201000000000',other:'دولة أخرى',note:'تحب تضيف أي ملاحظة أو سؤال يوصل لصاحب التطبيق؟',skip:'لا، كده تمام',sum:'ملخص طلبك',consent:'هرسل الملخص ده لصاحب التطبيق على واتساب عشان يكمل معاك ويبعتلك طرق الدفع. موافق؟',sendWA:'إرسال عبر واتساب ✅',sendMail:'إرسال بالبريد',edit:'تعديل',done:'تم فتح واتساب برسالتك جاهزة، اضغط «إرسال» هناك. صاحب التطبيق هيرد عليك قريباً 🌟',search:'ابحث في الأسئلة…',general:'عام',cats:{buy:'الأسعار والشراء',license:'التفعيل والترخيص',install:'التثبيت والتشغيل',help:'الدعم والخصوصية',app:'عن التطبيق',exam:'الاختبار',concept:'شرح علمي',guide:'طريقة الاستخدام'},thanks:'العفو! لو عندك أي سؤال تاني أنا موجود.',human:'أكيد. هجهز لك رسالة فيها سؤالك وملخص كلامنا، وتبعتها لصاحب التطبيق على واتساب.',save:'💡 لو أضفت {app} كمان، الطلب كله يبقى {new} بدل {old} (خصم {p}%).',appPrice:'سعر {app}: {price} دفعة واحدة.',name:'تمام 👍 عشان أجهز طلبك، ممكن أعرف الاسم؟',country:'ومن أي دولة؟',total:'الإجمالي',bundle:'خصم الباقة',apps:'التطبيقات',devices:'الأجهزة',nm:'الاسم',ph2:'الهاتف',ct:'الدولة',nt:'ملاحظة',open:'افتح المساعد',choose:'اختر تطبيقاً واحداً على الأقل.',countries:['السعودية','مصر','الإمارات','الكويت','قطر']},
en:{title:'Trigpoint Assistant',sub:'Instant answers · adapts to you',tabChat:'Chat',tabBrowse:'All questions',ph:'Type your question…',send:'Send',lvl:'Answer style',auto:'Auto',simple:'Simple',pro:'Detailed',clear:'New chat',notSure:'I’m not sure I got that exactly. Did you mean one of these?',askOwner:'Ask the developer directly',related:'Related questions',start:'Start an order',pick:'Pick the apps you want:',all3:'All three (40% off)',next:'Next →',dev:'Which device will you use?',both:'Android + Windows',android:'Android only',windows:'Windows only',phone:'And a WhatsApp or phone number (with country code)?',phoneBad:'That number looks incomplete. Please type digits with the country code, e.g. 15551234567',other:'Other country',note:'Any note or question you’d like to pass to the developer?',skip:'No, that’s all',sum:'Your order summary',consent:'I’ll send this summary to the developer on WhatsApp so he can continue with you and send the payment options. OK?',sendWA:'Send via WhatsApp ✅',sendMail:'Send by email',edit:'Edit',done:'WhatsApp is open with your message ready — just tap Send. The developer will reply soon 🌟',search:'Search questions…',general:'General',cats:{buy:'Prices & buying',license:'Activation & license',install:'Install & run',help:'Support & privacy',app:'About the app',exam:'The exam',concept:'Concepts explained',guide:'How to use'},thanks:'You’re welcome! Ask me anything else anytime.',human:'Sure. I’ll prepare a message with your question and a summary of our chat for the developer on WhatsApp.',save:'💡 Add {app} too and the whole order becomes {new} instead of {old} ({p}% off).',appPrice:'{app} costs {price}, one-time.',name:'Great 👍 To prepare your order, what’s your name?',country:'Which country are you in?',total:'Total',bundle:'Bundle discount',apps:'Apps',devices:'Devices',nm:'Name',ph2:'Phone',ct:'Country',nt:'Note',open:'Open assistant',choose:'Pick at least one app.',countries:['USA','Saudi Arabia','Egypt','UAE','Pakistan']},
ur:{title:'Trigpoint اسسٹنٹ',sub:'فوری جواب · آپ کے انداز میں',tabChat:'گفتگو',tabBrowse:'تمام سوالات',ph:'اپنا سوال لکھیں…',send:'بھیجیں',lvl:'جواب کا انداز',auto:'خودکار',simple:'آسان',pro:'تفصیلی',clear:'نئی گفتگو',notSure:'شاید میں ٹھیک نہیں سمجھا۔ کیا آپ کا مطلب ان میں سے کوئی ہے؟',askOwner:'ڈویلپر سے براہِ راست پوچھیں',related:'متعلقہ سوالات',start:'آرڈر شروع کریں',pick:'ایپس منتخب کریں:',all3:'تینوں (40% رعایت)',next:'اگلا ←',dev:'کس ڈیوائس پر استعمال کریں گے؟',both:'Android + Windows',android:'صرف Android',windows:'صرف Windows',phone:'WhatsApp یا فون نمبر (ملک کے کوڈ کے ساتھ)؟',phoneBad:'نمبر مکمل نہیں لگتا۔ ملک کے کوڈ کے ساتھ ہندسوں میں لکھیں، مثال: 923001234567',other:'دوسرا ملک',note:'ڈویلپر کے لیے کوئی نوٹ یا سوال؟',skip:'نہیں، بس',sum:'آرڈر کا خلاصہ',consent:'میں یہ خلاصہ WhatsApp پر ڈویلپر کو بھیجوں گا تاکہ وہ ادائیگی کے طریقے بتائیں۔ ٹھیک ہے؟',sendWA:'WhatsApp سے بھیجیں ✅',sendMail:'ای میل سے بھیجیں',edit:'ترمیم',done:'WhatsApp کھل گیا ہے، پیغام تیار ہے — بس Send دبائیں 🌟',search:'سوالات تلاش کریں…',general:'عمومی',cats:{buy:'قیمت اور خریداری',license:'ایکٹیویشن اور لائسنس',install:'انسٹال',help:'مدد اور پرائیویسی',app:'ایپ کے بارے میں',exam:'امتحان',concept:'وضاحت',guide:'استعمال کا طریقہ'},thanks:'خوشی ہوئی! کوئی اور سوال ہو تو پوچھیں۔',human:'ضرور۔ میں آپ کے سوال اور گفتگو کے خلاصے کے ساتھ WhatsApp پیغام تیار کرتا ہوں۔',save:'💡 اگر {app} بھی شامل کریں تو پورا آرڈر {old} کے بجائے {new} ({p}% رعایت)۔',appPrice:'{app} کی قیمت {price}، ایک بار۔',name:'بہت خوب 👍 آرڈر کے لیے آپ کا نام؟',country:'آپ کس ملک میں ہیں؟',total:'کل',bundle:'بنڈل رعایت',apps:'ایپس',devices:'ڈیوائسز',nm:'نام',ph2:'فون',ct:'ملک',nt:'نوٹ',open:'اسسٹنٹ کھولیں',choose:'کم از کم ایک ایپ منتخب کریں۔',countries:['سعودی عرب','پاکستان','امارات','قطر','کویت']},
tr:{title:'Trigpoint Asistan',sub:'Anında yanıt · size uyum sağlar',tabChat:'Sohbet',tabBrowse:'Tüm sorular',ph:'Sorunuzu yazın…',send:'Gönder',lvl:'Yanıt tarzı',auto:'Otomatik',simple:'Basit',pro:'Ayrıntılı',clear:'Yeni sohbet',notSure:'Tam anlayamadım. Bunlardan birini mi kastettiniz?',askOwner:'Geliştiriciye doğrudan sorun',related:'İlgili sorular',start:'Sipariş başlat',pick:'İstediğiniz uygulamaları seçin:',all3:'Üçü birden (%40 indirim)',next:'İleri →',dev:'Hangi cihazda kullanacaksınız?',both:'Android + Windows',android:'Yalnız Android',windows:'Yalnız Windows',phone:'WhatsApp veya telefon numaranız (ülke koduyla)?',phoneBad:'Numara eksik görünüyor. Ülke koduyla rakam olarak yazın, örn. 905321234567',other:'Diğer ülke',note:'Geliştiriciye iletmek istediğiniz not veya soru?',skip:'Hayır, bu kadar',sum:'Sipariş özeti',consent:'Bu özeti WhatsApp ile geliştiriciye göndereceğim; ödeme seçeneklerini iletecek. Tamam mı?',sendWA:'WhatsApp ile gönder ✅',sendMail:'E-posta ile gönder',edit:'Düzenle',done:'WhatsApp mesajınız hazır açıldı — sadece Gönder’e dokunun 🌟',search:'Sorularda ara…',general:'Genel',cats:{buy:'Fiyat ve satın alma',license:'Etkinleştirme ve lisans',install:'Kurulum',help:'Destek ve gizlilik',app:'Uygulama hakkında',exam:'Sınav',concept:'Kavramlar',guide:'Nasıl kullanılır'},thanks:'Rica ederim! Başka sorunuz olursa buradayım.',human:'Elbette. Sorunuz ve sohbet özetiyle WhatsApp mesajı hazırlıyorum.',save:'💡 {app} de eklerseniz tüm sipariş {old} yerine {new} olur (%{p} indirim).',appPrice:'{app}: {price}, tek seferlik.',name:'Harika 👍 Siparişiniz için adınız?',country:'Hangi ülkedesiniz?',total:'Toplam',bundle:'Paket indirimi',apps:'Uygulamalar',devices:'Cihazlar',nm:'Ad',ph2:'Telefon',ct:'Ülke',nt:'Not',open:'Asistanı aç',choose:'En az bir uygulama seçin.',countries:['Türkiye','Suudi Arabistan','Almanya','BAE','Mısır']},
fr:{title:'Assistant Trigpoint',sub:'Réponse immédiate · s’adapte à vous',tabChat:'Discussion',tabBrowse:'Toutes les questions',ph:'Écrivez votre question…',send:'Envoyer',lvl:'Style de réponse',auto:'Auto',simple:'Simple',pro:'Détaillé',clear:'Nouvelle discussion',notSure:'Je ne suis pas sûr d’avoir compris. Vouliez-vous dire l’une de ces questions ?',askOwner:'Demander directement au développeur',related:'Questions liées',start:'Commencer une commande',pick:'Choisissez les applis :',all3:'Les trois (−40 %)',next:'Suivant →',dev:'Sur quel appareil ?',both:'Android + Windows',android:'Android seulement',windows:'Windows seulement',phone:'Et un numéro WhatsApp ou téléphone (avec indicatif) ?',phoneBad:'Le numéro semble incomplet. Écrivez les chiffres avec l’indicatif, ex. 33612345678',other:'Autre pays',note:'Une remarque ou question pour le développeur ?',skip:'Non, c’est tout',sum:'Récapitulatif',consent:'J’envoie ce récapitulatif au développeur sur WhatsApp pour qu’il vous transmette les moyens de paiement. D’accord ?',sendWA:'Envoyer via WhatsApp ✅',sendMail:'Envoyer par e-mail',edit:'Modifier',done:'WhatsApp est ouvert avec votre message prêt — touchez Envoyer 🌟',search:'Rechercher…',general:'Général',cats:{buy:'Prix et achat',license:'Activation et licence',install:'Installation',help:'Support et confidentialité',app:'À propos de l’appli',exam:'L’examen',concept:'Notions expliquées',guide:'Mode d’emploi'},thanks:'Avec plaisir ! N’hésitez pas pour une autre question.',human:'Bien sûr. Je prépare un message WhatsApp avec votre question et un résumé de notre échange.',save:'💡 Ajoutez {app} et la commande passe à {new} au lieu de {old} (−{p} %).',appPrice:'{app} : {price}, paiement unique.',name:'Parfait 👍 Pour préparer votre commande, votre nom ?',country:'Dans quel pays êtes-vous ?',total:'Total',bundle:'Remise pack',apps:'Applis',devices:'Appareils',nm:'Nom',ph2:'Téléphone',ct:'Pays',nt:'Remarque',open:'Ouvrir l’assistant',choose:'Choisissez au moins une appli.',countries:['France','Maroc','Algérie','Tunisie','Canada']},
de:{title:'Trigpoint Assistent',sub:'Sofortige Antworten · passt sich an',tabChat:'Chat',tabBrowse:'Alle Fragen',ph:'Ihre Frage…',send:'Senden',lvl:'Antwortstil',auto:'Auto',simple:'Einfach',pro:'Ausführlich',clear:'Neuer Chat',notSure:'Ich bin nicht sicher, ob ich das richtig verstanden habe. Meinten Sie eine davon?',askOwner:'Direkt den Entwickler fragen',related:'Ähnliche Fragen',start:'Bestellung starten',pick:'Wählen Sie die Apps:',all3:'Alle drei (−40 %)',next:'Weiter →',dev:'Auf welchem Gerät?',both:'Android + Windows',android:'Nur Android',windows:'Nur Windows',phone:'Und eine WhatsApp- oder Telefonnummer (mit Ländervorwahl)?',phoneBad:'Die Nummer wirkt unvollständig. Bitte Ziffern mit Ländervorwahl, z. B. 491701234567',other:'Anderes Land',note:'Eine Notiz oder Frage an den Entwickler?',skip:'Nein, das war’s',sum:'Bestellübersicht',consent:'Ich sende diese Übersicht per WhatsApp an den Entwickler, damit er Ihnen die Zahlungswege nennt. Einverstanden?',sendWA:'Per WhatsApp senden ✅',sendMail:'Per E-Mail senden',edit:'Bearbeiten',done:'WhatsApp ist mit Ihrer Nachricht geöffnet — tippen Sie auf Senden 🌟',search:'Fragen durchsuchen…',general:'Allgemein',cats:{buy:'Preise & Kauf',license:'Aktivierung & Lizenz',install:'Installation',help:'Support & Datenschutz',app:'Über die App',exam:'Die Prüfung',concept:'Begriffe erklärt',guide:'Anleitung'},thanks:'Gern! Fragen Sie jederzeit weiter.',human:'Gern. Ich bereite eine WhatsApp-Nachricht mit Ihrer Frage und einer Chat-Zusammenfassung vor.',save:'💡 Mit {app} dazu kostet die ganze Bestellung {new} statt {old} (−{p} %).',appPrice:'{app}: {price}, einmalig.',name:'Prima 👍 Für die Bestellung: Ihr Name?',country:'In welchem Land sind Sie?',total:'Gesamt',bundle:'Paketrabatt',apps:'Apps',devices:'Geräte',nm:'Name',ph2:'Telefon',ct:'Land',nt:'Notiz',open:'Assistent öffnen',choose:'Wählen Sie mindestens eine App.',countries:['Deutschland','Österreich','Schweiz','Saudi-Arabien','VAE']},
es:{title:'Asistente Trigpoint',sub:'Respuesta inmediata · se adapta a ti',tabChat:'Chat',tabBrowse:'Todas las preguntas',ph:'Escribe tu pregunta…',send:'Enviar',lvl:'Estilo de respuesta',auto:'Auto',simple:'Sencillo',pro:'Detallado',clear:'Nuevo chat',notSure:'No estoy seguro de haberlo entendido. ¿Quisiste decir alguna de estas?',askOwner:'Preguntar directamente al desarrollador',related:'Preguntas relacionadas',start:'Iniciar pedido',pick:'Elige las apps:',all3:'Las tres (−40 %)',next:'Siguiente →',dev:'¿En qué dispositivo?',both:'Android + Windows',android:'Solo Android',windows:'Solo Windows',phone:'¿Y un número de WhatsApp o teléfono (con prefijo)?',phoneBad:'El número parece incompleto. Escríbelo con el prefijo del país, p. ej. 34612345678',other:'Otro país',note:'¿Alguna nota o pregunta para el desarrollador?',skip:'No, eso es todo',sum:'Resumen del pedido',consent:'Enviaré este resumen al desarrollador por WhatsApp para que te pase las formas de pago. ¿De acuerdo?',sendWA:'Enviar por WhatsApp ✅',sendMail:'Enviar por correo',edit:'Editar',done:'WhatsApp está abierto con tu mensaje listo — solo toca Enviar 🌟',search:'Buscar preguntas…',general:'General',cats:{buy:'Precios y compra',license:'Activación y licencia',install:'Instalación',help:'Soporte y privacidad',app:'Sobre la app',exam:'El examen',concept:'Conceptos',guide:'Cómo usarla'},thanks:'¡De nada! Pregunta lo que quieras.',human:'Claro. Preparo un mensaje de WhatsApp con tu pregunta y un resumen de la conversación.',save:'💡 Si añades {app}, el pedido queda en {new} en vez de {old} (−{p} %).',appPrice:'{app}: {price}, pago único.',name:'¡Genial! 👍 Para preparar el pedido, ¿tu nombre?',country:'¿En qué país estás?',total:'Total',bundle:'Descuento por paquete',apps:'Apps',devices:'Dispositivos',nm:'Nombre',ph2:'Teléfono',ct:'País',nt:'Nota',open:'Abrir asistente',choose:'Elige al menos una app.',countries:['España','México','EE. UU.','Argentina','Colombia']}};

/* Arabic dialect voice: Egyptian (eg), Saudi/Gulf (sa), formal (msa) */
const AR_VOICE={
 eg:{hello:'أهلاً بيك 👋 أنا مساعد Trigpoint Studio. اسألني عن أي حاجة: الأسعار، الخصم، التفعيل، أو أي تفاصيل في التطبيقات.',back:'أهلاً بيك تاني يا {n} 👋 نكمل من مكان ما وقفنا؟',pre:['تمام، ','بص يا سيدي، ','حاضر، ',''],post:['\n\nلو عايز تعرف أي حاجة تانية أنا موجود 👍','\n\nفي سؤال تاني؟','',''],name:'تمام 👍 عشان أجهزلك الطلب، ممكن أعرف اسم حضرتك؟',phone:'تمام يا {n}، ممكن رقم الواتساب بتاعك (مع كود الدولة)؟',country:'وحضرتك من أنهي بلد؟',consent:'كده تمام؟ هبعت الملخص ده لصاحب التطبيق على واتساب عشان يكمل معاك ويبعتلك طرق الدفع.',greet:'أهلاً وسهلاً بيك 🌷 تحت أمرك، اسأل في اللي إنت عايزه.',salam:'وعليكم السلام ورحمة الله 🌷 نورتنا! اسأل في أي حاجة.',thanks:'العفو يا فندم، ده واجبنا 🌷 لو في أي حاجة تانية أنا هنا.'},
 sa:{hello:'هلا والله 👋 أنا مساعد Trigpoint Studio. اسألني عن الأسعار، الخصم، التفعيل، أو أي تفاصيل في التطبيقات.',back:'هلا والله فيك مرة ثانية يا {n} 👋 نكمل من وين وقفنا؟',pre:['أبشر، ','حيّاك الله، ','طيب، ',''],post:['\n\nإذا تبغى أي شيء ثاني أنا حاضر 🌟','\n\nتأمر على شيء ثاني؟','',''],name:'أبشر 👍 عشان أجهز طلبك، وش اسمك الكريم؟',phone:'تشرفنا يا {n}، عطني رقم الواتساب (مع رمز الدولة).',country:'ومن أي دولة؟',consent:'تمام كذا؟ بأرسل الملخص لصاحب التطبيق على الواتساب عشان يكمل معك ويرسل لك طرق الدفع.',greet:'هلا وغلا 🌟 آمرني، وش تبغى تعرف؟',salam:'وعليكم السلام ورحمة الله وبركاته 🌟 حياك الله، آمرني.',thanks:'العفو، هذا واجبنا 🌟 وأي شيء ثاني أنا حاضر.'},
 msa:{hello:'مرحباً 👋 أنا مساعد Trigpoint Studio. اسألني عن الأسعار والخصومات والتفعيل وتفاصيل التطبيقات الثلاثة.',back:'مرحباً بعودتك يا {n} 👋 هل نكمل من حيث توقفنا؟',pre:[''],post:[''],name:'رائع 👍 لتجهيز طلبك، ما اسمك الكريم؟',phone:'تشرفنا يا {n}. ما رقم واتساب للتواصل (مع رمز الدولة)؟',country:'ومن أي دولة؟',consent:'سأرسل هذا الملخص إلى صاحب التطبيق عبر واتساب ليكمل معك ويرسل طرق الدفع. هل توافق؟',greet:'أهلاً وسهلاً 🌷 تفضل بسؤالك.',salam:'وعليكم السلام ورحمة الله وبركاته 🌷 تفضل بسؤالك.',thanks:'عفواً، يسعدنا ذلك. أي سؤال آخر؟'}};

/* Tone mirroring for non-Arabic languages: casual vs formal */
const TONE={
 en:{c:{pre:['Sure! ','Got it — ','Good question! '],post:['\n\nAnything else? 🙂','']},f:{pre:['Certainly. ',''],post:['\n\nPlease let me know if you need further detail.','']}},
 ur:{c:{pre:['جی ضرور! ','بالکل، '],post:['\n\nکچھ اور پوچھنا ہو تو بتائیں 🙂','']},f:{pre:['جی، ',''],post:['\n\nمزید تفصیل درکار ہو تو حاضر ہوں۔','']}},
 tr:{c:{pre:['Tabii! ','Hemen söyleyeyim: '],post:['\n\nBaşka bir şey var mı? 🙂','']},f:{pre:['Elbette. ',''],post:['\n\nDaha fazla ayrıntı isterseniz memnuniyetle yardımcı olurum.','']}},
 fr:{c:{pre:['Bien sûr ! ','Ok, je t’explique : '],post:['\n\nAutre chose ? 🙂','']},f:{pre:['Bien entendu. ',''],post:['\n\nN’hésitez pas si vous souhaitez plus de détails.','']}},
 de:{c:{pre:['Klar! ','Gern: '],post:['\n\nSonst noch was? 🙂','']},f:{pre:['Selbstverständlich. ',''],post:['\n\nWenn Sie weitere Details wünschen, helfe ich gern.','']}},
 es:{c:{pre:['¡Claro! ','Te cuento: '],post:['\n\n¿Algo más? 🙂','']},f:{pre:['Por supuesto. ',''],post:['\n\nSi desea más detalles, con gusto le ayudo.','']}}};
function toneOf(t,l){const x=' '+t.toLowerCase()+' ';
 const casual={en:/( u | pls | plz | thx | hey | hi | ok | cool | wanna | gonna |!!)/,fr:/( tu | t'| stp | slt | salut | coucou | ouais | ok )/,de:/( du | dich | dir | hey | hallo | ok | cool )/,es:/( tú | tu | oye | hola | porfa | ok | vale )/,tr:/( sen | abi | ya | selam | merhaba | tamam | ok )/,ur:/( یار | بھائی | ok )/}[l];
 const formal={en:/( please | kindly | could you | would you | dear | regards )/,fr:/( vous | votre | pourriez | madame | monsieur )/,de:/( sie | ihnen | ihr | könnten | bitte | sehr geehrte )/,es:/( usted | podría | por favor | señor | señora )/,tr:/( siz | sizin | rica | lütfen | efendim )/,ur:/( آپ | براہ کرم | جناب )/}[l];
 if(formal&&formal.test(x))return'f';if(casual&&casual.test(x))return'c';return t.length<30?'c':'f'}

/* ---------- state (this browser only) ---------- */
let S={hist:[],lvl:'auto',profile:{},asked:[],missed:[],interest:{},dialect:'',lang:''};
try{Object.assign(S,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}
function save(){try{S.hist=S.hist.slice(-80);localStorage.setItem(KEY,JSON.stringify(S))}catch{}}
/* the site's chosen language (site.js); on pages without site.js (about, pricing, legal, guides) the page's own language */
const siteLang=()=>{if(typeof currentLang!=='undefined'&&LANGS7.includes(currentLang))return currentLang;const h=document.documentElement,l=(h.getAttribute('data-url-lang')||h.lang||'').slice(0,2).toLowerCase();return LANGS7.includes(l)?l:'en'};
const FLOW_AR={"eg": {"pickBody": "اختار التطبيقات اللي عايزها (اضغط على كل تطبيق)، وبعدين «تم»:", "dev": "هتستخدمه على أي جهاز؟", "note": "لو عندك ملاحظة اكتبها، أو اضغط «تخطي»:", "done": "✅ تمام، طلبك اتسجل ووصل لصاحب التطبيق، وهيكلمك هنا قريب بطرق الدفع. شكراً لثقتك 🌷", "humanOn": "تمام 🌷 صاحب التطبيق هيرد عليك هنا بنفسه في أقرب وقت.", "nameQ": "أسجل الطلب باسم «{n}»؟", "pick": "اختار التطبيقات اللي تهمك:"}, "sa": {"pickBody": "اختر التطبيقات اللي تبغاها (اضغط على كل تطبيق)، وبعدها «تم»:", "dev": "على أي جهاز بتستخدمه؟", "note": "إذا عندك ملاحظة اكتبها، أو اضغط «تخطي»:", "done": "✅ أبشر، تم تسجيل طلبك وتحويله لصاحب التطبيق، وبيتواصل معك هنا قريب بطرق الدفع. شاكرين ثقتك 🌟", "humanOn": "أبشر 🌟 صاحب التطبيق بيرد عليك هنا بنفسه بأقرب وقت.", "nameQ": "أسجل الطلب باسم «{n}»؟", "pick": "اختر التطبيقات اللي تبغاها:"}, "msa": {"pickBody": "اختر التطبيقات التي تريدها (اضغط على كل تطبيق)، ثم «تم»:", "dev": "على أي جهاز ستستخدمه؟", "note": "إن كانت لديك ملاحظة فاكتبها، أو اضغط «تخطي»:", "done": "✅ تم تسجيل طلبك وتحويله إلى صاحب التطبيق، وسيتواصل معك هنا قريباً بطرق الدفع المتاحة. شكراً لثقتك 🌷", "humanOn": "حسناً 🌷 سيرد عليك صاحب التطبيق هنا بنفسه في أقرب وقت.", "nameQ": "هل أسجل الطلب باسم «{n}»؟", "pick": "اختر التطبيقات التي تهمك:"}};
const T=(k,l)=>{const L=l||uiLang();if(L==='ar'&&['pick','dev','note','done'].includes(k)){const v=FLOW_AR[S.dialect||'msa'];if(v&&v[k])return v[k]}const u=U[L]||U.en;return u[k]??U.en[k]??k};
const uiLang=()=>S.lang||siteLang();
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=a=>{a=Math.round(a*100)/100;return'$'+(Number.isInteger(a)?a:a.toFixed(2))};
const pick=a=>a[Math.floor(Math.random()*a.length)];

/* ---------- language, dialect and style detection ---------- */
function normAr(s){return s.replace(/[ً-ٰٟـ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ی/g,'ي').replace(/ک/g,'ك').replace(/[ہۀ]/g,'ه')}
function detectLang(t){
 if(/[؀-ۿ]/.test(t)){ if(/[ٹڈڑںےۓہ]/.test(t)||(/[یک]/.test(t)&&!/[يك]/.test(t)))return'ur'; return'ar' }
 const s=' '+t.toLowerCase()+' ';
 const sc={en:0,fr:0,de:0,es:0,tr:0};
 if(/[ğışİ]/.test(t))sc.tr+=3; if(/[äß]/.test(t))sc.de+=3; if(/[ñ¿¡]/.test(t))sc.es+=3; if(/[èêàâœù]/.test(t))sc.fr+=2;
 const W={en:['the','is','how','what','can','i','do','price','much','does','my','you','and','for','to'],fr:['le','la','les','est','comment','combien','je','pour','une','des','quel','prix','est-ce','vous','et'],de:['der','die','das','ist','wie','was','ich','kann','preis','und','für','ein','eine','kostet','sie'],es:['el','la','los','es','cómo','como','cuánto','cuanto','precio','puedo','para','una','qué','que','y'],tr:['ne','nasıl','kaç','fiyat','mı','mi','bir','ve','için','var','mu','ücret','nedir','uygulama','istiyorum']};
 for(const l in W)for(const w of W[l])if(s.includes(' '+w+' '))sc[l]++;
 const best=Object.entries(sc).sort((a,b)=>b[1]-a[1])[0];
 if(best[1]===0)return ['en','fr','de','es','tr'].includes(siteLang())?siteLang():'en';
 return best[0]}
const EG=new Set('ازاي ايه عايز عاوز عايزه عاوزه فين امتي كده كدا بكام ده دي دول مش اللي حضرتك بتاع بتاعي لسه اوي خالص ماشي طب برضو علشان ليه ازيك ياباشا ياريت انهي اية هو هي بقي بقى اشمعنا يعني ايوه لأ لا ابعت ابعتلي هات حاجه حاجة تاني فاكر كويس جامد طيب'.split(' ').map(normAr));
const SA=new Set('وش ايش ابغي ابغى ابي ودي وين زين الحين حيل يعطيك العافيه العافية هلا مشكور يالغالي طال عمرك شلون ليش كذا وايد اشلون ابشر سم ياخوي تكفى تكفي عطني ابغاه وشو ياليت مره يمديني يمدي قد ايش كم سعره'.split(' ').map(normAr));
function detectDialect(t){const w=normAr(t).split(/[^؀-ۿ]+/).filter(Boolean);let e=0,s=0;for(const x of w){if(EG.has(x))e++;if(SA.has(x))s++}if(e>s&&e>0)return'eg';if(s>e&&s>0)return'sa';return''}
const TECH=/\b(cpi|spi|evm|wbs|gsd|metar|taf|agl|msl|datum|projection|blueprint|raster|vector|sql|de-9im|part\s?107|laanc|ecaa|gacar|eco|pmbok|crashing|float|ellipsoid|wgs|utm|sfm|api|apk|exe)\b/i;
function detectLevel(t){
 if(S.lvl!=='auto')return S.lvl;
 const n=normAr(t.toLowerCase());
 if(/(بالتفصيل|تفصيل|فصل|اشرح لي بالتفصيل|شرح علمي|علميا|تقني|بدقه|in detail|detailed|technical|explain fully|en détail|ausführlich|detallad|ayrıntılı|تفصیل)/.test(n))return'pro';
 if(/(باختصار|بسرعه|ببساطه|بسيط|مختصر|quick|simple|briefly|short|en bref|kurz|breve|kısaca|مختصر)/.test(n))return'simple';
 let p=0; if(t.length>70)p+=2; else if(t.length>40)p+=1; if(TECH.test(t))p+=2; if(/[؛;:]|\d/.test(t))p+=1; if(/(الفرق بين|ما هو|ما هي|ما الفرق|كيف يتم|what is the difference|how does|why does|explain|diferencia|explic|unterschied|erklär|différence|expliqu|fark|açıkla|anlat|وضاحت|فرق)/i.test(n))p+=1;
 if(detectDialect(t))p-=2; if(t.length<22)p-=1; if(/[!؟?]{2,}|😂|🙏|👍|😅/.test(t))p-=1;
 return p>=2?'pro':'simple'}
function appsIn(t){const n=normAr(t.toLowerCase());const r=[];
 if(/(waypoint|وايبوينت|وايب|درون|الدرون|مسيره|ميسره|drone|uav|ڈرون|طياره بدون|part ?107|gaca|ecaa|فوتوجرامتري)/.test(n))r.push('waypoint107');
 if(/(gisp|جي اي اس بي|جيسب|بنشمارك|benchmark|gisci|نظم المعلومات|gis\b|جي اي اس)/.test(n))r.push('benchmark-gisp');
 if(/(pmp|بي ام بي|بيس لاين|baseline|اداره المشاريع|ادارة المشاريع|project management|pmi|مدير مشروع|إدارة مشاريع)/.test(n))r.push('baseline-pmp');
 return r}

/* ---------- search index (MiniSearch, one per language) ---------- */
const IDX={};
function processTerm(term){const t=normAr(term.toLowerCase());if(t.length<2)return null;const out=[t];if(/^(وال|بال|فال|كال|لل)/.test(t)&&t.length>5)out.push(t.slice(3));else if(/^ال/.test(t)&&t.length>4)out.push(t.slice(2));if(/^و/.test(t)&&t.length>4)out.push(t.slice(1));return out}
function docsFor(l){const out=[];const kb=(window.KB&&KB.t[l])||{};for(const id in kb){const [q,k,s,p]=kb[id];const m=KB.meta[id];out.push({id,app:m[0],cat:m[1],q,k,s,p})}
 const G=window.GUIDES||{};for(const app of APP_IDS){const g=(G[app]||{})[l];if(!g)continue;g.forEach((st,i)=>{const body=[st.d,...(st.pts||[])].filter(Boolean).join(' ');out.push({id:`g:${app}:${i}`,app,cat:'guide',q:st.t,k:APP_NAME[app],s:body+(st.tip?' — '+st.tip:''),p:body+(st.tip?'\n• '+st.tip:''),img:st.img||''})})}
 return out}
function index(l){if(IDX[l])return IDX[l];if(typeof MiniSearch==='undefined')return null;const ms=new MiniSearch({fields:['q','k','s'],storeFields:['id','app','cat','q','s','p','img'],processTerm,searchOptions:{boost:{q:3,k:2,s:.6},fuzzy:.2,prefix:true,combineWith:'OR'}});ms.addAll(docsFor(l));IDX[l]=ms;return ms}
function ctxApp(){return document.body.dataset.app||''}
function search(text,l){const ms=index(l);if(!ms)return[];const ctx=ctxApp(),mentioned=appsIn(text);
 return ms.search(text,{boostDocument:(id,term,stored)=>{let b=1;if(stored&&mentioned.length){b*=mentioned.includes(stored.app)?1.8:(stored.app==='all'?1:.45)}else if(stored&&ctx){b*=stored.app===ctx?1.5:(stored.app==='all'?1.1:.7)}if(stored&&stored.cat==='guide')b*=.8;const rg=window.REGION?REGION.get():'';if(stored&&/^(sa_|pay_sa)/.test(stored.id)&&rg!=='sa'&&!/(سعود|saudi|ريال|gaca|الهيئه)/i.test(normAr(text)))b*=.5;if(stored&&/^(eg_|pay_eg)/.test(stored.id)&&rg!=='eg'&&!/(مصر|egypt|جنيه|ecaa)/i.test(normAr(text)))b*=.5;return b}})}

/* ---------- rendering ---------- */
let root,log,input,browseEl;
function build(){
 if(document.getElementById('tp-assist'))return;
 document.getElementById('tp-fab')?.remove();
 const fab=document.createElement('button');fab.id='tp-fab';fab.type='button';fab.className='tp-fab';fab.setAttribute('aria-label',T('open'));fab.title=T('open');fab.innerHTML='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M12 3c5 0 9 3.4 9 7.6 0 4.2-4 7.6-9 7.6-1 0-2-.1-2.9-.4L4.5 20l1.2-3.6C4 15 3 12.9 3 10.6 3 6.4 7 3 12 3z"/><circle cx="8.3" cy="10.7" r="1.3" fill="#d7f16f"/><circle cx="12" cy="10.7" r="1.3" fill="#d7f16f"/><circle cx="15.7" cy="10.7" r="1.3" fill="#d7f16f"/></svg><span class="tp-fab-dot"></span>';
 fab.addEventListener('click',()=>toggle(true));document.body.appendChild(fab);
 root=document.createElement('section');root.id='tp-assist';root.className='tp-assist';root.setAttribute('aria-hidden','true');
 root.innerHTML=`<header class="tp-head"><div class="tp-avatar"><svg viewBox="0 0 32 32" width="22" height="22"><path d="M16 4 28 26H4z" fill="none" stroke="#d7f16f" stroke-width="2.4" stroke-linejoin="round"/><circle cx="16" cy="18" r="2.6" fill="#d7f16f"/></svg></div><div class="tp-ht"><b data-t="title"></b><small data-t="sub"></small></div><button type="button" class="tp-x" data-act="close" aria-label="${tpL('close')}">×</button></header>
 <div class="tp-tabs"><button type="button" data-tab="chat" class="on" data-t="tabChat"></button><button type="button" data-tab="browse" data-t="tabBrowse"></button><label class="tp-lvl"><span data-t="lvl"></span><select id="tp-lvl"><option value="auto"></option><option value="simple"></option><option value="pro"></option></select></label></div>
 <div class="tp-body"><div class="tp-log" id="tp-log" aria-live="polite"></div><div class="tp-browse" id="tp-browse" hidden></div></div>
 <form class="tp-form" id="tp-form"><button type="button" class="tp-new" data-act="clear" data-t-title="clear">↺</button><input id="tp-in" autocomplete="off" maxlength="500"><button type="submit" class="tp-send" aria-label="${tpL('send')}">➤</button></form>`;
 document.body.appendChild(root);log=root.querySelector('#tp-log');input=root.querySelector('#tp-in');browseEl=root.querySelector('#tp-browse');
 root.querySelector('#tp-form').addEventListener('submit',e=>{e.preventDefault();const v=input.value.trim();if(!v)return;input.value='';onUser(v)});
 root.addEventListener('click',onClick);
 const sel=root.querySelector('#tp-lvl');sel.value=S.lvl;sel.addEventListener('change',()=>{S.lvl=sel.value;save()});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&root.classList.contains('open'))toggle(false)});
 refreshUI();
 if(S.hist.length)S.hist.forEach(m=>render(m,false));
}
function refreshUI(){if(!root)return;{const f=document.getElementById('tp-fab');if(f){f.setAttribute('aria-label',T('open'));f.title=T('open')}}root.querySelectorAll('[data-t]').forEach(el=>el.textContent=T(el.dataset.t));root.querySelector('[data-t-title]').title=T('clear');input.placeholder=T('ph');const o=root.querySelectorAll('#tp-lvl option');o[0].textContent=T('auto');o[1].textContent=T('simple');o[2].textContent=T('pro');root.dir=['ar','ur'].includes(uiLang())?'rtl':'ltr';if(!browseEl.hidden)renderBrowse();document.getElementById('tp-fab')?.setAttribute('aria-label',T('open'))}
function toggle(open){root.classList.toggle('open',open);root.setAttribute('aria-hidden',String(!open));document.getElementById('tp-fab').classList.toggle('hide',open);if(open){if(!S.hist.length)greet();setTimeout(()=>input.focus(),60);log.scrollTop=log.scrollHeight}}
function voice(){return S.dialect||'msa'}
function greet(){const l=siteLang();let text;
 if(l==='ar')text=(S.profile.name?AR_VOICE[voice()].back.replace('{n}',S.profile.name):AR_VOICE[voice()].hello);
 else text={en:'Hi 👋 I’m the Trigpoint Studio assistant. Ask me about prices, discounts, activation or anything inside the apps.',ur:'السلام علیکم 👋 میں Trigpoint Studio کا اسسٹنٹ ہوں۔ قیمت، رعایت، ایکٹیویشن یا ایپس کی کسی بھی تفصیل کے بارے میں پوچھیں۔',tr:'Merhaba 👋 Ben Trigpoint Studio asistanıyım. Fiyat, indirim, etkinleştirme veya uygulamalar hakkında her şeyi sorun.',fr:'Bonjour 👋 Je suis l’assistant Trigpoint Studio. Posez-moi vos questions sur les prix, remises, l’activation ou les applis.',de:'Hallo 👋 Ich bin der Trigpoint-Studio-Assistent. Fragen Sie nach Preisen, Rabatten, Aktivierung oder Details der Apps.',es:'Hola 👋 Soy el asistente de Trigpoint Studio. Pregúntame por precios, descuentos, activación o lo que quieras de las apps.'}[l];
 bot(text,{chips:starterChips(l)})}
function starterChips(l){const ctx=ctxApp();const r=(window.REGION&&REGION.info())||{};const PMPL=['tr','de','fr','es'].includes(l);const ids=ctx?{'waypoint107':['wp_what','price',r.lic||'wp_countries','trial'],'benchmark-gisp':['gisp_what','gisp_exam','price','trial'],'baseline-pmp':['pmp_what','pmp_content','price','trial']}[ctx]:PMPL?['pmp_what','pmp_langs','bundle','pay']:['which','bundle',r.pay||'pay',r.lic||'trial'];
 const kb=KB.t[l]||KB.t.en;return ids.map(id=>({t:kb[id][0],q:id})).concat([{t:T('start',l),act:'order'}])}
function bot(text,o={}){const m={r:'b',t:text,o,ts:Date.now()};S.hist.push(m);save();render(m,true)}
function user(text){const m={r:'u',t:text,ts:Date.now()};S.hist.push(m);save();render(m,true)}
function md(t){return esc(t).replace(/\n/g,'<br>').replace(/(https?:\/\/[^\s<]+|uas\.gaca\.gov\.sa)/g,u=>`<a href="${u.startsWith('http')?u:'https://'+u}" target="_blank" rel="noopener">${u}</a>`)}
function render(m,anim){const d=document.createElement('div');d.className='tp-msg '+(m.r==='u'?'me':'bot')+(anim?' in':'');let h=`<div class="tp-bubble">${md(m.t)}</div>`;const o=m.o||{};
 if(o.img)h+=`<img class="tp-img" src="${(/^(https?:|\/)/.test(o.img)?'':'/')+o.img}" alt="" loading="lazy">`;
 if(o.html)h+=o.html;
 if(o.chips&&o.chips.length)h+=`<div class="tp-chips">${o.chips.map(c=>`<button type="button" class="tp-chip${c.act?' act':''}" ${c.q?`data-q="${esc(c.q)}"`:''} ${c.act?`data-act="${c.act}"`:''} ${c.v?`data-v="${esc(c.v)}"`:''}>${esc(c.t)}</button>`).join('')}</div>`;
 d.innerHTML=h;log.appendChild(d);log.scrollTop=log.scrollHeight}

/* ---------- conversation logic ---------- */
let FLOW=null; // order flow state
function onUser(text){user(text);const l=detectLang(text);if(l==='ar'){const d=detectDialect(text);if(d){S.dialect=d;S.dialectFromUser=1}}S.lastLang=l;
 appsIn(text).forEach(a=>S.interest[a]=(S.interest[a]||0)+1);S.lastText=text;if(LANGS7.includes(l)&&l!==S.lang&&text.length>3){S.lang=l;refreshUI()}save();
 setTimeout(()=>{if(FLOW)return flowInput(text,l);respond(text,l)},260)}
function respond(text,l){
 const n=normAr(text.toLowerCase().trim());const lvl=detectLevel(text);
 // small talk & intents
 if(/^(السلام عليكم|سلام عليكم|السلام|assalam|salam|asalam)/.test(n)){return bot(l==='ar'?AR_VOICE[voice()].salam:l==='ur'?'وعلیکم السلام 🌷 فرمائیے، کیا پوچھنا ہے؟':'Wa alaikum assalam 🌷 How can I help?',{chips:starterChips(KB.t[l]?l:'en').slice(0,3)})}
 const GRE=/^(اهلا|هلا|مرحبا|هاي|صباح الخير|مساء الخير|صباح|مساء|hi|hello|hey|bonjour|salut|coucou|hallo|hola|buenas|merhaba|selam|السلام عليكم)[\s,،!.؟?]*/;
 const rest=n.replace(GRE,'').replace(/[\s,،!.؟?]+/g,' ').trim();
 if(GRE.test(n)&&rest.length>=3){S.greeted=1;return respond(text.replace(/^\S+[\s,،!.]*/,'').trim()||text,l)}
 if(GRE.test(n)&&rest.length<3){return bot(l==='ar'?AR_VOICE[voice()].greet:{ur:'خوش آمدید 🌷 فرمائیے؟',en:'Hello! 🌷 What would you like to know?',fr:'Bonjour ! 🌷 Que voulez-vous savoir ?',de:'Hallo! 🌷 Was möchten Sie wissen?',es:'¡Hola! 🌷 ¿Qué quieres saber?',tr:'Merhaba! 🌷 Ne öğrenmek istersiniz?'}[l]||'Hello!',{chips:starterChips(KB.t[l]?l:'en').slice(0,4)})}
 if(/(شكرا|متشكر|تسلم|مشكور|يعطيك العافيه|جزاك الله|thank|thanks|merci|danke|gracias|teşekkür|sağol|شکریہ)/.test(n)&&n.length<40){return bot(l==='ar'?AR_VOICE[voice()].thanks:T('thanks',l))}
 if(/(اشتري|اشترى|اطلب|احجز|ابغي اشتري|ابي اشتري|عايز اشتري|عاوز اشتري|ادفع دلوقتي|خلاص هشتري|buy now|i want to buy|order now|place an order|purchase now|acheter|kaufen|comprar|satın al|خریدنا)/.test(n)){return startOrder(l,appsIn(text))}
 if(/(كلم|اكلم|اتكلم مع|موظف|خدمه العملاء|خدمة العملاء|صاحب التطبيق|المطور|بشري|انسان|human|agent|real person|developer|talk to someone|parler à|mitarbeiter|hablar con)/.test(n)){S.missed.push(text);save();return bot(T('human',l),{chips:[{t:T('sendWA',l),act:'handoff'},{t:T('start',l),act:'order'}]})}
 // buying intents first: price / discount / code / currency (short questions)
 let lang=KB.t[l]?l:'en';
 if(n.length<90){const forced=intent(n);if(forced)return answer(forced,lang,lvl,[])}
 // knowledge search
let res=search(text,lang);
 if((!res.length||res[0].score<4)&&lang!=='en'){const r2=search(text,'en');if(r2.length&&(!res.length||r2[0].score>res[0].score*1.3))res=r2.map(r=>({...r,fromEn:true}))}
 if(!res.length||res[0].score<2.2){S.missed.push(text);save();const sug=(res.slice(0,3)).map(r=>({t:titleOf(r.id,lang),q:r.id}));return bot(T('notSure',l),{chips:sug.concat([{t:T('askOwner',l),act:'handoff'}])})}
 const top=res[0];answer(top.id,lang,lvl,res)}
function intent(n){
 const toks=n.split(/[^\p{L}\p{N}]+/u).filter(Boolean);const W=w=>toks.includes(w);const PRICE={test:x=>['بكام','بكم','كام','كامه','بكامه'].some(W)||/(سعر|اسعار|ثمن|تكلف|يكلف|فلوس|price|cost|how much|prix|combien|preis|kostet|precio|cuanto|cuánto|fiyat|kaç|قيمت|کتنے|کتنی)/.test(x)};
 const DISC=/(خصم|تخفيض|كود|كوبون|ارخص|اقل|discount|code|coupon|promo|cheaper|lower|remise|réduction|rabatt|gutschein|descuento|indirim|رعايت|رعایت)/;
 const CUR_SA=/(ريال|riyal|\bsar\b)/,CUR_EG=/(جنيه|جنية|pound|\begp\b|مصري)/;
 const PAYW=/(ادفع|الدفع|دفع|pay|payment|paiement|zahlung|bezahl|pago|pagar|odeme|ödeme|ادائيگي|ادائیگی)/;
 if((PAYW.test(n)||PRICE.test(n))&&CUR_SA.test(n))return'pay_sa';
 if((PAYW.test(n)||PRICE.test(n))&&CUR_EG.test(n))return'pay_eg';
 if(DISC.test(n)){if(/(كود|كوبون|code|coupon|promo|gutschein|código|kod)/.test(n))return'codes';if(/(اكثر|زياده|زيادة|ارخص|اقل|تفاوض|فاصل|more|cheaper|lower|negoti|best price|شركه|شركة|فريق|company|team)/.test(n))return'negotiate';return'bundle'}
 if(PRICE.test(n)&&!/(الفرق|difference|unterschied|diferencia|différence)/.test(n))return'price';
 return''}
function titleOf(id,l){if(id.startsWith('g:')){const [,app,i]=id.split(':');const g=((window.GUIDES||{})[app]||{});const st=(g[l]||g.ar||g.en||[])[+i];return st?st.t:id}return((KB.t[l]||KB.t.en)[id]||KB.t.en[id])[0]}
function entry(id,l){if(id.startsWith('g:')){const [,app,i]=id.split(':');const g=((window.GUIDES||{})[app]||{});const st=(g[l]||g.ar||g.en||[])[+i];if(!st)return null;const body=[st.d,...(st.pts||[]).map(x=>'• '+x)].filter(Boolean).join('\n');return{q:st.t,s:(st.d||(st.pts||[]).join(' ')),p:body+(st.tip?'\n💡 '+st.tip:''),app,cat:'guide',img:st.img,rel:[]}}
 const v=(KB.t[l]||KB.t.en)[id]||KB.t.en[id];const m=KB.meta[id];return{q:v[0],s:v[2],p:v[3],app:m[0],cat:m[1],rel:m[2]}}
function answer(id,l,lvl,res){const e=entry(id,l);if(!e)return;if(!S.asked.includes(id))S.asked.push(id);if(e.app!=='all')S.interest[e.app]=(S.interest[e.app]||0)+1;save();
 let text=lvl==='pro'?e.p:e.s;
 // context: specific price for the app in view or mentioned
 if(id==='price'){const a=appsIn(S.hist.slice(-1)[0]?.t||'')[0]||ctxApp();if(a)text=T('appPrice',l).replace('{app}',APP_NAME[a]).replace('{price}',fmt(PRICE[a]))+'\n\n'+text}
 // upsell: show the bundle saving when one app is in focus
 if(['price','bundle','negotiate','codes','pay','pay_sa','pay_eg'].includes(id)){const tip=upsell(l);if(tip)text+='\n\n'+tip}
 // mirror the visitor's voice: Arabic dialect (Egyptian / Saudi) or casual/formal tone in other languages
 if(l==='ar'&&lvl==='simple'&&S.dialect){const v=AR_VOICE[S.dialect];text=pick(v.pre)+text+pick(v.post)}
 else if(l!=='ar'&&TONE[l]&&S.lastText){const tn=TONE[l][toneOf(S.lastText,l)];if(lvl==='simple'||tn===TONE[l].f)text=pick(tn.pre)+text+pick(tn.post)}
 const rel=(e.rel||[]).filter(r=>KB.meta[r]).slice(0,3).map(r=>({t:titleOf(r,l),q:r}));
 const alt=(res||[]).slice(1,4).filter(r=>r.id!==id&&!rel.some(x=>x.q===r.id)&&r.score>res[0].score*.6).slice(0,1).map(r=>({t:titleOf(r.id,l),q:r.id}));
 const chips=rel.concat(alt);const hot=['price','bundle','pay','pay_sa','pay_eg','codes','negotiate','activate','trial','which'].includes(id)||Object.values(S.interest).some(v=>v>=2);
 if(id==='pay_eg')chips.unshift({t:EGT('show',l),act:'egPay'});
 if(hot)chips.push({t:T('start',l),act:'order'});
 bot(text,{chips,img:lvl==='pro'&&e.img?e.img:''})}
function upsell(l){const inCart=(typeof CART!=='undefined'?CART:[]);const focus=[...new Set(inCart.concat(Object.keys(S.interest).filter(k=>S.interest[k]>0)))].filter(a=>APP_IDS.includes(a));if(focus.length!==1)return'';const a=focus[0];const other=APP_IDS.filter(x=>x!==a).sort((x,y)=>PRICE[y]-PRICE[x]).find(x=>x!==a);const old=PRICE[a]+PRICE[other];const p=BUNDLE_PCT[2]||30;return T('save',l).replace('{app}',APP_NAME[other]).replace('{new}',fmt(old*(1-p/100))).replace('{old}',fmt(old)).replace('{p}',p)}

/* ---------- order flow (lead capture → WhatsApp) ---------- */
function totals(ids){const sub=ids.reduce((s,a)=>s+PRICE[a],0);const p=BUNDLE_PCT[Math.min(ids.length,3)]||0;const off=Math.round(sub*p)/100;return{sub,p,off,total:Math.round((sub-off)*100)/100}}
function appPickerHTML(sel,l){const t=totals(sel);return`<div class="tp-pick">${APP_IDS.map(a=>`<button type="button" class="tp-app${sel.includes(a)?' on':''}" data-act="toggleApp" data-v="${a}"><b>${APP_NAME[a]}</b><span>${fmt(PRICE[a])}</span></button>`).join('')}<div class="tp-tot">${sel.length?`${t.p?`<del>${fmt(t.sub)}</del> `:''}<strong>${fmt(t.total)}</strong>${t.p?` <em>−${t.p}%</em>`:''}`:'—'}</div></div>`}
function startOrder(l,apps){const inCart=(typeof CART!=='undefined'?CART.slice():[]);const fromInt=Object.entries(S.interest).sort((a,b)=>b[1]-a[1]).map(x=>x[0]).filter(a=>APP_IDS.includes(a));
 let sel=[...new Set([...(apps||[]),...inCart])];if(!sel.length&&ctxApp())sel=[ctxApp()];if(!sel.length&&fromInt[0])sel=[fromInt[0]];
 FLOW={step:'apps',l,sel,d:{...S.profile}};if(!FLOW.d.country&&window.REGION&&REGION.get()!=='other'){const ri=REGION.info();FLOW.d.country=ri.n[l]||ri.n.en}
 bot(T('pick',l),{html:appPickerHTML(sel,l),chips:[{t:T('all3',l),act:'all3'},{t:T('next',l),act:'appsNext'}]})}
function flowAsk(){const f=FLOW,l=f.l,v=(l==='ar'?AR_VOICE[voice()]:null);
 if(f.step==='dev')return bot(T('dev',l),{chips:[{t:T('both',l),act:'dev',v:'both'},{t:T('android',l),act:'dev',v:'android'},{t:T('windows',l),act:'dev',v:'windows'}]});
 if(f.step==='name'){if(f.d.name){f.step='phone';return flowAsk()}return bot(v?v.name:T('name',l))}
 if(f.step==='phone'){if(f.d.phone){f.step='country';return flowAsk()}return bot(v?v.phone.replace('{n}',f.d.name||''):T('phone',l))}
 if(f.step==='country'){if(f.d.country){f.step='note';return flowAsk()}return bot(v?v.country:T('country',l),{chips:T('countries',l).map(c=>({t:c,act:'country',v:c})).concat([{t:T('other',l),act:'countryOther'}])})}
 if(f.step==='note')return bot(T('note',l),{chips:[{t:T('skip',l),act:'skipNote'}]});
 if(f.step==='confirm')return summary()}
function flowInput(text,l){const f=FLOW;
 if(f.step==='apps'){const add=appsIn(text);if(add.length||/(اشتري|اشتريه|buy|order|اطلب)/.test(normAr(text))){add.forEach(x=>{if(!f.sel.includes(x))f.sel.push(x)});return bot(T('pick',f.l),{html:appPickerHTML(f.sel,f.l),chips:[{t:T('all3',f.l),act:'all3'},{t:T('next',f.l),act:'appsNext'}]})}}
 if(f.step==='name'){f.d.name=text.slice(0,60);f.step='phone';return flowAsk()}
 if(f.step==='phone'){const dg=text.replace(/[^\d+]/g,'').replace(/^00/,'+');const digits=dg.replace(/\D/g,'');if(digits.length<8||digits.length>15)return bot(T('phoneBad',f.l));f.d.phone=(dg.startsWith('+')?'+':'+')+digits;f.step='country';return flowAsk()}
 if(f.step==='country'){f.d.country=text.slice(0,40);f.step='note';return flowAsk()}
 if(f.step==='note'){f.d.note=text.slice(0,400);f.step='confirm';return flowAsk()}
 FLOW=null;respond(text,l)}
function summary(){const f=FLOW,l=f.l,t=totals(f.sel);S.profile={name:f.d.name,phone:f.d.phone,country:f.d.country};save();
 if(typeof CART!=='undefined'){CART.length=0;f.sel.forEach(a=>CART.push(a));try{localStorage.setItem('yas-cart',JSON.stringify(CART))}catch{};if(typeof refreshCartUI==='function')refreshCartUI()}
 const devTxt=T(f.d.dev||'both',l);
 const rows=[[T('apps',l),f.sel.map(a=>`${APP_NAME[a]} (${fmt(PRICE[a])})`).join(' + ')],...(t.p?[[T('bundle',l),`−${t.p}% (−${fmt(t.off)})`]]:[]),[T('total',l),fmt(t.total)],[T('devices',l),devTxt],[T('nm',l),f.d.name],[T('ph2',l),f.d.phone],[T('ct',l),f.d.country],...(f.d.note?[[T('nt',l),f.d.note]]:[])];
 const html=`<div class="tp-sum"><b>${T('sum',l)}</b>${rows.map(r=>`<div><span>${esc(r[0])}</span><strong>${esc(r[1])}</strong></div>`).join('')}</div>`;
 bot(l==='ar'?AR_VOICE[voice()].consent:T('consent',l),{html,chips:[{t:T('sendWA',l),act:'sendWA'},{t:T('sendMail',l),act:'sendMail'},{t:T('edit',l),act:'order'}]})}
const LANG_NAME={ar:'العربية',en:'English',ur:'اردو',tr:'Türkçe',fr:'Français',de:'Deutsch',es:'Español'};
function ownerMessage(f){const ar=['ar','ur'].includes(f?f.l:uiLang());const l=f?f.l:uiLang();const sel=f?f.sel:[];const t=totals(sel);const d=f?f.d:S.profile;
 const asked=S.asked.slice(-10).map(id=>titleOf(id,ar?'ar':'en'));const missed=S.missed.slice(-5);
 const style=(S.lvl==='auto'?'':'')+({eg:ar?'لهجة مصرية':'Egyptian Arabic',sa:ar?'لهجة سعودية/خليجية':'Saudi/Gulf Arabic'}[S.dialect]||'');
 const L=ar?{h:'🟢 عميل جديد من مساعد موقع Trigpoint Studio',n:'الاسم',p:'الهاتف',c:'الدولة',lg:'لغة العميل',a:'يريد شراء',s:'المجموع',b:'خصم الباقة',t:'الإجمالي',dv:'الأجهزة',q:'سأل عن',m:'أسئلة لم يجد لها إجابة',nt:'ملاحظة العميل',e:'أرجو إرسال طرق الدفع المتاحة. شكراً.',x:'يريد التحدث مع صاحب التطبيق'}:{h:'🟢 New customer from the Trigpoint Studio site assistant',n:'Name',p:'Phone',c:'Country',lg:'Customer language',a:'Wants to buy',s:'Subtotal',b:'Bundle discount',t:'Total',dv:'Devices',q:'Asked about',m:'Questions without an answer',nt:'Customer note',e:'Please send the available payment methods. Thank you.',x:'Wants to talk to the developer'};
 const lines=[L.h,''];if(d.name)lines.push(`${L.n}: ${d.name}`);if(d.phone)lines.push(`${L.p}: ${d.phone}`);if(d.country)lines.push(`${L.c}: ${d.country}`);lines.push(`${L.lg}: ${LANG_NAME[l]||l}${style?' — '+style:''}`);
 if(sel.length){lines.push('',`${L.a}: ${sel.map(a=>`${APP_NAME[a]} ($${PRICE[a]})`).join(' + ')}`,`${L.s}: ${fmt(t.sub)}`);if(t.p)lines.push(`${L.b} ${t.p}%: −${fmt(t.off)}`);lines.push(`${L.t}: ${fmt(t.total)}`,`${L.dv}: ${T(d.dev||'both',l)}`);const ri=window.REGION&&REGION.info();if(ri&&ri.cur&&ri.cur!=='USD')lines.push((ar?'العملة المتوقعة للدفع: ':'Expected payment currency: ')+ri.cur)}else lines.push('',L.x);
 if(asked.length)lines.push('',`${L.q}: ${asked.join('، ')}`);if(missed.length)lines.push(`${L.m}: ${missed.join(' | ')}`);if(d.note)lines.push(`${L.nt}: ${d.note}`);lines.push('',L.e);return lines.join('\n')}
function sendTo(via,f){const msg=ownerMessage(f);if(via==='wa')window.open(`https://wa.me/${OWNER_WA}?text=${encodeURIComponent(msg)}`,'_blank','noopener');else location.href=`mailto:${OWNER_MAIL}?subject=${encodeURIComponent('Order — Trigpoint Studio')}&body=${encodeURIComponent(msg)}`;S.sent=(S.sent||0)+1;save();bot(T('done',f?f.l:uiLang()))}

/* ---------- clicks ---------- */
function onClick(e){const b=e.target.closest('button,[data-act]');if(!b||!root.contains(b))return;const act=b.dataset.act,l=(FLOW&&FLOW.l)||S.lastLang||siteLang();
 if(b.dataset.tab){root.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('on',x===b));const br=b.dataset.tab==='browse';browseEl.hidden=!br;log.hidden=br;root.querySelector('#tp-form').hidden=br;if(br)renderBrowse();return}
 if(b.dataset.q&&!act){const id=b.dataset.q;const lang=KB.t[l]?l:'en';user(titleOf(id,lang));setTimeout(()=>answer(id,lang,S.lvl==='auto'?'simple':S.lvl,[]),200);return}
 switch(act){
 case'close':return toggle(false);
 case'clear':S.hist=[];S.asked=[];S.missed=[];S.interest={};FLOW=null;save();log.innerHTML='';return greet();
 case'order':return startOrder(l,[]);
 case'toggleApp':{if(!FLOW)return;const a=b.dataset.v;FLOW.sel=FLOW.sel.includes(a)?FLOW.sel.filter(x=>x!==a):FLOW.sel.concat(a);const box=b.closest('.tp-msg');box.querySelector('.tp-pick').outerHTML=appPickerHTML(FLOW.sel,FLOW.l);return}
 case'all3':{if(!FLOW)return;FLOW.sel=APP_IDS.slice();const box=b.closest('.tp-msg');box.querySelector('.tp-pick').outerHTML=appPickerHTML(FLOW.sel,FLOW.l);return}
 case'appsNext':{if(!FLOW)return;if(!FLOW.sel.length)return bot(T('choose',FLOW.l));user(FLOW.sel.map(a=>APP_NAME[a]).join(' + '));FLOW.step='dev';return flowAsk()}
 case'dev':{if(!FLOW)return;FLOW.d.dev=b.dataset.v;user(b.textContent);FLOW.step='name';return flowAsk()}
 case'country':{if(!FLOW)return;FLOW.d.country=b.dataset.v;user(b.dataset.v);FLOW.step='note';return flowAsk()}
 case'countryOther':return input.focus();
 case'skipNote':{if(!FLOW)return;user(b.textContent);FLOW.step='confirm';return flowAsk()}
 case'sendWA':return sendTo('wa',FLOW);
 case'sendMail':return sendTo('mail',FLOW);
 case'handoff':return sendTo('wa',null);
 case'egPay':{user(b.textContent);return egPay(l)}
 case'egInsta':{user(b.textContent);return bot(EGT('ipMsg',l),{chips:[{t:EGT('receipt',l),act:'egReceipt'}]})}
 case'egReceipt':return window.open(`https://wa.me/${OWNER_WA}?text=${encodeURIComponent(EGT('receiptMsg',l))}`,'_blank','noopener');
 }}

/* ---------- browse all questions ---------- */
function renderBrowse(filter=''){const l=siteLang(),lang=KB.t[l]?l:'en',kb=KB.t[lang];const groups=[['all',T('general')],...APP_IDS.map(a=>[a,APP_NAME[a]])];const f=normAr(filter.toLowerCase());
 let h=`<input class="tp-bsearch" id="tp-bs" placeholder="${esc(T('search'))}" value="${esc(filter)}">`;
 for(const [app,label] of groups){const ids=Object.keys(KB.meta).filter(id=>KB.meta[id][0]===app);const cats=[...new Set(ids.map(id=>KB.meta[id][1]))];
  const items=ids.filter(id=>!f||normAr((kb[id][0]+' '+kb[id][1]+' '+kb[id][2]).toLowerCase()).includes(f));
  const G=((window.GUIDES||{})[app]||{});const gl=G[lang]||(lang==='ur'?G.ar:null)||G.en||[];const gItems=app==='all'?[]:gl.map((s,i)=>({i,s})).filter(x=>!f||normAr((x.s.t+' '+(x.s.d||'')).toLowerCase()).includes(f));
  if(!items.length&&!gItems.length)continue;h+=`<div class="tp-group"><h4>${esc(label)}</h4>`;
  for(const c of cats){const its=items.filter(id=>KB.meta[id][1]===c);if(!its.length)continue;h+=`<p class="tp-cat">${esc(T('cats')[c]||c)}</p>`+its.map(id=>`<details><summary>${esc(kb[id][0])}</summary><div class="tp-ans"><p>${md(kb[id][2])}</p><details class="tp-more"><summary>${esc(T('pro'))}</summary><p>${md(kb[id][3])}</p></details></div></details>`).join('')}
  if(gItems.length)h+=`<p class="tp-cat">${esc(T('cats').guide)}</p>`+gItems.map(({s})=>`<details><summary>${esc(s.t)}</summary><div class="tp-ans"><p>${md([s.d,...(s.pts||[]).map(x=>'• '+x)].filter(Boolean).join('\n'))}</p>${s.tip?`<p class="tp-tip">💡 ${esc(s.tip)}</p>`:''}</div></details>`).join('');
  h+='</div>'}
 browseEl.innerHTML=h;const bs=browseEl.querySelector('#tp-bs');bs.addEventListener('input',()=>{const v=bs.value;renderBrowse(v);const n=browseEl.querySelector('#tp-bs');n.focus();n.setSelectionRange(v.length,v.length)})}

/* ---------- boot ---------- */
function boot(){if(!window.KB)return;if(!S.dialect&&window.REGION){const d=REGION.info().dial;if(d)S.dialect=d}document.addEventListener('regionchange',()=>{const d=REGION.info().dial;if(d&&!S.dialectFromUser)S.dialect=d;save()});build();
 if(typeof setLanguage==='function'){const _s=setLanguage;window.setLanguage=setLanguage=function(a,b){_s(a,b);S.lang='';refreshUI()}}
 document.addEventListener('click',e=>{const a=e.target.closest('[data-open-assistant]');if(a){e.preventDefault();toggle(true)}});
 if(location.hash==='#assistant')toggle(true)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
window.TPAssistant={open:()=>toggle(true),state:()=>S,_detect:{detectLang,detectDialect,detectLevel,appsIn}};
})();
