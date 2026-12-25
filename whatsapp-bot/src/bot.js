/* Trigpoint Studio WhatsApp bot: what to answer. No network here (index.js sends), so it can be tested on its own.
   Answers come only from the site assistant's written questions and answers (kb-data.js): nothing is made up.
   handle(input, env) -> list of WhatsApp message bodies (without "to").
   input: { kind: 'text', text } | { kind: 'reply', id } (a tapped button or list row) | { kind: 'other' } (picture, voice note, file…) */
import MiniSearch from './minisearch.js';
import KB from './kb-data.js';

const LANGS = ['ar', 'en', 'ur', 'tr', 'fr', 'de', 'es'];
/* Egypt prices: USD price x EGP rate, the same as the site (shop.js, free.js); all 3 apps get the 40% bundle discount */
const PRICE = { 'Waypoint 107': 35, 'Benchmark GISP': 39, 'Baseline PMP': 32 };
const EGP_RATE = 50, BUNDLE3 = 40;
/* InstaPay stays listed but paused: choosing it says to pay by Vodafone Cash. Set to false (and the secret EG_INSTAPAY) to show its details again. */
const INSTAPAY_PAUSED = true;
const MENU = ['price', 'pay', 'activate', 'transfer', 'devices', 'trial', 'refund', 'pay_eg', 'which'];

