/* Trigpoint license server — Cloudflare Worker + D1 + KV (free plan).
   Speaks the activation protocol already built into the apps' vault.js (Baseline template):
     POST /api/activate   {code, device, app, ver[, plat]}  -> {token}
     GET  /api/pack       Authorization: Bearer <token>    -> encrypted full version for this device
     POST /api/check      {token}                          -> {status:"active", current} | {error:"revoked"|"device_removed"}
     POST /api/deactivate {token}                          -> {ok:true}   (frees the device's slot = a transfer)
   Plus:
     POST /webhook/polar  Polar order + benefit events (purchase record, refunds)
     GET  /admin          private page for manual sales, freeing slots, revoking (ADMIN_TOKEN)
     GET  /api/health
   Rules: a code works for one app; one active Android and one active Windows device per code;
   user transfers are limited per year (TRANSFERS_PER_YEAR, default 2); refunded or revoked keys stop
   at the app's next online check. Polar keys are checked with Polar; manual codes (TS-...) live here. */
import { codeFingerprint } from './codes.js';
import { signToken, readToken, contentKey, wrapKey, sealPack, gzipWithPrefix, sha256, randomId, manualCode, isManualCode, sameText } from './crypto.js';
import { validateKey, verifyWebhook } from './polar.js';
import { adminAsset } from './admin.js';

const SCHEMA = [
  "CREATE TABLE IF NOT EXISTS licenses (lic TEXT PRIMARY KEY, code TEXT NOT NULL UNIQUE, app TEXT NOT NULL, source TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'active', polar_key_id TEXT, customer_id TEXT, buyer TEXT, email TEXT, note TEXT, created TEXT NOT NULL, polar_checked TEXT, phone TEXT, amount REAL, currency TEXT, method TEXT, bundle TEXT, ref TEXT, commission_pct REAL)",
  "CREATE INDEX IF NOT EXISTS licenses_email ON licenses (email)",
  "CREATE INDEX IF NOT EXISTS licenses_polar ON licenses (polar_key_id)",
  "CREATE TABLE IF NOT EXISTS devices (id INTEGER PRIMARY KEY AUTOINCREMENT, lic TEXT NOT NULL, device TEXT NOT NULL, plat TEXT NOT NULL, ver TEXT, activated TEXT NOT NULL, last_seen TEXT, removed TEXT, removed_by TEXT)",
  "CREATE INDEX IF NOT EXISTS devices_lic ON devices (lic, removed)",
  "CREATE TABLE IF NOT EXISTS orders (id TEXT PRIMARY KEY, created TEXT NOT NULL, email TEXT, product TEXT, amount INTEGER, currency TEXT, status TEXT NOT NULL DEFAULT 'paid', raw TEXT, ref TEXT, commission_pct REAL)",
  "CREATE TABLE IF NOT EXISTS partners (code TEXT PRIMARY KEY, name TEXT NOT NULL, phone TEXT, discount_pct REAL NOT NULL DEFAULT 20, commission_pct REAL NOT NULL DEFAULT 20, polar_discount_id TEXT, active INTEGER NOT NULL DEFAULT 1, note TEXT, created TEXT NOT NULL)",
  "CREATE TABLE IF NOT EXISTS events (id TEXT PRIMARY KEY, type TEXT, received TEXT NOT NULL)",
  "CREATE TABLE IF NOT EXISTS hits (k TEXT PRIMARY KEY, n INTEGER NOT NULL, until INTEGER NOT NULL)"
];
let schemaReady = false;
export function resetSchemaForTests() { schemaReady = false; }
async function ensureSchema(env) {
  if (schemaReady) return;
  await env.DB.batch(SCHEMA.map(s => env.DB.prepare(s)));
  /* columns added after the first release: a database made before them gets them here once */
  for (const [t, c, type] of [['licenses', 'ref', 'TEXT'], ['orders', 'ref', 'TEXT'], ['licenses', 'commission_pct', 'REAL'], ['orders', 'commission_pct', 'REAL']]) {
    const cols = (await env.DB.prepare(`PRAGMA table_info(${t})`).all()).results || [];
    if (!cols.some(x => x.name === c)) { try { await env.DB.prepare(`ALTER TABLE ${t} ADD COLUMN ${c} ${type}`).run(); } catch (e) { /* added by a parallel request */ } }
  }
  await env.DB.prepare('CREATE INDEX IF NOT EXISTS licenses_ref ON licenses (ref)').run();
  schemaReady = true;
}

