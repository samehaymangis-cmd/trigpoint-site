/* Community tools: the "Share your tool" form (/contribute on the site) and a private review page.
   Free plan only: D1 for storage, Turnstile against bots, Cloudflare Access for the review page.

   Settings (Cloudflare dashboard > Workers > trigpoint-counter > Settings > Variables and Secrets):
     TURNSTILE_SECRET    secret key of the Turnstile widget made for trigpointstudio.com. Without it /submit stays closed.
     ACCESS_TEAM_DOMAIN  e.g. https://<team>.cloudflareaccess.com  (Zero Trust > Settings > Custom Pages / team domain)
     ACCESS_AUD          the "Application Audience (AUD) Tag" of the Access application that protects /review
     REVIEWERS           optional: comma-separated emails allowed to review (Access already limits who gets in)
     RESEND_API_KEY      secret: API key from resend.com (free plan). With it and MAIL_FROM set, each new submission stays
                         hidden ("pending") until the sender clicks the confirmation link mailed to them.
     MAIL_FROM           e.g. "Trigpoint Studio <no-reply@trigpointstudio.com>" (the domain must be verified in Resend)
     MAIL_REPLY_TO       optional reply-to address for those mails
   Optional e-mail on each new submission: a send_email binding called NOTIFY plus NOTIFY_FROM / NOTIFY_TO vars
   (Email Routing must be on for the domain and NOTIFY_TO verified). Without them nothing is sent.

   Privacy: the e-mail address is stored only for review and is never published. IPs are not stored: only a
   hash of (IP + day) is kept to limit submissions per day. Unpublished submissions are deleted after 12 months. */

const MAX_BODY = 40000, PER_DAY = 5;
const TYPES = ['lisp', 'python', 'qgis', 'arcgis', 'excel', 'web', 'app', 'template', 'other'];
const CATS = ['lisp', 'excel', 'gis', 'gnss', 'drone', 'scan', 'pm', 'cad', 'other'];
const LICENSES = ['MIT', 'GPL-3.0', 'GPL-2.0', 'Apache-2.0', 'BSD', 'MPL-2.0', 'CC-BY-4.0', 'freeware', 'other'];
const ROLES = ['author', 'team', 'permission'];
const LANGS = ['ar', 'en', 'ur', 'tr', 'fr', 'de', 'es'];
const STATUSES = ['new', 'approved', 'rejected', 'published'];   // 'pending' = e-mail not confirmed yet, never listed
const CONFIRM_DAYS = 7;
// key: [max length, required]
const FIELDS = {
  name: [80, 1], type: [20, 1], cat: [20, 1], summary: [160, 1], problem: [1500, 1], features: [2000, 1], usage: [2500, 1],
  commands: [300, 0], platform: [300, 1], url: [400, 1], license: [20, 1], licenseOther: [120, 0], source: [5, 1],
  version: [60, 0], media: [400, 0], roadmap: [1500, 0], limits: [1000, 0], faq: [2000, 0],
  author: [100, 1], about: [300, 1], profile: [300, 1], role: [20, 1], permission: [500, 0], email: [200, 1], links: [600, 0], country: [60, 0], note: [1000, 0]
};

const enc = new TextEncoder();
const json = (data, h = {}, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...h } });
const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
const isUrl = s => { try { const u = new URL(s); return u.protocol === 'https:' || u.protocol === 'http:'; } catch { return false; } };

let ready = false;
async function ensure(env) {
  if (ready) return;
  await env.DB.batch([
    env.DB.prepare(`CREATE TABLE IF NOT EXISTS submissions (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL,
      lang TEXT, status TEXT NOT NULL DEFAULT 'new', email TEXT NOT NULL, data TEXT NOT NULL, ip_day TEXT, note TEXT, updated TEXT)`),
    env.DB.prepare('CREATE INDEX IF NOT EXISTS submissions_ip_day ON submissions (ip_day)'),
    env.DB.prepare('CREATE INDEX IF NOT EXISTS submissions_status ON submissions (status, created)')
  ]);
  const cols = (await env.DB.prepare('PRAGMA table_info(submissions)').all()).results.map(c => c.name);
  if (!cols.includes('token')) await env.DB.prepare('ALTER TABLE submissions ADD COLUMN token TEXT').run();
  ready = true;
}

