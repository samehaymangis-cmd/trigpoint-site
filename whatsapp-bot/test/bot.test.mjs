/* node whatsapp-bot/test/bot.test.mjs : what the bot answers, and the webhook (signature, sending) with a fake Meta */
import { handle, detectLang } from '../src/bot.js';
import worker from '../src/index.js';
import { createHmac } from 'node:crypto';
let fails = 0; const ok = (c, m) => { if (!c) fails++; console.log((c ? 'ok   ' : 'FAIL ') + m); };
const env = { HUMAN_WA: '+20 111 903 4758', EG_VODAFONE: '01000000000', EG_INSTAPAY: 'someone@instapay', WA_APP_SECRET: 'sec', WA_VERIFY_TOKEN: 'vt', WA_TOKEN: 'tok', WA_PHONE_ID: '123' };
const body = (m) => m.type === 'text' ? m.text.body : m.interactive.body.text;
const ids = (m) => m.type !== 'interactive' ? [] : m.interactive.type === 'button' ? m.interactive.action.buttons.map(b => b.reply.id) : m.interactive.action.sections[0].rows.map(r => r.id);
const all = (out) => JSON.stringify(out);
/* which topic the bot answered: from its buttons, or the first choice it offered */
const topicOf = (m, q) => { const i = ids(m); const more = i.find(x => /^more:/.test(x)); if (more) return more.split(':')[1];
  if (m.type === 'interactive' && m.interactive.type === 'button') return 'answered:' + body(m).slice(0, 30); const f = i.find(x => /^q:/.test(x)); return f ? 'choices:' + f.split(':')[1] : '?'; };

for (const [t, l] of [['ازاي افعل النسخة الكاملة', 'ar'], ['how do I activate', 'en'], ['nasıl etkinleştirebilirim lisans', 'tr'], ['comment activer la licence', 'fr'], ['wie kann ich die Lizenz aktivieren', 'de'], ['¿cómo activo la licencia?', 'es'], ['ایکٹیویشن کیسے کریں', 'ur']]) ok(detectLang(t) === l, `language of "${t}" -> ${detectLang(t)}`);