const now = () => new Date().toISOString();
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET,POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type,Authorization', 'Access-Control-Max-Age': '86400' };
const json = (data, status = 200, extra = {}) => new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...CORS, ...extra } });
const fail = (error, status = 400) => json({ error }, status);

function apps(env) {
  try { return typeof env.APPS === 'string' ? JSON.parse(env.APPS) : (env.APPS || {}); } catch { return {}; }
}
const PLATS = ['android', 'win'];
function platformOf(req, body) {
  const p = String(body.plat || body.platform || '').toLowerCase();
  if (p === 'android') return 'android';
  if (p === 'win' || p === 'win32' || p === 'windows') return 'win';
  const ua = req.headers.get('User-Agent') || '';
  if (/Android/i.test(ua)) return 'android';
  if (/Windows/i.test(ua)) return 'win';
  return 'other';
}
/* discount code typed by the buyer (site launch code, a marketer's code, ...): letters, digits and dashes, upper case */
const normRef = v => String(v == null ? '' : v).toUpperCase().replace(/[^A-Z0-9-]/g, '').slice(0, 40) || null;
/* codes that belong to the site itself, so a marketer can never be given one */
const RESERVED_CODES = ['LAUNCH10'];
const isGift = method => /^هدية/.test(String(method || '').trim());
const r2 = n => Math.round(n * 100) / 100;
/* A bundle's price shared over its apps by their list prices, so stopping one app takes off that app's part only.
   The last app takes the rounding difference: the parts always add up to the total. */
const LIST_PRICE = { 'baseline-pmp': 32, waypoint107: 35, benchmarkgisp: 39 };
export function splitAmount(total, list) {
  const all = list.reduce((t, a) => t + (LIST_PRICE[a] || 35), 0);
  let left = total;
  return list.map((a, i) => { const part = i === list.length - 1 ? r2(left) : r2(total * (LIST_PRICE[a] || 35) / all); left -= part; return part; });
}
async function readJson(req) { try { return await req.json(); } catch { return {}; } }

async function tooMany(env, req, bucket, limit) {
  const ip = req.headers.get('CF-Connecting-IP') || 'none';
  const hour = Math.floor(Date.now() / 3600e3);
  const k = bucket + ':' + Array.from((await sha256(ip + '|' + (env.PACK_SECRET || ''))).slice(0, 8), b => b.toString(16).padStart(2, '0')).join('') + ':' + hour;
  const row = await env.DB.prepare("INSERT INTO hits (k, n, until) VALUES (?1, 1, ?2) ON CONFLICT(k) DO UPDATE SET n = n + 1 RETURNING n").bind(k, (hour + 1) * 3600).first();
  if (Math.random() < 0.02) await env.DB.prepare('DELETE FROM hits WHERE until < ?1').bind(Math.floor(Date.now() / 1000)).run();
  return row && row.n > limit;
}

/* Polar re-check for keys bought on Polar: at most once per POLAR_RECHECK_HOURS (default 24). */
async function stillValid(env, lic) {
  if (lic.status !== 'active') return false;
  if (lic.source !== 'polar') return true;
  const hours = Number(env.POLAR_RECHECK_HOURS || 24);
  if (lic.polar_checked && Date.now() - Date.parse(lic.polar_checked) < hours * 3600e3) return true;
  let v;
  try { v = await validateKey(env, lic.code); } catch { return true; }   // Polar unreachable: keep the buyer working
  if (v.status !== 'granted') {
    await env.DB.prepare("UPDATE licenses SET status = 'revoked', note = trim(coalesce(note,'') || ' polar:missing ' || ?2) WHERE lic = ?1").bind(lic.lic, now()).run();
    return false;
  }
  await env.DB.prepare('UPDATE licenses SET polar_checked = ?2 WHERE lic = ?1').bind(lic.lic, now()).run();
  return true;
}