const allowedOrigin = (req, env) => (env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim()).includes(req.headers.get('Origin') || '');

const mailOn = env => !!(env.RESEND_API_KEY && env.MAIL_FROM);
export function submitStatus(env, h) {
  return json({ open: !!env.TURNSTILE_SECRET, confirm: mailOn(env) }, h);
}

// Hostnames the Turnstile token may come from: the hosts in ALLOWED_ORIGINS.
const allowedHosts = env => (env.ALLOWED_ORIGINS || '').split(',').map(s => { try { return new URL(s.trim()).hostname; } catch { return ''; } }).filter(Boolean);

async function turnstileOk(env, token, ip) {
  const form = new FormData();
  form.append('secret', env.TURNSTILE_SECRET);
  form.append('response', token);
  if (ip) form.append('remoteip', ip);
  try {
    const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: form });
    const d = await r.json();
    if (!d.success) return false;
    // the token must have been made on our own site, not on another page that copied the site key
    if (d.hostname && !allowedHosts(env).includes(d.hostname)) return false;
    return true;
  } catch { return false; }
}

function clean(raw) {
  const out = {}, err = [];
  for (const [k, [max, req]] of Object.entries(FIELDS)) {
    const v = String(raw[k] ?? '').replace(/\r\n?/g, '\n').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '').trim();
    if (req && !v) err.push(k);
    else if (v.length > max) err.push(k);
    out[k] = v;
  }
  if (out.type && !TYPES.includes(out.type)) err.push('type');
  if (out.cat && !CATS.includes(out.cat)) err.push('cat');
  if (out.license && !LICENSES.includes(out.license)) err.push('license');
  if (out.license === 'other' && !out.licenseOther) err.push('licenseOther');
  if (out.role && !ROLES.includes(out.role)) err.push('role');
  if (out.role === 'permission' && !out.permission) err.push('permission');
  if (out.source && !['yes', 'no'].includes(out.source)) err.push('source');
  if (out.url && !isUrl(out.url)) err.push('url');
  if (out.media && !out.media.split(/\s+/).every(isUrl)) err.push('media');
  if (out.profile && !isUrl(out.profile)) err.push('profile');
  if (out.email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(out.email)) err.push('email');
  for (const c of ['c1', 'c2', 'c3', 'c4']) if (raw[c] !== true) err.push(c);
  return { out, err: [...new Set(err)] };
}

export async function handleSubmit(req, env, h) {
  if (!allowedOrigin(req, env)) return json({ ok: false, error: 'origin' }, h, 403);
  if (!env.TURNSTILE_SECRET) return json({ ok: false, error: 'closed' }, h, 503);
  const len = Number(req.headers.get('Content-Length') || 0);
  if (len > MAX_BODY) return json({ ok: false, error: 'size' }, h, 413);
  let raw;
  try { const t = await req.text(); if (t.length > MAX_BODY) return json({ ok: false, error: 'size' }, h, 413); raw = JSON.parse(t); } catch { return json({ ok: false, error: 'bad' }, h, 400); }
  if (!raw || typeof raw !== 'object') return json({ ok: false, error: 'bad' }, h, 400);
  if (raw.website) return json({ ok: true }, h);   // honeypot filled: quietly drop it
  const ip = req.headers.get('CF-Connecting-IP') || '';
  if (env.SUBMIT_LIMIT && ip) {   // Workers rate limiting binding: a few tries a minute per address
    try { const { success } = await env.SUBMIT_LIMIT.limit({ key: ip }); if (!success) return json({ ok: false, error: 'limit' }, h, 429); } catch {}
  }
  if (!(await turnstileOk(env, String(raw.token || ''), ip))) return json({ ok: false, error: 'captcha' }, h, 400);
  const { out, err } = clean(raw);
  if (err.length) return json({ ok: false, error: 'fields', fields: err }, h, 400);

  await ensure(env);
  const day = new Date().toISOString().slice(0, 10);
  const ipDay = hex(await crypto.subtle.digest('SHA-256', enc.encode(ip + '|' + day + '|' + env.TURNSTILE_SECRET))).slice(0, 32);
  const n = await env.DB.prepare('SELECT COUNT(*) AS n FROM submissions WHERE ip_day = ?1').bind(ipDay).first('n');
  if (n >= PER_DAY) return json({ ok: false, error: 'limit' }, h, 429);

  const lang = LANGS.includes(raw.lang) ? raw.lang : 'ar';
  const { email, ...data } = out;
  const now = new Date().toISOString();
  const confirm = mailOn(env);
  const tok = confirm ? hex(crypto.getRandomValues(new Uint8Array(24))) : null;
  const tokHash = tok ? hex(await crypto.subtle.digest('SHA-256', enc.encode(tok))) : null;
  const res = await env.DB.prepare('INSERT INTO submissions (created, lang, status, email, data, ip_day, token) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)')
    .bind(now, lang, confirm ? 'pending' : 'new', email, JSON.stringify(data), ipDay, tokHash).run();
  // keep the table small: unpublished submissions older than 12 months go, unconfirmed ones after a week
  await env.DB.batch([
    env.DB.prepare("DELETE FROM submissions WHERE status != 'published' AND created < ?1").bind(new Date(Date.now() - 365 * 864e5).toISOString()),
    env.DB.prepare("DELETE FROM submissions WHERE status = 'pending' AND created < ?1").bind(new Date(Date.now() - CONFIRM_DAYS * 864e5).toISOString())
  ]);
  const id = res.meta?.last_row_id;
  if (confirm) {
    const link = new URL(req.url).origin + '/confirm?id=' + id + '&t=' + tok + '&l=' + lang;
    const sent = await sendConfirm(env, email, lang, out.name, link);
    if (!sent) {
      await env.DB.prepare('DELETE FROM submissions WHERE id = ?1').bind(id).run();
      return json({ ok: false, error: 'mail' }, h, 502);
    }
    return json({ ok: true, id, confirm: true }, h);
  }
  if (env.NOTIFY && env.NOTIFY_FROM && env.NOTIFY_TO) {
    try { await notify(env, id, out, lang); } catch (e) { console.log('notify failed', String(e)); }
  }
  return json({ ok: true, id }, h);
}

