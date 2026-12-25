/* Trigpoint Studio: in-app help assistant + feedback (works offline).
   Needs, loaded before it: minisearch.min.js (MIT, see minisearch-LICENSE.txt) and tp-help-data.js (built by app-help/build.py).
   Use:  TPHelp.open({ lang:'ar', version:'1.0.0', platform:'android', deviceId:'ABCD-1234', whatsapp:'+20 111 903 4758',
                       email:'info@trigpointstudio.com', onBuy: () => go('buy'), openUrl: url => ..., hideBuy: false })
   hideBuy: true for a store build that may not point to outside payment (Google Play): the buying and Egypt-payment answers are left out.
   Every option is optional. Answers come only from the written questions and answers in tp-help-data.js: nothing is made up,
   and nothing leaves the device except what the user chooses to send (a WhatsApp/e-mail message, or the rating form). */
(function () {
'use strict';
const D = window.TPHELP_DATA;
if (!D) { console.warn('TPHelp: tp-help-data.js is missing'); return; }
const ENDPOINT_DEFAULT = 'https://count.trigpointstudio.com/feedback';
const SKEY = 'tphelp:' + D.app;
const RTL = ['ar', 'ur'];
const UI = {
 ar: { title: 'مساعد ' + D.name, sub: 'يجيب فوراً، حتى دون إنترنت', ph: 'اكتب سؤالك هنا…', send: 'إرسال', close: 'إغلاق',
   hello: 'أهلاً بك 👋 أنا مساعد ' + D.name + '. اسألني عن التفعيل أو نقل الترخيص أو أي شيء في التطبيق.',
   notSure: 'لست متأكداً أنني فهمت سؤالك. هل تقصد أحد هذه الأسئلة؟ وإن لم يكن، فراسلنا مباشرة.', more: 'تفاصيل أكثر', less: 'أقل', related: 'أسئلة قريبة',
   contact: 'راسلنا', wa: 'واتساب', mail: 'البريد', rate: 'قيّم المساعد', rateTitle: 'رأيك يهمنا', rateQ: 'ما الذي ينقص أو يحتاج إلى تحسين؟ (اختياري)',
   contactOpt: 'بريدك أو رقمك إن أردت أن نرد عليك (اختياري)', incMissed: 'أرسل الأسئلة التي لم أجد لها إجابة ({n})', sendFb: 'إرسال التقييم',
   fbSent: 'وصلنا تقييمك، شكراً لك 🌟', fbQueued: 'حُفظ تقييمك، وسيُرسل عند عودة الاتصال بالإنترنت. شكراً لك 🌟',
   fbConsent: 'يُرسل التقييم والملاحظة إلى Trigpoint Studio مع اسم التطبيق ونسخته ونوع الجهاز ولغة الواجهة، دون رقم الجهاز.', incDevice: 'أضف رقم جهازي إلى الرسالة (يسرّع التفعيل)',
   buyBtn: 'افتح صفحة الشراء', askRate: 'هل أفادك المساعد؟ قيّمه في 10 ثوانٍ', starsNeeded: 'اختر عدد النجوم أولاً.',
   msgHead: 'السلام عليكم، لدي سؤال عن {app} (الإصدار {v}، {p}):', msgDev: 'رقم الجهاز: {d}', top: 'أسئلة شائعة' },
 en: { title: D.name + ' assistant', sub: 'Instant answers, even offline', ph: 'Type your question…', send: 'Send', close: 'Close',
   hello: 'Hi 👋 I’m the ' + D.name + ' assistant. Ask me about activation, moving your license or anything in the app.',
   notSure: 'I’m not sure I understood. Did you mean one of these? If not, contact us directly.', more: 'More detail', less: 'Less', related: 'Related questions',
   contact: 'Contact us', wa: 'WhatsApp', mail: 'Email', rate: 'Rate the assistant', rateTitle: 'Your opinion matters', rateQ: 'What is missing or could be better? (optional)',
   contactOpt: 'Your email or phone if you’d like a reply (optional)', incMissed: 'Send the questions I couldn’t answer ({n})', sendFb: 'Send rating',
   fbSent: 'Thanks, we got your rating 🌟', fbQueued: 'Saved. It will be sent as soon as you’re online. Thank you 🌟',
   fbConsent: 'Your rating and note go to Trigpoint Studio with the app’s name and version, device type and interface language, without your device ID.', incDevice: 'Add my device ID to the message (speeds up activation)',
   buyBtn: 'Open the purchase page', askRate: 'Did the assistant help? Rate it in 10 seconds', starsNeeded: 'Please pick the stars first.',
   msgHead: 'Hello, I have a question about {app} (version {v}, {p}):', msgDev: 'Device ID: {d}', top: 'Popular questions' },
 ur: { title: D.name + ' اسسٹنٹ', sub: 'فوری جواب، انٹرنیٹ کے بغیر بھی', ph: 'اپنا سوال لکھیں…', send: 'بھیجیں', close: 'بند کریں',
   hello: 'السلام علیکم 👋 میں ' + D.name + ' کا اسسٹنٹ ہوں۔ ایکٹیویشن، لائسنس منتقلی یا ایپ کی کسی بھی چیز کے بارے میں پوچھیں۔',
   notSure: 'شاید میں ٹھیک نہیں سمجھا۔ کیا آپ کا مطلب ان میں سے کوئی ہے؟ ورنہ ہم سے براہِ راست رابطہ کریں۔', more: 'مزید تفصیل', less: 'کم', related: 'متعلقہ سوالات',
   contact: 'رابطہ کریں', wa: 'WhatsApp', mail: 'ای میل', rate: 'اسسٹنٹ کو ریٹ کریں', rateTitle: 'آپ کی رائے اہم ہے', rateQ: 'کیا کمی ہے یا کیا بہتر ہو سکتا ہے؟ (اختیاری)',
   contactOpt: 'جواب چاہیں تو اپنا ای میل یا نمبر (اختیاری)', incMissed: 'وہ سوال بھی بھیجیں جن کا جواب نہیں ملا ({n})', sendFb: 'ریٹنگ بھیجیں',
   fbSent: 'شکریہ، آپ کی ریٹنگ مل گئی 🌟', fbQueued: 'محفوظ ہو گئی۔ انٹرنیٹ آتے ہی بھیج دی جائے گی۔ شکریہ 🌟',
   fbConsent: 'آپ کی ریٹنگ اور نوٹ ایپ کے نام، ورژن، آلے کی قسم اور زبان کے ساتھ Trigpoint Studio کو جاتے ہیں، ڈیوائس آئی ڈی کے بغیر۔', incDevice: 'پیغام میں میرا ڈیوائس آئی ڈی شامل کریں (ایکٹیویشن تیز ہوتی ہے)',
   buyBtn: 'خریداری کا صفحہ کھولیں', askRate: 'کیا اسسٹنٹ نے مدد کی؟ 10 سیکنڈ میں ریٹ کریں', starsNeeded: 'پہلے ستارے منتخب کریں۔',
   msgHead: 'السلام علیکم، {app} کے بارے میں سوال ہے (ورژن {v}، {p}):', msgDev: 'ڈیوائس آئی ڈی: {d}', top: 'عام سوالات' },
 tr: { title: D.name + ' asistanı', sub: 'Anında yanıt, internetsiz bile', ph: 'Sorunuzu yazın…', send: 'Gönder', close: 'Kapat',
   hello: 'Merhaba 👋 Ben ' + D.name + ' asistanıyım. Etkinleştirme, lisans taşıma veya uygulamadaki her şeyi sorabilirsiniz.',
   notSure: 'Tam anlayamadım. Bunlardan birini mi kastettiniz? Değilse bize doğrudan yazın.', more: 'Daha fazla ayrıntı', less: 'Daha az', related: 'İlgili sorular',
   contact: 'Bize yazın', wa: 'WhatsApp', mail: 'E-posta', rate: 'Asistanı değerlendirin', rateTitle: 'Görüşünüz önemli', rateQ: 'Eksik olan ya da daha iyi olabilecek ne var? (isteğe bağlı)',
   contactOpt: 'Yanıt isterseniz e-posta veya telefonunuz (isteğe bağlı)', incMissed: 'Yanıt bulamadığım soruları da gönder ({n})', sendFb: 'Değerlendirmeyi gönder',
   fbSent: 'Teşekkürler, değerlendirmeniz bize ulaştı 🌟', fbQueued: 'Kaydedildi. İnternete bağlanınca gönderilecek. Teşekkürler 🌟',
   fbConsent: 'Puanınız ve notunuz uygulama adı ve sürümü, cihaz türü ve arayüz diliyle Trigpoint Studio’ya gider; cihaz kimliği gönderilmez.', incDevice: 'Mesaja cihaz kimliğimi ekle (etkinleştirmeyi hızlandırır)',
   buyBtn: 'Satın alma sayfasını aç', askRate: 'Asistan yardımcı oldu mu? 10 saniyede değerlendirin', starsNeeded: 'Önce yıldızları seçin.',
   msgHead: 'Merhaba, {app} hakkında bir sorum var (sürüm {v}, {p}):', msgDev: 'Cihaz kimliği: {d}', top: 'Sık sorulanlar' },
 fr: { title: 'Assistant ' + D.name, sub: 'Réponse immédiate, même hors ligne', ph: 'Écrivez votre question…', send: 'Envoyer', close: 'Fermer',
   hello: 'Bonjour 👋 Je suis l’assistant de ' + D.name + '. Posez-moi vos questions sur l’activation, le transfert de licence ou l’application.',
   notSure: 'Je ne suis pas sûr d’avoir compris. Vouliez-vous dire l’une de ces questions ? Sinon, contactez-nous directement.', more: 'Plus de détails', less: 'Moins', related: 'Questions liées',
   contact: 'Nous contacter', wa: 'WhatsApp', mail: 'E-mail', rate: 'Évaluer l’assistant', rateTitle: 'Votre avis compte', rateQ: 'Qu’est-ce qui manque ou pourrait être mieux ? (facultatif)',
   contactOpt: 'Votre e-mail ou téléphone si vous souhaitez une réponse (facultatif)', incMissed: 'Envoyer les questions sans réponse ({n})', sendFb: 'Envoyer l’évaluation',
   fbSent: 'Merci, nous avons reçu votre évaluation 🌟', fbQueued: 'Enregistrée. Elle sera envoyée dès que vous serez en ligne. Merci 🌟',
   fbConsent: 'Votre note et votre remarque sont envoyées à Trigpoint Studio avec le nom et la version de l’appli, le type d’appareil et la langue, sans l’identifiant de l’appareil.', incDevice: 'Ajouter l’identifiant de mon appareil (accélère l’activation)',
   buyBtn: 'Ouvrir la page d’achat', askRate: 'L’assistant vous a aidé ? Évaluez-le en 10 secondes', starsNeeded: 'Choisissez d’abord les étoiles.',
   msgHead: 'Bonjour, j’ai une question sur {app} (version {v}, {p}) :', msgDev: 'Identifiant de l’appareil : {d}', top: 'Questions fréquentes' },
 de: { title: D.name + ' Assistent', sub: 'Sofortige Antworten, auch offline', ph: 'Ihre Frage…', send: 'Senden', close: 'Schließen',
   hello: 'Hallo 👋 Ich bin der ' + D.name + ' Assistent. Fragen Sie mich zur Aktivierung, zum Lizenzumzug oder zu allem in der App.',
   notSure: 'Ich bin nicht sicher, ob ich das verstanden habe. Meinten Sie eine dieser Fragen? Sonst schreiben Sie uns direkt.', more: 'Mehr Details', less: 'Weniger', related: 'Ähnliche Fragen',
   contact: 'Kontakt', wa: 'WhatsApp', mail: 'E-Mail', rate: 'Assistent bewerten', rateTitle: 'Ihre Meinung zählt', rateQ: 'Was fehlt oder könnte besser sein? (optional)',
   contactOpt: 'Ihre E-Mail oder Telefonnummer, falls Sie eine Antwort möchten (optional)', incMissed: 'Unbeantwortete Fragen mitsenden ({n})', sendFb: 'Bewertung senden',
   fbSent: 'Danke, Ihre Bewertung ist angekommen 🌟', fbQueued: 'Gespeichert. Sie wird gesendet, sobald Sie online sind. Danke 🌟',
   fbConsent: 'Ihre Bewertung und Notiz gehen mit App-Name und Version, Gerätetyp und Sprache an Trigpoint Studio, ohne Geräte-ID.', incDevice: 'Meine Geräte-ID anhängen (beschleunigt die Aktivierung)',
   buyBtn: 'Kaufseite öffnen', askRate: 'Hat der Assistent geholfen? In 10 Sekunden bewerten', starsNeeded: 'Bitte zuerst die Sterne wählen.',
   msgHead: 'Hallo, ich habe eine Frage zu {app} (Version {v}, {p}):', msgDev: 'Geräte-ID: {d}', top: 'Häufige Fragen' },
 es: { title: 'Asistente de ' + D.name, sub: 'Respuesta inmediata, incluso sin internet', ph: 'Escribe tu pregunta…', send: 'Enviar', close: 'Cerrar',
   hello: 'Hola 👋 Soy el asistente de ' + D.name + '. Pregúntame sobre la activación, el traslado de la licencia o cualquier cosa de la app.',
   notSure: 'No estoy seguro de haberte entendido. ¿Querías decir alguna de estas? Si no, escríbenos directamente.', more: 'Más detalles', less: 'Menos', related: 'Preguntas relacionadas',
   contact: 'Contáctanos', wa: 'WhatsApp', mail: 'Correo', rate: 'Valorar el asistente', rateTitle: 'Tu opinión importa', rateQ: '¿Qué falta o podría mejorar? (opcional)',
   contactOpt: 'Tu correo o teléfono si quieres respuesta (opcional)', incMissed: 'Enviar las preguntas sin respuesta ({n})', sendFb: 'Enviar valoración',
   fbSent: 'Gracias, recibimos tu valoración 🌟', fbQueued: 'Guardada. Se enviará en cuanto tengas internet. Gracias 🌟',
   fbConsent: 'Tu valoración y tu nota llegan a Trigpoint Studio con el nombre y la versión de la app, el tipo de dispositivo y el idioma, sin el ID del dispositivo.', incDevice: 'Añadir el ID de mi dispositivo (agiliza la activación)',
   buyBtn: 'Abrir la página de compra', askRate: '¿Te ayudó el asistente? Valóralo en 10 segundos', starsNeeded: 'Elige primero las estrellas.',
   msgHead: 'Hola, tengo una pregunta sobre {app} (versión {v}, {p}):', msgDev: 'ID del dispositivo: {d}', top: 'Preguntas frecuentes' }
};

let O = {}, L = 'en', root = null, log = null, input = null, asked = 0, lastQ = '', missedThisChat = [];
const S = (() => { try { return Object.assign({ missed: [], queue: [], rated: 0 }, JSON.parse(localStorage.getItem(SKEY) || '{}')); } catch (e) { return { missed: [], queue: [], rated: 0 }; } })();
const save = () => { try { S.missed = S.missed.slice(-20); S.queue = S.queue.slice(-20); localStorage.setItem(SKEY, JSON.stringify(S)); } catch (e) {} };
const T = (k) => (UI[L] && UI[L][k]) || UI.en[k];
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const normAr = (s) => s.replace(/[ً-ٰٟـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/ی/g, 'ي').replace(/ک/g, 'ك').replace(/[ہۀ]/g, 'ه');
/* words that say nothing about the topic: without this "the app", "in" or "from" decide the answer */
const STOP = new Set(('في فين فيه من مين على علي عن الي الى انا احنا انت ايه ايش وش ازاي كيف كيفيه هل ما ماذا هو هي ده دي دا اللي الذي التي '
  + 'غير مع او و يا بس كده كدا عايز عاوز ابغي ابي ممكن لو لما عند عندي عندكم بتاع حاجه شي التطبيق تطبيق التطبيقات تطبيقات البرنامج برنامج '
  + 'the a an is are am do does did how what why can could i my me you your to of in on for it this that with and or app apps application '
  + 'le la les un une de des du est et ou mon ma je comment quoi pour dans der die das ein eine ist und oder ich wie was mein für mit '
  + 'el los las una es y o mi yo como qué que para con bir ve veya ne nasıl bu için mi mı ile کیا ہے ہیں میں کو کی کے سے اور یہ وہ').split(' ').map(w => normAr(w)));
function processTerm(term) { const t = normAr(term.toLowerCase()); if (t.length < 2 || STOP.has(t)) return null; const out = [t];
  if (/^(وال|بال|فال|كال|لل)/.test(t) && t.length > 5) out.push(t.slice(3)); else if (/^ال/.test(t) && t.length > 4) out.push(t.slice(2));
  if (/^و/.test(t) && t.length > 4) out.push(t.slice(1)); return out; }
const langOf = (l) => (D.t[l] ? l : 'en');
const IDX = {};
function index(l) {
  const key = l + (O.hideBuy ? ':play' : ''); if (IDX[key]) return IDX[key];
  if (typeof MiniSearch === 'undefined') return null;
  const ms = new MiniSearch({ fields: ['q', 'k', 's'], storeFields: ['id'], processTerm,
    searchOptions: { boost: { q: 3, k: 2, s: .6 }, fuzzy: .2, prefix: true, combineWith: 'OR' } });
  ms.addAll(Object.entries(D.t[l]).filter(([id]) => !(O.hideBuy && (id === 'buy' || id === 'pay_eg'))).map(([id, v]) => ({ id, q: v[0], k: v[1], s: v[2] })));
  return (IDX[key] = ms);
}
function search(text, l) {
  const ms = index(l); if (!ms) return [];
  return ms.search(text, { boostDocument: (id) => (D.cats[id] === 'guide' ? .85 : 1) });
}
/* in a Google Play build (hideBuy) some answers have a version with no word about paying or ordering */
const entry = (id, l) => { const v = (D.t[l] || {})[id] || D.t.en[id]; if (!v) return v;
  const pl = O.hideBuy && D.play && ((D.play[l] || {})[id] || (!D.t[l] && (D.play.en || {})[id]));
  return { id, q: v[0], s: pl ? pl[0] : v[2], p: pl ? pl[1] : v[3] }; };

/* ---------- styles (scoped, injected once) ---------- */
const CSS = `.tph{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:flex-end;justify-content:center;background:rgba(10,20,30,.45);font:15px/1.55 system-ui,-apple-system,"Segoe UI",Tahoma,sans-serif}
.tph[hidden]{display:none}
.tph-box{width:100%;max-width:520px;height:min(92vh,720px);background:#fff;color:#14202b;border-radius:18px 18px 0 0;display:flex;flex-direction:column;box-shadow:0 -10px 40px rgba(0,0,0,.25);overflow:hidden}
@media(min-width:700px){.tph{align-items:center}.tph-box{border-radius:18px}}
@media(prefers-color-scheme:dark){.tph-box{background:#16202a;color:#e8eef3}.tph-b{background:#223140!important;color:#e8eef3!important}.tph-in{background:#0f1820!important;color:#e8eef3!important;border-color:#33465a!important}.tph-chip{background:#1d2b38!important;color:#cfe3f3!important;border-color:#33465a!important}.tph-card{background:#1d2b38!important;border-color:#33465a!important}}
.tph-h{display:flex;align-items:center;gap:10px;padding:12px 14px;background:#0b6e7f;color:#fff}
.tph-h b{display:block;font-size:16px}.tph-h small{opacity:.85}.tph-h .tph-x{margin-inline-start:auto;background:none;border:0;color:#fff;font-size:26px;line-height:1;cursor:pointer;padding:4px 8px}
.tph-log{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}
.tph-m{max-width:88%;padding:9px 12px;border-radius:14px;white-space:pre-wrap;word-wrap:break-word}
.tph-u{align-self:flex-end;background:#0b6e7f;color:#fff;border-end-end-radius:4px}
.tph-b{align-self:flex-start;background:#eef3f6;color:#14202b;border-end-start-radius:4px}
.tph-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.tph-chip{border:1px solid #c7d6df;background:#fff;color:#0b5866;border-radius:999px;padding:5px 11px;font:inherit;font-size:13.5px;cursor:pointer;text-align:start}
.tph-chip.tph-go{background:#0b6e7f;color:#fff;border-color:#0b6e7f}
.tph-more{background:none;border:0;color:#0b6e7f;font:inherit;font-size:13.5px;padding:4px 0 0;cursor:pointer;text-decoration:underline}
.tph-foot{display:flex;gap:6px;padding:8px 12px 0;flex-wrap:wrap}
.tph-foot .tph-chip{font-size:13px}
.tph-f{display:flex;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom))}
.tph-in{flex:1;border:1px solid #c7d6df;border-radius:12px;padding:10px 12px;font:inherit;min-width:0;background:#fff;color:#14202b}
.tph-send{border:0;border-radius:12px;background:#0b6e7f;color:#fff;padding:0 16px;font:inherit;cursor:pointer}
.tph-card{border:1px solid #c7d6df;border-radius:14px;padding:12px;background:#fff;display:flex;flex-direction:column;gap:8px}
.tph-stars{display:flex;gap:4px;direction:ltr}.tph-stars button{font-size:28px;line-height:1;background:none;border:0;cursor:pointer;color:#c3ccd3;padding:0 2px}.tph-stars button.on{color:#f2a900}
.tph-card textarea,.tph-card input[type=text]{width:100%;box-sizing:border-box;border:1px solid #c7d6df;border-radius:10px;padding:8px;font:inherit;background:transparent;color:inherit}
.tph-card label{display:flex;gap:6px;align-items:flex-start;font-size:13.5px}.tph-small{font-size:12.5px;opacity:.75}`;

/* ---------- UI ---------- */
function build() {
  if (!document.getElementById('tph-css')) { const st = document.createElement('style'); st.id = 'tph-css'; st.textContent = CSS; document.head.appendChild(st); }
  root = document.createElement('div'); root.className = 'tph'; root.hidden = true; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true');
  root.innerHTML = `<div class="tph-box"><div class="tph-h"><div><b class="tph-t"></b><small class="tph-s"></small></div><button type="button" class="tph-x" data-a="close">×</button></div>
  <div class="tph-log" aria-live="polite"></div><div class="tph-foot"></div>
  <form class="tph-f"><input class="tph-in" maxlength="300" autocomplete="off"><button type="submit" class="tph-send"></button></form></div>`;
  document.body.appendChild(root);
  log = root.querySelector('.tph-log'); input = root.querySelector('.tph-in');
  root.querySelector('form').addEventListener('submit', (e) => { e.preventDefault(); const v = input.value.trim(); if (v) { input.value = ''; ask(v); } });
  root.addEventListener('click', onClick);
  root.addEventListener('mousedown', (e) => { if (e.target === root) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && root && !root.hidden) close(); });
}
function paint() {
  root.dir = RTL.includes(L) ? 'rtl' : 'ltr'; root.lang = L;
  root.querySelector('.tph-t').textContent = T('title'); root.querySelector('.tph-s').textContent = T('sub');
  root.querySelector('.tph-x').setAttribute('aria-label', T('close'));
  input.placeholder = T('ph'); root.querySelector('.tph-send').textContent = T('send');
  const f = root.querySelector('.tph-foot'); f.innerHTML = '';
  const add = (a, t) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'tph-chip'; b.dataset.a = a; b.textContent = t; f.appendChild(b); };
  if (waNum()) add('wa', '💬 ' + T('wa'));
  if (O.email) add('mail', '✉️ ' + T('mail'));
  add('rate', '⭐ ' + T('rate'));
}
function add(cls, html) { const d = document.createElement('div'); d.className = 'tph-m ' + cls; d.innerHTML = html; log.appendChild(d); log.scrollTop = log.scrollHeight; return d; }
const chips = (list) => list.length ? `<div class="tph-chips">${list.map(c => `<button type="button" class="tph-chip${c.go ? ' tph-go' : ''}" data-a="${c.a}"${c.v ? ` data-v="${esc(c.v)}"` : ''}>${esc(c.t)}</button>`).join('')}</div>` : '';
function greet() {
  const l = langOf(L);
  const own = Object.keys(D.cats).find(k => D.cats[k] === 'app' && /_what$/.test(k));
  const top = [own, 'activate', 'transfer', O.hideBuy ? '' : 'buy', 'offline'].filter(k => k && D.t[l][k]).slice(0, 5);
  add('tph-b', esc(T('hello')) + chips(top.map(id => ({ a: 'q', v: id, t: entry(id, l).q }))));
}
function ask(text) {
  lastQ = text; add('tph-u', esc(text));
  const l = langOf(L);
  let res = search(text, l);
  if ((!res.length || res[0].score < 4) && l !== 'en') { const r2 = search(text, 'en'); if (r2.length && (!res.length || r2[0].score > res[0].score * 1.3)) res = r2; }
  if (!res.length || res[0].score < 2.2) {
    S.missed.push(text.slice(0, 200)); missedThisChat.push(text); save();
    const sug = res.slice(0, 3).map(r => ({ a: 'q', v: r.id, t: entry(r.id, l).q }));
    return add('tph-b', esc(T('notSure')) + chips(sug.concat(waNum() ? [{ a: 'wa', t: '💬 ' + T('wa'), go: 1 }] : [])));
  }
  answer(res[0].id);
}
function answer(id) {
  const l = langOf(L), e = entry(id, l); if (!e) return;
  asked++;
  const rel = (D.rel[id] || []).filter(r => D.t[l][r] && !(O.hideBuy && (r === 'buy' || r === 'pay_eg'))).slice(0, 3).map(r => ({ a: 'q', v: r, t: entry(r, l).q }));
  const extra = [];
  if (id === 'buy' && typeof O.onBuy === 'function') extra.push({ a: 'buy', t: T('buyBtn'), go: 1 });
  if (asked === 3 && !S.rated) extra.push({ a: 'rate', t: '⭐ ' + T('askRate') });
  const hasMore = e.p && e.p.trim() !== e.s.trim();
  const d = add('tph-b', `<div class="tph-txt">${esc(e.s)}</div>${hasMore ? `<button type="button" class="tph-more" data-a="more">${esc(T('more'))}</button>` : ''}${chips(extra)}${rel.length ? `<div class="tph-small" style="margin-top:8px">${esc(T('related'))}</div>` + chips(rel) : ''}`);
  d.dataset.s = e.s; d.dataset.p = e.p || '';
}
function waNum() { return String(O.whatsapp || '').replace(/\D/g, ''); }
function contactText(withDev) {
  const lines = [T('msgHead').replace('{app}', D.name).replace('{v}', O.version || '?').replace('{p}', O.platform || '?')];
  if (lastQ) lines.push('', lastQ);
  if (withDev && O.deviceId) lines.push('', T('msgDev').replace('{d}', O.deviceId));
  return lines.join('\n');
}
/* same way the apps already open WhatsApp/e-mail links: a normal link with target=_blank (the Android and Windows shells send it out) */
function openUrl(u) { if (typeof O.openUrl === 'function') return O.openUrl(u);
  const a = document.createElement('a'); a.href = u; a.target = '_blank'; a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove(); }
function contactCard(via) {
  const id = 'tph-dev-' + Date.now();
  const d = add('tph-b', `<div class="tph-card">${O.deviceId ? `<label><input type="checkbox" id="${id}" checked> ${esc(T('incDevice'))}</label>` : ''}
    ${chips([{ a: 'go-' + via, t: (via === 'wa' ? '💬 ' + T('wa') : '✉️ ' + T('mail')), go: 1 }])}</div>`);
  d.querySelector('[data-a^="go-"]').dataset.dev = id;
}
function rateCard() {
  const n = S.missed.length;
  const d = add('tph-b', `<div class="tph-card"><b>${esc(T('rateTitle'))}</b><div class="tph-stars">${[1, 2, 3, 4, 5].map(i => `<button type="button" data-a="star" data-v="${i}" aria-label="${i}">★</button>`).join('')}</div>
    <textarea rows="3" maxlength="1000" placeholder="${esc(T('rateQ'))}"></textarea>
    <input type="text" maxlength="120" placeholder="${esc(T('contactOpt'))}">
    ${n ? `<label><input type="checkbox" class="tph-miss" checked> ${esc(T('incMissed').replace('{n}', n))}</label>` : ''}
    <div class="tph-small">${esc(T('fbConsent'))}</div>${chips([{ a: 'fb', t: T('sendFb'), go: 1 }])}</div>`);
  d.querySelector('.tph-card').dataset.stars = '0';
  setTimeout(() => { if (d.scrollIntoView) d.scrollIntoView({ block: "nearest" }); }, 30);
}
function onClick(e) {
  const b = e.target.closest('[data-a]'); if (!b) return;
  const a = b.dataset.a;
  if (a === 'close') return close();
  if (a === 'q') { add('tph-u', esc(b.textContent)); lastQ = b.textContent; return answer(b.dataset.v); }
  if (a === 'more') { const m = b.closest('.tph-m'), t = m.querySelector('.tph-txt'), open = b.dataset.open === '1';
    t.textContent = open ? m.dataset.s : m.dataset.p; b.dataset.open = open ? '0' : '1'; b.textContent = open ? T('more') : T('less'); return; }
  if (a === 'buy') { close(); return O.onBuy(); }
  if (a === 'wa' || a === 'mail') return contactCard(a);
  if (a === 'go-wa' || a === 'go-mail') {
    const cb = b.dataset.dev && document.getElementById(b.dataset.dev), msg = contactText(cb ? cb.checked : false);
    return openUrl(a === 'go-wa' ? `https://wa.me/${waNum()}?text=${encodeURIComponent(msg)}`
      : `mailto:${O.email}?subject=${encodeURIComponent(D.name + ' ' + (O.version || ''))}&body=${encodeURIComponent(msg)}`);
  }
  if (a === 'rate') return rateCard();
  if (a === 'star') { const card = b.closest('.tph-card'), v = +b.dataset.v; card.dataset.stars = v;
    card.querySelectorAll('.tph-stars button').forEach(x => x.classList.toggle('on', +x.dataset.v <= v)); return; }
  if (a === 'fb') {
    const card = b.closest('.tph-card'), stars = +card.dataset.stars;
    if (!stars) return add('tph-b', esc(T('starsNeeded')));
    const miss = card.querySelector('.tph-miss');
    const item = { app: D.app, version: String(O.version || '').slice(0, 20), platform: String(O.platform || '').slice(0, 20), lang: L, stars,
      text: card.querySelector('textarea').value.trim().slice(0, 1000), contact: card.querySelector('input[type=text]').value.trim().slice(0, 120),
      unanswered: miss && miss.checked ? S.missed.slice(-10) : [], at: new Date().toISOString() };
    if (miss && miss.checked) S.missed = [];
    S.queue.push(item); S.rated = 1; save();
    card.innerHTML = `<div>${esc(navigator.onLine === false ? T('fbQueued') : T('fbSent'))}</div>`;
    flush();
  }
}
let flushing = false;
async function flush() {
  if (flushing || !S.queue.length || navigator.onLine === false || O.endpoint === false) return;
  flushing = true;
  try {
    while (S.queue.length) {
      const r = await fetch(O.endpoint || ENDPOINT_DEFAULT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(S.queue[0]) });
      if (!r.ok && r.status !== 400) break;      // 400 = rejected for good: drop it; anything else: try again later
      S.queue.shift(); save();
    }
  } catch (e) { /* offline or blocked: keep it for later */ }
  flushing = false;
}
function open(opts) {
  O = Object.assign({}, O, opts || {});
  L = String(O.lang || document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  if (!root) build();
  paint();
  if (!log.childElementCount) greet();
  root.hidden = false;
  setTimeout(() => input.focus(), 60);
  flush();
}
function close() { if (root) root.hidden = true; if (typeof O.onClose === 'function') O.onClose(); }
window.addEventListener('online', flush);
setTimeout(flush, 4000);   // send anything saved earlier, a little after the app starts
window.TPHelp = { open, close, flush, ask: (t) => { open(); ask(t); }, rate: (opts) => { open(opts); rateCard(); }, version: '1.1' };
})();