async function issueToken(env, lic, dev, plat) {
  const ck = await contentKey(env, lic.app, lic.lic);
  const payload = { v: 1, app: lic.app, dev, lic: lic.lic, buyer: lic.buyer || '', wk: await wrapKey(lic.app, lic.lic, dev, ck), iat: Math.floor(Date.now() / 1000) };
  if (PLATS.includes(plat)) payload.plat = plat;
  return signToken(env, payload);
}

async function activate(req, env) {
  const body = await readJson(req);
  const code = String(body.code || '').trim().toUpperCase();
  const dev = String(body.device || '').trim();
  const app = String(body.app || '').trim();
  const cfg = apps(env)[app];
  if (!cfg) return fail('invalid_code');
  if (!code || code.length > 128 || !dev || dev.length > 128) return fail('invalid_code');
  if (await tooMany(env, req, 'act', Number(env.ACTIVATE_PER_HOUR || 20))) return fail('server', 429);

  let lic = await env.DB.prepare('SELECT * FROM licenses WHERE code = ?1').bind(code).first();
  if (!lic) {
    if (isManualCode(code)) return fail('invalid_code');
    /* Polar not set up yet (or no Polar benefit for this app): an unknown code is simply a wrong code,
       not a server problem. Only when Polar is configured can it be a Polar key worth asking about. */
    if (!env.POLAR_TOKEN || !env.POLAR_ORG_ID || !(cfg.benefits || []).length) return fail('invalid_code');
    let v;
    try { v = await validateKey(env, code); } catch { return fail('server', 503); }
    if (v.status !== 'granted' || !(cfg.benefits || []).includes(v.benefit_id)) return fail('invalid_code');
    const row = { lic: 'L' + randomId(9), buyer: v.name || v.email || '' };
    await env.DB.prepare("INSERT OR IGNORE INTO licenses (lic, code, app, source, status, polar_key_id, customer_id, buyer, email, created, polar_checked) VALUES (?1, ?2, ?3, 'polar', 'active', ?4, ?5, ?6, ?7, ?8, ?8)")
      .bind(row.lic, code, app, v.id, v.customer_id, row.buyer, v.email, now()).run();
    lic = await env.DB.prepare('SELECT * FROM licenses WHERE code = ?1').bind(code).first();
  }
  if (!lic || lic.app !== app) return fail('invalid_code');
  if (!(await stillValid(env, lic))) return fail('revoked', 403);

  const plat = platformOf(req, body);
  const active = (await env.DB.prepare('SELECT * FROM devices WHERE lic = ?1 AND removed IS NULL').bind(lic.lic).all()).results || [];
  const same = active.find(d => d.device === dev);
  if (same) {
    await env.DB.prepare('UPDATE devices SET last_seen = ?2, ver = ?3, plat = ?4 WHERE id = ?1').bind(same.id, now(), String(body.ver || ''), plat === 'other' ? same.plat : plat).run();
    return json({ token: await issueToken(env, lic, dev, plat === 'other' ? same.plat : plat) });
  }
  const slotTaken = plat === 'other' ? active.length >= 2 : active.some(d => d.plat === plat);
  if (slotTaken || active.length >= 2) return fail('device_limit', 403);
  const yearAgo = new Date(Date.now() - 365 * 864e5).toISOString();
  const moves = await env.DB.prepare("SELECT count(*) AS n FROM devices WHERE lic = ?1 AND removed_by = 'user' AND removed > ?2").bind(lic.lic, yearAgo).first();
  if ((moves?.n || 0) > Number(env.TRANSFERS_PER_YEAR ?? 2)) return fail('device_limit', 403);
  await env.DB.prepare('INSERT INTO devices (lic, device, plat, ver, activated, last_seen) VALUES (?1, ?2, ?3, ?4, ?5, ?5)').bind(lic.lic, dev, plat, String(body.ver || ''), now()).run();
  return json({ token: await issueToken(env, lic, dev, plat) });
}