// ---- e-mail confirmation (Resend free plan) ----
const CT = {
  ar: { subj: 'أكّد مشاركة أداتك: ', hi: 'مرحبًا،', p1: 'وصلتنا أداتك «{n}» من صفحة «شارك أداتك» في Trigpoint Studio.', p2: 'اضغط الرابط التالي لتأكيد بريدك، وبعدها تصل الأداة إلى المراجعة:', p3: 'الرابط صالح لمدة 7 أيام. إذا لم ترسل أي أداة فتجاهل هذه الرسالة ولن يُحفظ شيء.', btn: 'تأكيد البريد', okH: 'تم تأكيد بريدك', okP: 'شكرًا لك! وصلت أداتك إلى المراجعة، وسنراسلك على بريدك قبل النشر.', badH: 'الرابط غير صالح', badP: 'ربما انتهت صلاحيته أو استُخدم من قبل. يمكنك إرسال الأداة مرة أخرى من صفحة «شارك أداتك».', back: 'العودة إلى الموقع' },
  en: { subj: 'Confirm your tool submission: ', hi: 'Hello,', p1: 'We received your tool “{n}” from the “Share your tool” page on Trigpoint Studio.', p2: 'Click the link below to confirm your email. Your tool then goes to review:', p3: 'The link works for 7 days. If you did not send a tool, ignore this email and nothing will be kept.', btn: 'Confirm email', okH: 'Your email is confirmed', okP: 'Thank you! Your tool is now in review, and we will email you before publishing.', badH: 'This link is not valid', badP: 'It may have expired or been used already. You can send the tool again from the “Share your tool” page.', back: 'Back to the site' },
  ur: { subj: 'اپنے ٹول کی تصدیق کریں: ', hi: 'السلام علیکم،', p1: 'Trigpoint Studio کے «اپنا ٹول شیئر کریں» صفحے سے آپ کا ٹول «{n}» موصول ہوا۔', p2: 'اپنا ای میل تصدیق کرنے کے لیے نیچے دیا گیا لنک کھولیں، پھر ٹول جائزے میں جائے گا:', p3: 'یہ لنک 7 دن تک کام کرے گا۔ اگر آپ نے کوئی ٹول نہیں بھیجا تو یہ ای میل نظر انداز کریں، کچھ محفوظ نہیں ہوگا۔', btn: 'ای میل کی تصدیق', okH: 'آپ کا ای میل تصدیق ہوگیا', okP: 'شکریہ! آپ کا ٹول جائزے میں ہے، شائع کرنے سے پہلے ہم ای میل کریں گے۔', badH: 'یہ لنک درست نہیں', badP: 'شاید اس کی مدت ختم ہوگئی یا پہلے استعمال ہو چکا۔ آپ «اپنا ٹول شیئر کریں» صفحے سے دوبارہ بھیج سکتے ہیں۔', back: 'سائٹ پر واپس جائیں' },
  tr: { subj: 'Araç gönderiminizi onaylayın: ', hi: 'Merhaba,', p1: 'Trigpoint Studio’daki “Aracınızı paylaşın” sayfasından “{n}” aracınız bize ulaştı.', p2: 'E-postanızı onaylamak için aşağıdaki bağlantıya tıklayın. Ardından aracınız incelemeye geçer:', p3: 'Bağlantı 7 gün geçerlidir. Bir araç göndermediyseniz bu e-postayı yok sayın, hiçbir şey saklanmaz.', btn: 'E-postayı onayla', okH: 'E-postanız onaylandı', okP: 'Teşekkürler! Aracınız incelemede; yayınlamadan önce size e-posta göndereceğiz.', badH: 'Bu bağlantı geçerli değil', badP: 'Süresi dolmuş ya da daha önce kullanılmış olabilir. Aracı “Aracınızı paylaşın” sayfasından yeniden gönderebilirsiniz.', back: 'Siteye dön' },
  fr: { subj: 'Confirmez l’envoi de votre outil : ', hi: 'Bonjour,', p1: 'Nous avons reçu votre outil « {n} » depuis la page « Partagez votre outil » de Trigpoint Studio.', p2: 'Cliquez sur le lien ci-dessous pour confirmer votre e-mail. Votre outil passe ensuite en relecture :', p3: 'Le lien est valable 7 jours. Si vous n’avez envoyé aucun outil, ignorez cet e-mail : rien ne sera conservé.', btn: 'Confirmer l’e-mail', okH: 'Votre e-mail est confirmé', okP: 'Merci ! Votre outil est en relecture, et nous vous écrirons avant publication.', badH: 'Ce lien n’est pas valide', badP: 'Il a peut-être expiré ou déjà servi. Vous pouvez renvoyer l’outil depuis la page « Partagez votre outil ».', back: 'Retour au site' },
  de: { subj: 'Bestätigen Sie Ihre Tool-Einsendung: ', hi: 'Hallo,', p1: 'Wir haben Ihr Tool „{n}“ über die Seite „Tool teilen“ von Trigpoint Studio erhalten.', p2: 'Klicken Sie auf den Link unten, um Ihre E-Mail zu bestätigen. Danach geht Ihr Tool in die Prüfung:', p3: 'Der Link gilt 7 Tage. Wenn Sie kein Tool gesendet haben, ignorieren Sie diese E-Mail; es wird nichts gespeichert.', btn: 'E-Mail bestätigen', okH: 'Ihre E-Mail ist bestätigt', okP: 'Danke! Ihr Tool ist in der Prüfung, und wir melden uns per E-Mail vor der Veröffentlichung.', badH: 'Dieser Link ist ungültig', badP: 'Er ist vielleicht abgelaufen oder wurde schon benutzt. Sie können das Tool über die Seite „Tool teilen“ erneut senden.', back: 'Zurück zur Website' },
  es: { subj: 'Confirma el envío de tu herramienta: ', hi: 'Hola:', p1: 'Recibimos tu herramienta «{n}» desde la página «Comparte tu herramienta» de Trigpoint Studio.', p2: 'Haz clic en el enlace de abajo para confirmar tu correo. Después, tu herramienta pasa a revisión:', p3: 'El enlace sirve durante 7 días. Si no enviaste ninguna herramienta, ignora este correo y no se guardará nada.', btn: 'Confirmar correo', okH: 'Tu correo está confirmado', okP: '¡Gracias! Tu herramienta está en revisión y te escribiremos antes de publicarla.', badH: 'Este enlace no es válido', badP: 'Puede que haya caducado o ya se haya usado. Puedes enviar la herramienta de nuevo desde la página «Comparte tu herramienta».', back: 'Volver al sitio' }
};
const RTL = ['ar', 'ur'];
const escH = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const SITE = 'https://trigpointstudio.com';
const sitePage = (lang, page) => SITE + '/' + (lang === 'ar' ? '' : lang + '/') + page;