const UI = {
  ar: { hello: 'أهلاً بيك في Trigpoint Studio 👋\nأنا المساعد الآلي، وبرد فوراً من إجابات الموقع على أسئلة التفعيل والشراء ونقل الترخيص والتطبيقات. اكتب سؤالك، أو اختار من القائمة.',
    menu: 'الأسئلة الشائعة', menuT: 'اختار سؤال', more: 'تفاصيل أكتر', human: 'كلّم حد من الفريق', eg: '🇪🇬 أنا من مصر',
    notSure: 'مش متأكد إني فهمت سؤالك. تقصد واحد من دول؟ ولو لأ، دوس «كلّم حد من الفريق».', pick: 'اختار',
    handoff: 'تمام 👍 كلّم فريق الدعم من هنا، والرسالة جاهزة:\n{link}\nالدعم متاح يومياً من 10 الصبح لـ10 بالليل بتوقيت مكة.',
    handoffMsg: 'السلام عليكم، جاي من المساعد الآلي وعندي سؤال:',
    other: 'أنا مساعد آلي وبقرأ الرسايل المكتوبة بس 🙏\nلو ده إيصال دفع، ابعته مع رقم جهازك (من صفحة «الشراء والتفعيل» في التطبيق) لفريق الدعم هنا:\n{link}',
    receiptMsg: 'السلام عليكم، أنا من مصر وحوّلت المبلغ، وده الإيصال ورقم جهازي:' },
  en: { hello: 'Welcome to Trigpoint Studio 👋\nI’m the automated assistant. I answer instantly from the site’s answers about activation, buying, moving your license and the apps. Type your question or pick from the list.',
    menu: 'Common questions', menuT: 'Pick a question', more: 'More detail', human: 'Talk to the team', eg: '🇪🇬 I’m in Egypt',
    notSure: 'I’m not sure I understood. Did you mean one of these? If not, tap «Talk to the team».', pick: 'Pick',
    handoff: 'Sure 👍 Reach our support team here, the message is ready:\n{link}\nSupport is available daily, 10:00–22:00 Makkah time.',
    handoffMsg: 'Hello, I come from the automated assistant and have a question:',
    other: 'I’m an automated assistant and only read text messages 🙏\nIf this is a payment receipt, send it with your device ID (from the app’s «Purchase & activation» page) to our support team here:\n{link}',
    receiptMsg: 'Hello, I’m in Egypt and have sent the amount. Here is the receipt and my device ID:' },
  ur: { hello: 'Trigpoint Studio میں خوش آمدید 👋\nمیں خودکار اسسٹنٹ ہوں اور ایکٹیویشن، خریداری، لائسنس منتقلی اور ایپس کے سوالوں کا فوری جواب دیتا ہوں۔ اپنا سوال لکھیں یا فہرست سے چنیں۔',
    menu: 'عام سوالات', menuT: 'سوال چنیں', more: 'مزید تفصیل', human: 'ٹیم سے بات کریں', eg: '🇪🇬 میں مصر میں ہوں',
    notSure: 'مجھے یقین نہیں کہ میں سمجھا۔ کیا آپ کا مطلب ان میں سے کوئی ہے؟ ورنہ «ٹیم سے بات کریں» دبائیں۔', pick: 'چنیں',
    handoff: 'ٹھیک ہے 👍 یہاں سپورٹ ٹیم سے بات کریں، پیغام تیار ہے:\n{link}\nسپورٹ روزانہ صبح 10 سے رات 10 بجے تک (مکہ وقت)۔',
    handoffMsg: 'السلام علیکم، میں خودکار اسسٹنٹ سے آیا ہوں اور میرا سوال ہے:',
    other: 'میں خودکار اسسٹنٹ ہوں اور صرف لکھے ہوئے پیغامات پڑھتا ہوں 🙏\nاگر یہ ادائیگی کی رسید ہے تو اسے ڈیوائس ID کے ساتھ یہاں سپورٹ ٹیم کو بھیجیں:\n{link}' },
  tr: { hello: 'Trigpoint Studio’ya hoş geldiniz 👋\nOtomatik asistanım; etkinleştirme, satın alma, lisans taşıma ve uygulamalarla ilgili soruları sitenin yanıtlarından anında yanıtlarım. Sorunuzu yazın veya listeden seçin.',
    menu: 'Sık sorulanlar', menuT: 'Bir soru seçin', more: 'Daha fazla', human: 'Ekiple konuş', eg: '🇪🇬 Mısır’dayım',
    notSure: 'Anladığımdan emin değilim. Bunlardan birini mi demek istediniz? Değilse «Ekiple konuş»a dokunun.', pick: 'Seç',
    handoff: 'Tabii 👍 Destek ekibimize buradan ulaşın, mesaj hazır:\n{link}\nDestek her gün 10:00–22:00 (Mekke saati).',
    handoffMsg: 'Merhaba, otomatik asistandan geliyorum ve bir sorum var:',
    other: 'Otomatik asistanım ve yalnızca yazılı mesajları okuyorum 🙏\nBu bir ödeme dekontuysa, cihaz kimliğinizle birlikte destek ekibine buradan gönderin:\n{link}' },
  fr: { hello: 'Bienvenue chez Trigpoint Studio 👋\nJe suis l’assistant automatique : je réponds tout de suite, à partir des réponses du site, sur l’activation, l’achat, le transfert de licence et les applis. Écrivez votre question ou choisissez dans la liste.',
    menu: 'Questions fréquentes', menuT: 'Choisir une question', more: 'Plus de détails', human: 'Parler à l’équipe', eg: '🇪🇬 Je suis en Égypte',
    notSure: 'Je ne suis pas sûr d’avoir compris. Vouliez-vous dire l’une de ces questions ? Sinon, touchez « Parler à l’équipe ».', pick: 'Choisir',
    handoff: 'D’accord 👍 Contactez notre support ici, le message est prêt :\n{link}\nSupport tous les jours, 10 h–22 h (heure de La Mecque).',
    handoffMsg: 'Bonjour, je viens de l’assistant automatique et j’ai une question :',
    other: 'Je suis un assistant automatique et je ne lis que les messages écrits 🙏\nS’il s’agit d’un reçu de paiement, envoyez-le avec l’identifiant de votre appareil à notre support ici :\n{link}' },
  de: { hello: 'Willkommen bei Trigpoint Studio 👋\nIch bin der automatische Assistent und beantworte Fragen zu Aktivierung, Kauf, Lizenzumzug und den Apps sofort mit den Antworten der Website. Schreiben Sie Ihre Frage oder wählen Sie aus der Liste.',
    menu: 'Häufige Fragen', menuT: 'Frage wählen', more: 'Mehr Details', human: 'Mit dem Team reden', eg: '🇪🇬 Ich bin in Ägypten',
    notSure: 'Ich bin nicht sicher, ob ich Sie verstanden habe. Meinten Sie eine dieser Fragen? Sonst tippen Sie auf «Mit dem Team reden».', pick: 'Wählen',
    handoff: 'Gern 👍 Hier erreichen Sie unseren Support, die Nachricht ist vorbereitet:\n{link}\nSupport täglich 10–22 Uhr (Mekka-Zeit).',
    handoffMsg: 'Hallo, ich komme vom automatischen Assistenten und habe eine Frage:',
    other: 'Ich bin ein automatischer Assistent und lese nur Textnachrichten 🙏\nWenn das ein Zahlungsbeleg ist, senden Sie ihn mit Ihrer Geräte-ID hier an unseren Support:\n{link}' },
  es: { hello: 'Bienvenido a Trigpoint Studio 👋\nSoy el asistente automático: respondo al instante, con las respuestas del sitio, sobre activación, compra, traslado de licencia y las apps. Escribe tu pregunta o elige de la lista.',
    menu: 'Preguntas frecuentes', menuT: 'Elige una pregunta', more: 'Más detalles', human: 'Hablar con el equipo', eg: '🇪🇬 Estoy en Egipto',
    notSure: 'No estoy seguro de haberte entendido. ¿Te refieres a una de estas? Si no, toca «Hablar con el equipo».', pick: 'Elegir',
    handoff: 'Claro 👍 Escribe a nuestro soporte aquí, el mensaje está listo:\n{link}\nSoporte todos los días, 10:00–22:00 (hora de La Meca).',
    handoffMsg: 'Hola, vengo del asistente automático y tengo una pregunta:',
    other: 'Soy un asistente automático y solo leo mensajes escritos 🙏\nSi es un comprobante de pago, envíalo con el ID de tu dispositivo a nuestro soporte aquí:\n{link}' }
};
/* the Egypt payment flow, as on the site: Arabic (Urdu reads it too) and English */
const EG = {
  ar: { got: 'وسائل الدفع من مصر:', vf: 'فودافون كاش', ip: 'إنستاباي', ipOff: 'متوقفة مؤقتاً', prices: 'الأسعار بالجنيه:', all3: 'التلاتة مع بعض', cur: 'جنيه',
    after: 'بعد ما تحوّل، ابعت صورة الإيصال ورقم جهازك (من صفحة «الشراء والتفعيل» في التطبيق) لفريق الدعم، ونبعتلك التفعيل في نفس المحادثة. ولو التطبيق ما اشتغلش على جهازك ومقدرناش نصلحه، بترجعلك فلوسك كاملة خلال 7 أيام.',
    ipBtn: 'الدفع بإنستاباي', receipt: 'حوّلت، هبعت الإيصال',
    ipMsg: 'إنستاباي خارج الخدمة دلوقتي بشكل مؤقت، وبنظبطها. لحد ما ترجع، تقدر تدفع بفودافون كاش على الرقم اللي فوق، وبعدها ابعت الإيصال ورقم جهازك لفريق الدعم.',
    receiptLink: 'ابعت صورة الإيصال ورقم جهازك لفريق الدعم من هنا، والرسالة جاهزة:\n{link}',
    fail: 'مقدرتش أجيب وسائل الدفع دلوقتي. كلّم فريق الدعم من هنا وهيبعتهالك على طول:\n{link}' },
  en: { got: 'Payment options from Egypt:', vf: 'Vodafone Cash', ip: 'InstaPay', ipOff: 'paused for now', prices: 'Prices in pounds:', all3: 'All 3 apps', cur: 'EGP',
    after: 'After you send it, send the receipt and your device ID (from the app’s «Purchase & activation» page) to our support team, and we send your activation in the same chat. If the app doesn’t work on your device and we can’t fix it, you get a full refund within 7 days.',
    ipBtn: 'Pay by InstaPay', receipt: 'I’ve paid',
    ipMsg: 'InstaPay is out of service for now while we sort it out. Until it’s back, you can pay by Vodafone Cash to the number above, then send the receipt and your device ID to our support team.',
    receiptLink: 'Send the receipt and your device ID to our support team here, the message is ready:\n{link}',
    fail: 'I couldn’t get the payment details right now. Reach our support team here and they’ll send them straight away:\n{link}' }
};
const T = (l, k) => (UI[l] && UI[l][k]) || UI.en[k];
const EGT = (l, k) => (EG[l] || EG[l === 'ur' ? 'ar' : 'en'])[k];
const cut = (s, n) => { s = String(s || ''); return s.length <= n ? s : s.slice(0, n - 1).trimEnd() + '…'; };