/* Token -> license + active device, or an error response. */
async function fromToken(env, token) {
  const p = await readToken(env, token);
  if (!p) return { err: fail('bad_token', 401) };
  const lic = await env.DB.prepare('SELECT * FROM licenses WHERE lic = ?1').bind(p.lic).first();
  if (!lic || lic.app !== p.app) return { err: fail('revoked', 403) };
  const dev = await env.DB.prepare('SELECT * FROM devices WHERE lic = ?1 AND device = ?2 ORDER BY id DESC LIMIT 1').bind(p.lic, p.dev).first();
  return { p, lic, dev };
}
const bearer = req => (req.headers.get('Authorization') || '').replace(/^Bearer\s+/i, '');

async function currentPack(env, app) {
  const ver = await env.PACKS.get('current:' + app);
  if (!ver) return null;
  const meta = await env.PACKS.get(`meta:${app}:${ver}`, 'json');
  const rest = await env.PACKS.get(`pack:${app}:${ver}`, 'arrayBuffer');
  if (!meta || !rest) return null;
  return { ver, meta, rest: new Uint8Array(rest) };
}

async function pack(req, env) {
  const t = await fromToken(env, bearer(req));
  if (t.err) return t.err;
  if (!t.dev || t.dev.removed) return fail('device_removed', 403);
  if (!(await stillValid(env, t.lic))) return fail('revoked', 403);
  const pk = await currentPack(env, t.lic.app);
  if (!pk) return fail('server', 503);
  const gz = gzipWithPrefix(`{"lic":${JSON.stringify(t.lic.lic)},`, pk.rest, pk.meta.crc, pk.meta.len);
  const sealed = await sealPack(await contentKey(env, t.lic.app, t.lic.lic), t.lic.lic, gz);
  await env.DB.prepare('UPDATE devices SET last_seen = ?2 WHERE id = ?1').bind(t.dev.id, now()).run();
  return new Response(sealed, { headers: { 'Content-Type': 'application/octet-stream', 'Content-Length': String(sealed.length), 'Cache-Control': 'no-store', ...CORS } });
}

async function check(req, env) {
  const body = await readJson(req);
  const t = await fromToken(env, body.token);
  if (t.err) return t.err;
  if (!(await stillValid(env, t.lic))) return fail('revoked', 403);
  if (!t.dev || t.dev.removed) return fail('device_removed', 403);
  await env.DB.prepare('UPDATE devices SET last_seen = ?2 WHERE id = ?1').bind(t.dev.id, now()).run();
  return json({ status: 'active', current: (await env.PACKS.get('current:' + t.lic.app)) || null });
}

async function deactivate(req, env) {
  const body = await readJson(req);
  const t = await fromToken(env, body.token);
  if (t.err) return t.err;
  if (t.dev && !t.dev.removed) await env.DB.prepare("UPDATE devices SET removed = ?2, removed_by = 'user' WHERE id = ?1").bind(t.dev.id, now()).run();
  return json({ ok: true });
}

/* the marketer's commission rate right now; kept with each sale, so a later change does not touch old sales */
async function partnerPct(env, ref) {
  return ref ? (await env.DB.prepare('SELECT commission_pct FROM partners WHERE code = ?1').bind(ref).first())?.commission_pct ?? null : null;
}