async function sendConfirm(env, to, lang, name, link) {
  const t = CT[lang] || CT.en, dir = RTL.includes(lang) ? 'rtl' : 'ltr';
  const p1 = t.p1.replace('{n}', name);
  const html = `<div dir="${dir}" style="font-family:Tahoma,Arial,sans-serif;font-size:15px;line-height:1.7;color:#1d1f1c;max-width:560px">
<p>${escH(t.hi)}</p><p>${escH(p1)}</p><p>${escH(t.p2)}</p>
<p><a href="${escH(link)}" style="display:inline-block;background:#123524;color:#fff;padding:10px 20px;border-radius:8px;text-decoration:none">${escH(t.btn)}</a></p>
<p style="font-size:13px;color:#5d665f;word-break:break-all">${escH(link)}</p><p style="font-size:13px;color:#5d665f">${escH(t.p3)}</p>
<p>Trigpoint Studio<br><a href="${SITE}">trigpointstudio.com</a></p></div>`;
  const text = [t.hi, '', p1, t.p2, link, '', t.p3, '', 'Trigpoint Studio', SITE].join('\n');
  const body = { from: env.MAIL_FROM, to: [to], subject: t.subj + name.slice(0, 60), html, text };
  if (env.MAIL_REPLY_TO) body.reply_to = env.MAIL_REPLY_TO;
  try {
    const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: 'Bearer ' + env.RESEND_API_KEY, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    if (!r.ok) console.log('confirm mail failed', r.status, (await r.text()).slice(0, 300));
    return r.ok;
  } catch (e) { console.log('confirm mail error', String(e)); return false; }
}