/* ---------- language of a message ---------- */
export function detectLang(text) {
  const s = String(text || '');
  if (/[\u0600-\u06FF]/.test(s)) return /[ٹڈڑںےۓ]|\b(ہے|کیا|میں)\b/.test(s) ? 'ur' : 'ar';
  const w = ' ' + s.toLowerCase().replace(/[^\p{L}\s]/gu, ' ') + ' ';
  const score = {
    tr: (/[şğı]/.test(s) ? 3 : 0) + (w.match(/ (nasıl|ve|bir|mi|ne|için|uygulama|lisans|fiyat|ödeme) /g) || []).length,
    de: (/[äöüß]/.test(s) ? 2 : 0) + (w.match(/ (ich|wie|und|der|die|das|ist|kann|nicht|lizenz|preis|zahlen) /g) || []).length,
    fr: (/[éèêàç]/.test(s) ? 1 : 0) + (w.match(/ (je|comment|est|le|la|les|des|pour|une|licence|prix|payer) /g) || []).length,
    es: (/[ñ¿¡]/.test(s) ? 3 : 0) + (w.match(/ (cómo|como|el|los|las|es|qué|que|para|una|licencia|precio|pagar) /g) || []).length
  };
  const best = Object.entries(score).sort((a, b) => b[1] - a[1])[0];
  return best[1] >= 2 ? best[0] : 'en';
}