/* ---- Polar webhooks: purchase record + refunds ---- */
async function webhook(req, env) {
  const raw = await req.text();
  if (!(await verifyWebhook(env, req, raw))) return new Response('bad signature', { status: 403 });
  let ev; try { ev = JSON.parse(raw); } catch { return new Response('bad json', { status: 400 }); }
  const id = req.headers.get('webhook-id');
  /* the event is marked as handled only after it was saved: if the database fails, Polar's retry is processed */
  if (await env.DB.prepare('SELECT id FROM events WHERE id = ?1').bind(id).first()) return new Response('duplicate', { status: 202 });
  const d = ev.data || {};
  const refund = ev.type === 'order.refunded';
  if (refund || ev.type === 'order.paid' || (ev.type === 'order.updated' && d.status === 'paid')) {
    const email = d.customer?.email || d.customer_email || null;
    const product = d.product?.name || (d.items || []).map(i => i.label).join(' + ') || null;
    /* the discount code used at Polar's checkout, so the sale counts for that code's marketer */
    let ref = normRef(d.discount?.code);
    if (!ref && d.discount_id) ref = (await env.DB.prepare('SELECT code FROM partners WHERE polar_discount_id = ?1').bind(String(d.discount_id)).first())?.code || null;
    /* a refund can arrive before its "paid" event: it is saved as a refunded order, and the late "paid" does not undo it */
    await env.DB.prepare(`INSERT INTO orders (id, created, email, product, amount, currency, status, raw, ref, commission_pct) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)
      ON CONFLICT(id) DO ${refund ? 'UPDATE SET status = ?7' : 'NOTHING'}`)
      .bind(d.id, d.created_at || now(), email, product, d.total_amount ?? d.amount ?? null, d.currency || null, refund ? (d.status && d.status !== 'paid' ? d.status : 'refunded') : 'paid', raw.slice(0, 20000), ref, await partnerPct(env, ref)).run();
  } else if (ev.type === 'benefit_grant.revoked') {
    const keyId = d.properties?.license_key_id;
    if (keyId) await env.DB.prepare("UPDATE licenses SET status = 'revoked', note = trim(coalesce(note,'') || ' grant revoked ' || ?2) WHERE polar_key_id = ?1 AND status <> 'revoked'").bind(keyId, now()).run();
  }
  await env.DB.prepare('INSERT OR IGNORE INTO events (id, type, received) VALUES (?1, ?2, ?3)').bind(id, ev.type || '', now()).run();
  return new Response('ok', { status: 202 });
}