function confirmPage(lang, ok) {
  const t = CT[lang] || CT.en, dir = RTL.includes(lang) ? 'rtl' : 'ltr';
  const html = `<!doctype html><html lang="${lang}" dir="${dir}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>${escH(ok ? t.okH : t.badH)} · Trigpoint Studio</title><style>body{font:16px/1.7 system-ui,"Segoe UI",Tahoma,sans-serif;background:#f5f5f1;color:#1d1f1c;margin:0;display:grid;place-items:center;min-height:100vh}
main{background:#fff;border:1px solid #dcded6;border-radius:16px;padding:28px 32px;max-width:520px;margin:20px}h1{margin:0 0 8px;font-size:22px;color:${ok ? '#123524' : '#7a2a2a'}}a{color:#1b5e3b}</style></head>
<body><main><h1>${escH(ok ? t.okH : t.badH)}</h1><p>${escH(ok ? t.okP : t.badP)}</p><p><a href="${sitePage(lang, ok ? 'tools.html' : 'contribute.html')}">${escH(t.back)}</a></p></main></body></html>`;
  return new Response(html, { status: ok ? 200 : 400, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'", 'X-Frame-Options': 'DENY', 'Referrer-Policy': 'no-referrer' } });
}

export async function handleConfirm(req, env, url) {
  const id = Number(url.searchParams.get('id')), tok = url.searchParams.get('t') || '';
  let lang = LANGS.includes(url.searchParams.get('l')) ? url.searchParams.get('l') : 'ar';
  if (!Number.isInteger(id) || !/^[0-9a-f]{48}$/.test(tok)) return confirmPage(lang, false);
  await ensure(env);
  const row = await env.DB.prepare("SELECT id, lang, status, token, created, email, data FROM submissions WHERE id = ?1").bind(id).first();
  if (row && LANGS.includes(row.lang)) lang = row.lang;
  const h = hex(await crypto.subtle.digest('SHA-256', enc.encode(tok)));
  const fresh = row && Date.now() - Date.parse(row.created) < CONFIRM_DAYS * 864e5;
  if (!row || row.status !== 'pending' || row.token !== h || !fresh) return confirmPage(lang, false);
  await env.DB.prepare("UPDATE submissions SET status = 'new', token = NULL, updated = ?2 WHERE id = ?1 AND status = 'pending'").bind(id, new Date().toISOString()).run();
  if (env.NOTIFY && env.NOTIFY_FROM && env.NOTIFY_TO) {
    try { await notify(env, id, { ...JSON.parse(row.data), email: row.email }, row.lang); } catch (e) { console.log('notify failed', String(e)); }
  }
  return confirmPage(lang, true);
}

async function notify(env, id, d, lang) {
  const { EmailMessage } = await import('cloudflare:email');
  const b64 = s => { const bytes = enc.encode(s); let bin = ''; for (const b of bytes) bin += String.fromCharCode(b); return btoa(bin).replace(/.{76}/g, '$&\r\n'); };
  const subject = `New community tool #${id}: ${d.name}`;
  const body = [`#${id} (${lang})`, `${d.name} · ${d.type} · ${d.cat}`, d.summary, '', `Link: ${d.url}`, `License: ${d.license}${d.licenseOther ? ' ' + d.licenseOther : ''}`,
    `By: ${d.author} (${d.role})`, `Email: ${d.email}`, '', 'Review: /review on the counter worker (Cloudflare Access).'].join('\n');
  const raw = [`From: Trigpoint Studio <${env.NOTIFY_FROM}>`, `To: ${env.NOTIFY_TO}`, `Subject: =?UTF-8?B?${b64(subject).replace(/\r\n/g, '')}?=`,
    `Message-ID: <community-${id}-${Date.now()}@${env.NOTIFY_FROM.split('@')[1]}>`, `Date: ${new Date().toUTCString()}`,
    'MIME-Version: 1.0', 'Content-Type: text/plain; charset=UTF-8', 'Content-Transfer-Encoding: base64', '', b64(body)].join('\r\n');
  await env.NOTIFY.send(new EmailMessage(env.NOTIFY_FROM, env.NOTIFY_TO, raw));
}

/* ---------- review page: only behind Cloudflare Access, checked again here ---------- */
let certs = null, certsAt = 0;
const b64url = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), c => c.charCodeAt(0));