/* ---------- search (same rules as the in-app assistant) ---------- */
const normAr = (s) => s.replace(/[ً-ٰٟـ]/g, '').replace(/[أإآٱ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/ی/g, 'ي').replace(/ک/g, 'ك').replace(/[ہۀ]/g, 'ه');
const STOP = new Set(('في فين فيه من مين على علي عن الي الى انا احنا انت ايه ايش وش ازاي كيف كيفيه هل ما ماذا هو هي ده دي دا اللي الذي التي '
  + 'غير مع او و يا بس كده كدا عايز عاوز ابغي ابي ممكن لو لما عند عندي عندكم بتاع حاجه شي التطبيق تطبيق التطبيقات تطبيقات البرنامج برنامج '
  + 'the a an is are am do does did how what why can could i my me you your to of in on for it this that with and or app apps application '
  + 'le la les un une de des du est et ou mon ma je comment quoi pour dans der die das ein eine ist und oder ich wie was mein für mit '
  + 'el los las una es y o mi yo como qué que para con bir ve veya ne nasıl bu için mi mı ile کیا ہے ہیں میں کو کی کے سے اور یہ وہ').split(' ').map(w => normAr(w)));
function processTerm(term) {
  const t = normAr(term.toLowerCase()); if (t.length < 2 || STOP.has(t)) return null; const out = [t];
  if (/^(وال|بال|فال|كال|لل)/.test(t) && t.length > 5) out.push(t.slice(3)); else if (/^ال/.test(t) && t.length > 4) out.push(t.slice(2));
  if (/^و/.test(t) && t.length > 4) out.push(t.slice(1)); return out;
}
const IDX = {};
function index(l) {
  if (IDX[l]) return IDX[l];
  const ms = new MiniSearch({ fields: ['q', 'k', 's'], storeFields: ['id'], processTerm,
    searchOptions: { boost: { q: 3, k: 2, s: .6 }, fuzzy: .2, prefix: true, combineWith: 'OR' } });
  ms.addAll(Object.entries(KB.t[l]).map(([id, v]) => ({ id, q: v[0], k: v[1], s: v[2] })));
  return (IDX[l] = ms);
}
export function search(text, l) { return index(KB.t[l] ? l : 'en').search(text); }
const entry = (id, l) => { const v = (KB.t[l] || {})[id] || KB.t.en[id]; return v && { id, q: v[0], s: v[2], p: v[3] || '' }; };

/* ---------- WhatsApp message bodies ---------- */
const text = (body) => ({ type: 'text', text: { body: cut(body, 4096), preview_url: true } });
const buttons = (body, list) => ({ type: 'interactive', interactive: { type: 'button', body: { text: cut(body, 1024) },
  action: { buttons: list.slice(0, 3).map(([id, title]) => ({ type: 'reply', reply: { id: cut(id, 256), title: cut(title, 20) } })) } } });
const listMsg = (body, button, title, rows) => ({ type: 'interactive', interactive: { type: 'list', body: { text: cut(body, 1024) },
  action: { button: cut(button, 20), sections: [{ title: cut(title, 24), rows: rows.slice(0, 10).map(([id, t, d]) => ({ id: cut(id, 200), title: cut(t, 24), ...(d ? { description: cut(d, 72) } : {}) })) }] } } });
/* long text goes as plain text; short text can carry buttons */
const withButtons = (body, list) => body.length <= 1024 && list.length ? buttons(body, list) : text(body);

const waLink = (env, msg) => `https://wa.me/${String(env.HUMAN_WA || '').replace(/\D/g, '')}?text=${encodeURIComponent(msg)}`;
const GREET = /^\s*(hi|hello|hey|hola|bonjour|salut|hallo|merhaba|selam|salam|السلام|سلام|اهلا|أهلا|مرحبا|هاي|هلا|ازيك|صباح|مساء|السلا|start|menu|القائمه|القائمة|قائمه|قائمة)(?=[\s!.,؟?،]|$)/i;
const HUMAN = /(موظف|حد من الفريق|كلم حد|اكلم حد|عايز اكلم|خدمه العملاء|خدمة العملاء|بشري|انسان|إنسان|agent|human|real person|someone|support team|operator)/i;

function menu(l, body) {
  const rows = MENU.map(id => entry(id, l)).filter(Boolean).map(e => ['q:' + e.id + ':' + l, e.q, e.q.length > 24 ? e.q : '']);
  rows.push(['human:' + l, T(l, 'human'), '']);
  return listMsg(body, T(l, 'menu'), T(l, 'menuT'), rows);
}
function answer(id, l) {
  const e = entry(id, l); if (!e) return [menu(l, T(l, 'notSure'))];
  const b = [];
  if (e.p && e.p !== e.s) b.push(['more:' + id + ':' + l, T(l, 'more')]);
  if (id === 'pay_eg') b.push(['egpay:' + l, T(l, 'eg')]);
  b.push(['human:' + l, T(l, 'human')]);
  return [withButtons(e.s, b)];
}
function egypt(l, env) {
  const vf = String(env.EG_VODAFONE || '').trim(), ip = String(env.EG_INSTAPAY || '').trim();
  if (!vf && (INSTAPAY_PAUSED || !ip)) return [text(EGT(l, 'fail').replace('{link}', waLink(env, T(l, 'handoffMsg'))))];
  const eg = (v) => Math.round(v * EGP_RATE).toLocaleString('en');
  const total = Object.values(PRICE).reduce((a, b) => a + b, 0) * (100 - BUNDLE3) / 100;
  const lines = [EGT(l, 'got')];
  if (vf) lines.push(`• ${EGT(l, 'vf')}: ${vf}`);
  if (INSTAPAY_PAUSED) lines.push(`• ${EGT(l, 'ip')}: ${EGT(l, 'ipOff')}`); else if (ip) lines.push(`• ${EGT(l, 'ip')}: ${ip}`);
  lines.push('', EGT(l, 'prices'), ...Object.entries(PRICE).map(([n, p]) => `• ${n}: ${eg(p)} ${EGT(l, 'cur')}`), `• ${EGT(l, 'all3')}: ${eg(total)} ${EGT(l, 'cur')}`, '', EGT(l, 'after'));
  const b = [['receipt:' + l, EGT(l, 'receipt')]];
  if (INSTAPAY_PAUSED) b.unshift(['ipay:' + l, EGT(l, 'ipBtn')]);
  return [withButtons(lines.join('\n'), b)];
}

export function handle(input, env = {}) {
  if (input.kind === 'reply') {
    const [act, a, b] = String(input.id || '').split(':');
    const l = LANGS.includes(b) ? b : LANGS.includes(a) ? a : 'en';
    if (act === 'q') return answer(a, l);
    if (act === 'more') { const e = entry(a, l); return e ? [withButtons(e.p || e.s, [['human:' + l, T(l, 'human')]])] : [menu(l, T(l, 'hello'))]; }
    if (act === 'egpay') return egypt(l, env);
    if (act === 'ipay') return [withButtons(EGT(l, 'ipMsg'), [['receipt:' + l, EGT(l, 'receipt')]])];
    if (act === 'receipt') return [text(EGT(l, 'receiptLink').replace('{link}', waLink(env, (UI[l] && UI[l].receiptMsg) || UI[l === 'ur' ? 'ar' : 'en'].receiptMsg)))];
    if (act === 'human') return [text(T(l, 'handoff').replace('{link}', waLink(env, T(l, 'handoffMsg'))))];
    return [menu(l, T(l, 'hello'))];
  }
  if (input.kind !== 'text') {
    const l = input.lang && LANGS.includes(input.lang) ? input.lang : 'ar';
    return [text(T(l, 'other').replace('{link}', waLink(env, T(l, 'handoffMsg'))))];
  }
  const q = String(input.text || '').trim().slice(0, 500), l = detectLang(q);
  if (!q || (GREET.test(q) && q.split(/\s+/).length <= 4)) return [menu(l, T(l, 'hello'))];
  if (HUMAN.test(normAr(q))) return [text(T(l, 'handoff').replace('{link}', waLink(env, T(l, 'handoffMsg') + '\n' + q)))];
  const r = search(q, l);
  /* sure: a clear first match; otherwise offer the closest questions */
  if (r.length && r[0].score >= 6 && (r.length === 1 || r[0].score >= r[1].score * 1.25)) return answer(r[0].id, l);
  if (!r.length) return [menu(l, T(l, 'notSure'))];
  const rows = r.slice(0, 5).map(x => entry(x.id, l)).map(e => ['q:' + e.id + ':' + l, e.q, e.q.length > 24 ? e.q : '']);
  rows.push(['human:' + l, T(l, 'human'), '']);
  return [listMsg(T(l, 'notSure'), T(l, 'pick'), T(l, 'menuT'), rows)];
}