/* ---- Admin API (Bearer ADMIN_TOKEN). Put /admin behind Cloudflare Access as well when possible. ---- */
async function admin(req, env, url) {
  const asset = adminAsset(url.pathname);
  if (asset) return asset;
  if (!env.ADMIN_TOKEN || env.ADMIN_TOKEN.length < 24 || !sameText(bearer(req), env.ADMIN_TOKEN)) return json({ error: 'forbidden' }, 403);
  const route = url.pathname.replace(/^\/admin\/api\//, '');
  if (route === 'upload-pack' && req.method === 'POST') {
    /* one app version's full content, prepared in the activation tool from the app's full.json
       (deflate-raw of `"ver":...,"data":...}` + its crc32 and length, as tools/make-pack.mjs does) */
    const app = String(url.searchParams.get('app') || ''), ver = String(url.searchParams.get('ver') || '');
    const crc = Number(req.headers.get('X-Pack-Crc')), len = Number(req.headers.get('X-Pack-Len'));
    if (!apps(env)[app]) return json({ error: 'unknown app' }, 400);
    if (!/^[0-9A-Za-z._-]{1,32}$/.test(ver)) return json({ error: 'bad version' }, 400);
    if (!Number.isInteger(crc) || crc < 0 || crc > 0xffffffff || !Number.isInteger(len) || len < 20) return json({ error: 'bad meta' }, 400);
    const bytes = new Uint8Array(await req.arrayBuffer());
    if (bytes.length < 20 || bytes.length > 24 * 1024 * 1024) return json({ error: 'size' }, 413);
    await env.PACKS.put(`pack:${app}:${ver}`, bytes);
    await env.PACKS.put(`meta:${app}:${ver}`, JSON.stringify({ crc, len }));
    if (url.searchParams.get('current') !== '0') await env.PACKS.put('current:' + app, ver);
    return json({ ok: true, app, ver, bytes: bytes.length, current: (await env.PACKS.get('current:' + app)) || null });
  }
  const body = req.method === 'POST' ? await readJson(req) : {};
  if (route === 'find') {
    const q = String(url.searchParams.get('q') || '').trim();
    if (q.length < 3) return json({ licenses: [] });
    const like = '%' + q + '%';
    const lics = (await env.DB.prepare('SELECT *, (SELECT sum(b.amount) FROM licenses b WHERE b.bundle = licenses.bundle) AS bundle_total FROM licenses WHERE code = ?1 OR lic = ?3 OR bundle = ?3 OR ref = ?1 OR email LIKE ?2 OR buyer LIKE ?2 OR note LIKE ?2 OR phone LIKE ?4 ORDER BY created DESC LIMIT 50').bind(q.toUpperCase(), like, q, q.replace(/\D/g, '').length >= 6 ? '%' + q.replace(/\D/g, '').slice(-9) + '%' : '-').all()).results || [];
    for (const l of lics) l.devices = (await env.DB.prepare('SELECT * FROM devices WHERE lic = ?1 ORDER BY id').bind(l.lic).all()).results || [];
    const orders = (await env.DB.prepare('SELECT id, created, email, product, amount, currency, status FROM orders WHERE email LIKE ?1 OR id = ?2 ORDER BY created DESC LIMIT 20').bind(like, q).all()).results || [];
    return json({ licenses: lics, orders });
  }
  if (route === 'issue' && req.method === 'POST') {
    /* one app ({app}) or a bundle ({apps:[...]}: one code per app, sharing one bundle id) */
    const list = Array.isArray(body.apps) ? [...new Set(body.apps.map(String))] : [String(body.app || '')];
    if (!list.length || list.length > 3 || list.some(a => !apps(env)[a])) return json({ error: 'unknown app' }, 400);
    const bundle = list.length > 1 ? 'B' + randomId(7) : null;
    const gift = isGift(body.method), empty = body.amount === '' || body.amount == null;
    if (!gift && !empty && !(isFinite(+body.amount) && +body.amount >= 0)) return json({ error: 'المبلغ لازم يكون رقم، ومن غير سالب' }, 400);
    const amt = gift ? 0 : empty ? null : r2(+body.amount);
    const parts = amt == null ? list.map(() => null) : splitAmount(amt, list);
    const ref = normRef(body.ref), pct = await partnerPct(env, ref);
    const cut = (v, n) => String(v == null ? '' : v).trim().slice(0, n);
    const codes = [], rows = [];
    for (const app of list) {
      const code = manualCode(), lic = 'L' + randomId(9);
      rows.push(env.DB.prepare("INSERT INTO licenses (lic, code, app, source, status, buyer, email, note, created, phone, amount, currency, method, bundle, ref, commission_pct) VALUES (?1, ?2, ?3, 'manual', 'active', ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14)")
        .bind(lic, code, app, cut(body.buyer, 120), cut(body.email, 200) || null, cut(body.note, 500), now(), cut(body.phone, 30).replace(/[^\d+]/g, '') || null,
          parts[codes.length], cut(body.currency, 3).toUpperCase() || null, cut(body.method, 40) || null, bundle, ref, pct));
      codes.push({ code, lic, app });
    }
    await env.DB.batch(rows);   // all the codes of a bundle, or none
    return json(bundle ? { bundle, codes } : codes[0]);
  }
  if (route === 'recent') {
    const app = String(url.searchParams.get('app') || ''), onlyBundles = url.searchParams.get('bundle') === '1' ? 1 : 0;
    const skip = Math.max(0, Math.floor(+url.searchParams.get('skip')) || 0), size = 30;
    const rows = (await env.DB.prepare("SELECT l.lic, l.code, l.app, l.source, l.status, l.buyer, l.phone, l.email, l.amount, l.currency, l.method, l.bundle, l.ref, l.note, l.created, (SELECT sum(b.amount) FROM licenses b WHERE b.bundle = l.bundle) AS bundle_total, (SELECT count(*) FROM devices d WHERE d.lic = l.lic AND d.removed IS NULL) AS active FROM licenses l WHERE (?1 = '' OR l.app = ?1) AND (?2 = 0 OR l.bundle IS NOT NULL) ORDER BY l.created DESC, l.rowid DESC LIMIT ?3 OFFSET ?4").bind(app, onlyBundles, size + 1, skip).all()).results || [];
    return json({ licenses: rows.slice(0, size), more: rows.length > size });
  }
  if (route === 'export') {
    const rows = (await env.DB.prepare("SELECT l.created, l.app, l.code, l.lic, l.source, l.status, l.buyer, l.phone, l.email, l.amount, l.currency, l.method, l.bundle, l.ref, l.note, (SELECT group_concat(d.plat || ':' || d.device || ':' || d.activated || CASE WHEN d.removed IS NULL THEN '' ELSE ':removed ' || d.removed END, ' | ') FROM devices d WHERE d.lic = l.lic) AS devices FROM licenses l ORDER BY l.created").all()).results || [];
    const cols = ['created', 'app', 'code', 'lic', 'source', 'status', 'buyer', 'phone', 'email', 'amount', 'currency', 'method', 'bundle', 'ref', 'note', 'devices'];
    const cell = v => { v = v == null ? '' : String(v); if (/^[=+\-@\t\r]/.test(v)) v = "'" + v; return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    const csv = '\ufeff' + [cols.join(','), ...rows.map(r => cols.map(c => cell(r[c])).join(','))].join('\r\n');
    return new Response(csv, { headers: { 'Content-Type': 'text/csv; charset=utf-8', 'Content-Disposition': 'attachment; filename="trigpoint-sales.csv"', 'Cache-Control': 'no-store' } });
  }
  if (route === 'free' && req.method === 'POST') {
    const r = await env.DB.prepare("UPDATE devices SET removed = ?3, removed_by = 'admin' WHERE lic = ?1 AND removed IS NULL AND (?2 = '' OR plat = ?2 OR device = ?2)").bind(String(body.lic || ''), String(body.plat || body.device || ''), now()).run();
    return json({ freed: r.meta?.changes ?? 0 });
  }
  if ((route === 'revoke' || route === 'restore') && req.method === 'POST') {
    const st = route === 'revoke' ? 'revoked' : 'active';
    const r = await env.DB.prepare("UPDATE licenses SET status = ?2, note = trim(coalesce(note,'') || ' ' || ?3), polar_checked = NULL WHERE lic = ?1").bind(String(body.lic || ''), st, `${route} ${now()} ${String(body.reason || '').slice(0, 200)}`).run();
    return json({ changed: r.meta?.changes ?? 0 });
  }
  if (route === 'partner-save' && req.method === 'POST') {
    /* add or edit a marketer: their discount code, the buyer's discount and their commission (on what the buyer paid) */
    const code = normRef(body.code);
    if (!code || !/^[A-Z0-9]{3,40}$/.test(code)) return json({ error: 'الكود حروف إنجليزي وأرقام بس، من 3 حروف أو أكتر' }, 400);
    if (RESERVED_CODES.includes(code)) return json({ error: 'ده كود الموقع العام، اختار كود تاني للمسوّق' }, 400);
    const pct = (v, d) => { const n = v === '' || v == null ? d : +v; return isFinite(n) && n >= 0 && n <= 100 ? Math.round(n * 100) / 100 : null; };
    const disc = pct(body.discount_pct, 20), comm = pct(body.commission_pct, 20);
    if (disc == null || comm == null) return json({ error: 'النسبة لازم تكون بين 0 و 100' }, 400);
    const name = String(body.name || '').trim().slice(0, 120);
    if (!name) return json({ error: 'اكتب اسم المسوّق' }, 400);
    /* new rate = new sales only: older sales saved without a rate keep the one that applied until now */
    const was = await partnerPct(env, code);
    if (was != null && was !== comm) await env.DB.batch(['licenses', 'orders'].map(t => env.DB.prepare(`UPDATE ${t} SET commission_pct = ?2 WHERE ref = ?1 AND commission_pct IS NULL`).bind(code, was)));
    await env.DB.prepare(`INSERT INTO partners (code, name, phone, discount_pct, commission_pct, polar_discount_id, active, note, created) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)
      ON CONFLICT(code) DO UPDATE SET name = ?2, phone = ?3, discount_pct = ?4, commission_pct = ?5, polar_discount_id = ?6, active = ?7, note = ?8`)
      .bind(code, name, String(body.phone || '').replace(/[^\d+]/g, '').slice(0, 30) || null, disc, comm, String(body.polar_discount_id || '').trim().slice(0, 64) || null,
        body.active === false || body.active === 0 ? 0 : 1, String(body.note || '').slice(0, 500), now()).run();
    return json({ ok: true, code, fingerprint: await codeFingerprint(code) });
  }
  if (route === 'partners') {
    /* sales per discount code, with each marketer's commission on the amounts actually paid.
       Counts active manual sales (gifts are not sales) and paid Polar orders. In a bundle, only the apps still active count. */
    const partners = (await env.DB.prepare('SELECT * FROM partners ORDER BY created').all()).results || [];
    const man = (await env.DB.prepare("SELECT lic, app, bundle, ref, currency, amount, status, method, commission_pct FROM licenses WHERE ref IS NOT NULL AND source = 'manual' ORDER BY rowid").all()).results || [];
    const pol = (await env.DB.prepare("SELECT ref, upper(currency) AS currency, coalesce(amount, 0) / 100.0 AS amount, commission_pct FROM orders WHERE ref IS NOT NULL AND status = 'paid'").all()).results || [];
    const groups = {};
    for (const l of man) (groups[l.bundle || l.lic] = groups[l.bundle || l.lic] || []).push(l);
    /* bundles sold before the price was shared carry it all on the first code */
    for (const g of Object.values(groups)) if (g.length > 1 && g.some(l => l.amount == null) && g.some(l => l.amount != null)) {
      const parts = splitAmount(g.reduce((t, l) => t + (l.amount || 0), 0), g.map(l => l.app)); g.forEach((l, i) => { l.amount = parts[i]; });
    }
    const rate = Object.fromEntries(partners.map(p => [p.code, p.commission_pct])), byRef = {};
    const add = (list) => {
      const k = list[0].ref, e = byRef[k] = byRef[k] || { code: k, sales: 0, paid: {}, commission: {} };
      e.sales++;
      for (const l of list) {
        const cur = l.currency || '?', v = +l.amount || 0;
        e.paid[cur] = (e.paid[cur] || 0) + v;
        e.commission[cur] = (e.commission[cur] || 0) + v * (l.commission_pct ?? rate[k] ?? 0) / 100;
      }
    };
    for (const g of Object.values(groups)) { const live = g.filter(l => l.status === 'active' && !isGift(l.method)); if (live.length) add(live); }
    for (const o of pol) add([o]);
    for (const e of Object.values(byRef)) for (const m of [e.paid, e.commission]) for (const c of Object.keys(m)) m[c] = r2(m[c]);
    const rows = partners.map(p => {
      const { sales, paid, commission } = byRef[p.code] || { sales: 0, paid: {}, commission: {} }; delete byRef[p.code];
      return { ...p, sales, paid, commission };
    });
    for (const e of Object.values(byRef)) delete e.commission;
    return json({ partners: rows, other: Object.values(byRef) });
  }
  if (route === 'stats') {
    const a = await env.DB.prepare("SELECT app, source, status, count(*) AS n FROM licenses GROUP BY app, source, status").all();
    const d = await env.DB.prepare("SELECT plat, count(*) AS n FROM devices WHERE removed IS NULL GROUP BY plat").all();
    const packs = {};
    for (const id of Object.keys(apps(env))) packs[id] = (await env.PACKS.get('current:' + id)) || null;
    return json({ licenses: a.results, devices: d.results, packs });
  }
  return json({ error: 'not found' }, 404);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS') return new Response(null, { headers: CORS });
    try {
      if (url.pathname === '/api/health') return json({ ok: true, apps: Object.keys(apps(env)) });
      await ensureSchema(env);
      if (url.pathname === '/api/activate' && req.method === 'POST') return await activate(req, env);
      if (url.pathname === '/api/pack' && req.method === 'GET') return await pack(req, env);
      if (url.pathname === '/api/check' && req.method === 'POST') return await check(req, env);
      if (url.pathname === '/api/deactivate' && req.method === 'POST') return await deactivate(req, env);
      if (url.pathname === '/webhook/polar' && req.method === 'POST') return await webhook(req, env);
      if (url.pathname === '/admin' || url.pathname.startsWith('/admin/')) return await admin(req, env, url);
      return fail('not_found', 404);
    } catch (e) {
      console.log('error', url.pathname, String(e && e.stack || e));
      return fail('server', 500);
    }
  }
};