export async function accessUser(req, env) {
  const team = (env.ACCESS_TEAM_DOMAIN || '').replace(/\/+$/, ''), aud = env.ACCESS_AUD;
  if (!team || !aud) return null;
  let tok = req.headers.get('Cf-Access-Jwt-Assertion');
  if (!tok) { const m = (req.headers.get('Cookie') || '').match(/(?:^|;\s*)CF_Authorization=([^;]+)/); tok = m && m[1]; }
  if (!tok) return null;
  const [h64, p64, s64] = tok.split('.');
  if (!s64) return null;
  let head, pay;
  try { head = JSON.parse(new TextDecoder().decode(b64url(h64))); pay = JSON.parse(new TextDecoder().decode(b64url(p64))); } catch { return null; }
  if (head.alg !== 'RS256') return null;
  if (!certs || Date.now() - certsAt > 3600e3) {
    try { const r = await fetch(team + '/cdn-cgi/access/certs'); certs = (await r.json()).keys || []; certsAt = Date.now(); } catch { return null; }
  }
  const jwk = certs.find(k => k.kid === head.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64url(s64), enc.encode(h64 + '.' + p64));
  const auds = Array.isArray(pay.aud) ? pay.aud : [pay.aud];
  const now = Date.now() / 1000;
  if (!ok || !auds.includes(aud) || pay.iss !== team || !(pay.exp > now) || (pay.nbf && pay.nbf > now + 60)) return null;
  const allow = (env.REVIEWERS || '').split(',').map(s => s.trim().toLowerCase()).filter(Boolean);
  if (allow.length && !allow.includes(String(pay.email || '').toLowerCase())) return null;
  return pay.email || 'reviewer';
}