let out = handle({ kind: 'text', text: 'السلام عليكم' }, env);
ok(out[0].interactive && out[0].interactive.type === 'list' && /المساعد الآلي/.test(body(out[0])), 'greeting -> welcome + list menu, says it is automated');
ok(ids(out[0]).length <= 10 && out[0].interactive.action.sections[0].rows.every(r => r.title.length <= 24 && (!r.description || r.description.length <= 72)), 'list fits WhatsApp limits');
for (const [q, want] of [['ازاي افعل النسخة الكاملة', 'activate'], ['غيرت موبايلي هنقل الترخيص ازاي', 'transfer'], ['how do I activate the full version', 'activate'], ['can I get a refund', 'refund'], ['ينفع ادفع بالجنيه المصري', 'pay_eg'], ['التطبيق بيشتغل من غير نت؟', 'offline'], ['comment activer la version complète', 'activate']]) {
  out = handle({ kind: 'text', text: q }, env);
  const got = topicOf(out[0]);
  ok(got === want, `"${q}" -> ${got}`);
}
out = handle({ kind: 'text', text: 'ينفع ادفع بالجنيه المصري' }, env);
ok(ids(out[0]).includes('egpay:ar') && !all(out).includes('01000000000'), 'Egypt answer offers «أنا من مصر» and shows no wallet number');
out = handle({ kind: 'reply', id: 'egpay:ar' }, env);
ok(all(out).includes('01000000000') && all(out).includes('3,180') && all(out).includes('1,750'), 'after «أنا من مصر»: Vodafone Cash number and prices in pounds');
ok(!all(out).includes('someone@instapay') && /إنستاباي: متوقفة مؤقتاً/.test(body(out[0])) && ids(out[0]).includes('ipay:ar'), 'InstaPay listed as paused, its details never sent');
out = handle({ kind: 'reply', id: 'ipay:ar' }, env);
ok(/إنستاباي خارج الخدمة/.test(body(out[0])) && /فودافون كاش/.test(body(out[0])), 'tapping InstaPay says pay by Vodafone Cash');
out = handle({ kind: 'reply', id: 'receipt:ar' }, env);
ok(/wa\.me\/201119034758\?text=/.test(body(out[0])), 'receipt -> link to the support number with a ready message');
out = handle({ kind: 'reply', id: 'egpay:ar' }, { HUMAN_WA: env.HUMAN_WA });
ok(/wa\.me\/201119034758/.test(body(out[0])) && !/•/.test(body(out[0])), 'no wallet secret set -> sends to the support team');
out = handle({ kind: 'text', text: 'عايز اكلم حد من الفريق' }, env);
ok(/wa\.me\/201119034758/.test(body(out[0])), 'asking for a person -> support link');
out = handle({ kind: 'text', text: 'فين أحسن مطعم في القاهرة' }, env);
ok(out[0].interactive && out[0].interactive.type === 'list' && /مش متأكد/.test(body(out[0])), 'off-topic -> not sure + choices, nothing made up');
out = handle({ kind: 'reply', id: 'more:activate:ar' }, env);
ok(/كود شراء|ملف ترخيص/.test(body(out[0])), 'more detail -> the detailed activation answer');
out = handle({ kind: 'other' }, env);
ok(/إيصال/.test(body(out[0])) && /wa\.me/.test(body(out[0])), 'picture or file -> send the receipt to the support number');
for (const r of ['activate', 'pay_eg', 'transfer']) { const o = handle({ kind: 'reply', id: `q:${r}:ar` }, env)[0];
  ok(o.type === 'text' || o.interactive.action.buttons.every(b => b.reply.title.length <= 20), `buttons fit (${r})`); }

/* webhook with a fake Meta */
const sent = []; globalThis.fetch = async (u, o) => { sent.push({ u, b: JSON.parse(o.body) }); return { ok: true, text: async () => '' }; };
const ctx = { waits: [], waitUntil(p) { this.waits.push(p); } };
let r = await worker.fetch(new Request('https://bot.example/webhook?hub.mode=subscribe&hub.verify_token=vt&hub.challenge=42'), env, ctx);
ok(r.status === 200 && (await r.text()) === '42', 'Meta address check answers the challenge');
r = await worker.fetch(new Request('https://bot.example/webhook?hub.mode=subscribe&hub.verify_token=wrong&hub.challenge=42'), env, ctx);
ok(r.status === 403, 'wrong verify token refused');
const payload = JSON.stringify({ entry: [{ changes: [{ value: { metadata: { phone_number_id: '123' }, messages: [{ from: '966500000000', id: 'wamid.1', type: 'text', text: { body: 'ازاي افعل النسخة الكاملة' } }] } }] }] });
const sig = 'sha256=' + createHmac('sha256', 'sec').update(payload).digest('hex');
r = await worker.fetch(new Request('https://bot.example/webhook', { method: 'POST', body: payload, headers: { 'X-Hub-Signature-256': 'sha256=00' } }), env, ctx);
ok(r.status === 401, 'message without a valid Meta signature refused');
r = await worker.fetch(new Request('https://bot.example/webhook', { method: 'POST', body: payload, headers: { 'X-Hub-Signature-256': sig } }), env, ctx);
await Promise.all(ctx.waits);
const replies = sent.filter(s => s.b.to);
ok(r.status === 200 && replies.length === 1 && replies[0].b.to === '966500000000' && /graph\.facebook\.com\/v25\.0\/123\/messages/.test(replies[0].u), 'signed message answered through the Cloud API');
ok(sent.some(s => s.b.status === 'read'), 'message marked as read');
console.log(fails ? `\n${fails} FAILED` : '\nALL PASSED'); process.exit(fails ? 1 : 0);