const HSEC = { 'Cache-Control': 'no-store', 'X-Frame-Options': 'DENY', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer' };

export async function handleReview(req, env, url) {
  const user = await accessUser(req, env);
  if (!user) return new Response('Review page is not available.', { status: 403, headers: { 'Content-Type': 'text/plain; charset=utf-8', ...HSEC } });
  await ensure(env);
  if (url.pathname === '/review') return new Response(REVIEW_HTML, { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Content-Security-Policy': "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'", ...HSEC } });
  if (url.pathname === '/review/list' && req.method === 'GET') {
    const st = url.searchParams.get('status');
    const q = STATUSES.includes(st) ? env.DB.prepare('SELECT * FROM submissions WHERE status = ?1 ORDER BY id DESC LIMIT 200').bind(st)
      : env.DB.prepare("SELECT * FROM submissions WHERE status != 'pending' ORDER BY id DESC LIMIT 200");
    const rows = (await q.all()).results.map(r => ({ ...r, data: JSON.parse(r.data), ip_day: undefined, token: undefined }));
    return json({ user, rows }, HSEC);
  }
  if (url.pathname === '/review/set' && req.method === 'POST') {
    const o = req.headers.get('Origin');
    if ((o && o !== url.origin) || !(req.headers.get('Content-Type') || '').startsWith('application/json')) return json({ ok: false }, HSEC, 403);
    let b; try { b = await req.json(); } catch { return json({ ok: false }, HSEC, 400); }
    if (!Number.isInteger(b.id) || !STATUSES.includes(b.status)) return json({ ok: false }, HSEC, 400);
    await env.DB.prepare("UPDATE submissions SET status = ?1, note = ?2, updated = ?3 WHERE id = ?4 AND status != 'pending'")
      .bind(b.status, String(b.note || '').slice(0, 1000), new Date().toISOString(), b.id).run();
    return json({ ok: true }, HSEC);
  }
  if (url.pathname === '/review/delete' && req.method === 'POST') {
    const o = req.headers.get('Origin');
    if ((o && o !== url.origin) || !(req.headers.get('Content-Type') || '').startsWith('application/json')) return json({ ok: false }, HSEC, 403);
    let b; try { b = await req.json(); } catch { return json({ ok: false }, HSEC, 400); }
    if (!Number.isInteger(b.id)) return json({ ok: false }, HSEC, 400);
    await env.DB.prepare('DELETE FROM submissions WHERE id = ?1').bind(b.id).run();
    return json({ ok: true }, HSEC);
  }
  return json({ ok: false }, HSEC, 404);
}

const REVIEW_HTML = `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>مراجعة أدوات المجتمع</title><style>
body{font:15px/1.7 system-ui,"Segoe UI",Tahoma,sans-serif;margin:0;background:#f5f5f1;color:#1d1f1c}
header{background:#123524;color:#fff;padding:14px 20px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header b{font-size:17px}header select,header button{font:inherit;padding:5px 10px;border-radius:8px;border:0}
main{max-width:980px;margin:0 auto;padding:18px}
.card{background:#fff;border:1px solid #dcded6;border-radius:14px;padding:16px 18px;margin-bottom:14px}
.card h2{margin:0 0 4px;font-size:19px}.meta{color:#5d665f;font-size:13px}
.st{display:inline-block;padding:1px 10px;border-radius:99px;font-size:12px;background:#eef2eb}
.st.new{background:#fbf0cf}.st.approved{background:#dff1d8}.st.rejected{background:#f6dcdc}.st.published{background:#d7e6f7}
dl{display:grid;grid-template-columns:150px 1fr;gap:4px 12px;margin:10px 0}dt{color:#5d665f}dd{margin:0;white-space:pre-wrap;word-break:break-word}
.acts{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.acts button{font:inherit;padding:6px 12px;border-radius:8px;border:1px solid #c8ccc2;background:#fff;cursor:pointer}
.acts input{flex:1;min-width:200px;font:inherit;padding:6px 10px;border:1px solid #c8ccc2;border-radius:8px}
.who{background:#eef5ec;border:1px solid #cfe0c9;border-radius:10px;padding:10px 14px;margin:10px 0}.who b{display:block;margin-bottom:4px;color:#123524}
.who dl{margin:0}
.empty{color:#5d665f;text-align:center;padding:40px}a{color:#1b5e3b}
</style></head><body><header><b>مراجعة أدوات المجتمع</b><label>الحالة <select id="f"><option value="new">جديدة</option><option value="approved">موافَق عليها</option>
<option value="published">منشورة</option><option value="rejected">مرفوضة</option><option value="">الكل</option></select></label><button id="r">تحديث</button><span id="u"></span></header>
<main id="m"></main><script>
const L={name:'اسم الأداة',type:'النوع',cat:'المجال',summary:'وصف في سطر',problem:'المشكلة',features:'المميزات',usage:'طريقة الاستخدام',commands:'الأوامر',platform:'يعمل على',url:'الرابط',license:'الرخصة',licenseOther:'رخصة أخرى',source:'الكود متاح',version:'الإصدار',media:'صور/فيديو',roadmap:'خطة التطوير',limits:'حدود معروفة',faq:'أسئلة شائعة',note:'ملاحظة للمراجع'};
const W={author:'الاسم الظاهر',about:'من هو وماذا يعمل',profile:'بروفايله المهني',role:'صلته بالأداة',permission:'الإذن',country:'الدولة',links:'روابط عامة'};
const V={type:{lisp:'ليسب أو ملف أوتوكاد',python:'كود بايثون أو سكريبت',qgis:'إضافة QGIS',arcgis:'أداة ArcGIS',excel:'شيت إكسل أو ماكرو',web:'أداة ويب',app:'تطبيق موبايل أو ديسكتوب',template:'قالب أو مكتبة رموز',other:'أخرى'},cat:{lisp:'ليسبات أوتوكاد',cad:'أوتوكاد وCivil 3D',excel:'Excel',gis:'GIS وKML',gnss:'GNSS',drone:'الدرون',scan:'الليزر سكانر وسحابة النقاط',pm:'إدارة المشاريع',other:'أخرى'},source:{yes:'نعم',no:'لا'},license:{freeware:'مجانية ومغلقة المصدر',other:'أخرى'},role:{author:'هو المطوّر',team:'من فريق التطوير',permission:'يشاركها بإذن صاحبها'}};
const S={new:'جديدة',approved:'موافَق عليها',rejected:'مرفوضة',published:'منشورة'};
const m=document.getElementById('m'),f=document.getElementById('f');
function el(t,a,...k){const e=document.createElement(t);Object.assign(e,a||{});k.forEach(x=>e.append(x));return e}
async function load(){m.textContent='...';const r=await fetch('/review/list?status='+encodeURIComponent(f.value));if(!r.ok){m.textContent='تعذّر التحميل';return}
const d=await r.json();document.getElementById('u').textContent=d.user;m.textContent='';if(!d.rows.length){m.append(el('p',{className:'empty',textContent:'لا توجد مشاركات هنا.'}));return}
for(const s of d.rows){const row=(dl,k,v)=>{const dd=el('dd');v=(V[k]&&V[k][v])||v;
if((k==='url'||k==='media'||k==='links'||k==='profile')){v.split(/\\s+/).forEach(x=>{if(/^https?:\\/\\//.test(x)){dd.append(el('a',{href:x,textContent:x,target:'_blank',rel:'noopener noreferrer'}),' ')}else dd.append(x+' ')})}else dd.textContent=v;
dl.append(el('dt',{textContent:(L[k]||W[k])}),dd)};
const wl=el('dl');wl.append(el('dt',{textContent:'الإيميل (خاص)'}),el('dd',{},el('a',{href:'mailto:'+s.email,textContent:s.email})));for(const k in W){if(s.data[k])row(wl,k,s.data[k])}
const dl=el('dl');for(const k in L){if(s.data[k])row(dl,k,s.data[k])}
const who=el('section',{className:'who'},el('b',{textContent:'صاحب الأداة'}),wl);
const note=el('input',{value:s.note||'',placeholder:'ملاحظة (اختياري)'});
const set=st=>async()=>{const r=await fetch('/review/set',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:s.id,status:st,note:note.value})});if(r.ok)load();else alert('تعذّر الحفظ')};
const del=async()=>{if(!confirm('حذف المشاركة نهائيًا؟'))return;const r=await fetch('/review/delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:s.id})});if(r.ok)load()};
const copy=()=>navigator.clipboard.writeText(JSON.stringify({id:s.id,lang:s.lang,...s.data},null,1));
const acts=el('div',{className:'acts'},note,el('button',{textContent:'موافقة',onclick:set('approved')}),el('button',{textContent:'رفض',onclick:set('rejected')}),
el('button',{textContent:'تم النشر',onclick:set('published')}),el('button',{textContent:'نسخ البيانات',onclick:copy}),el('button',{textContent:'حذف',onclick:del}));
m.append(el('article',{className:'card'},el('h2',{textContent:'#'+s.id+' · '+s.data.name}),
el('div',{className:'meta'},el('span',{className:'st '+s.status,textContent:S[s.status]||s.status}),' · '+s.created.slice(0,16).replace('T',' ')+' · '+s.lang),who,dl,acts))}}
f.onchange=load;document.getElementById('r').onclick=load;load();
</script></body></html>`;
