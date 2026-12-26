/* End-to-end test of the license server in Node 22, with no Cloudflare account and no Polar account:
   - D1 is node:sqlite in memory, KV is a Map, Polar is a fake answering fetch().
   - The "app" side re-does exactly what vault.js in Baseline PMP 2.7.4 does with a token and a pack
     (verify the ECDSA token, check app/device/platform, unwrap the content key, decrypt, gunzip).
   Run:  node --no-warnings license/test/run.mjs */
import { DatabaseSync } from 'node:sqlite';
import { deflateRawSync, crc32 } from 'node:zlib';
import worker from '../src/index.js';
import { b64u, resetKeyCache } from '../src/crypto.js';

let pass = 0, failN = 0;
const ok = (cond, name, extra = '') => { if (cond) { pass++; console.log('  ok  ', name); } else { failN++; console.log('  FAIL', name, extra); } };

/* ---- fake D1 ---- */
function d1() {
  const db = new DatabaseSync(':memory:');
  const stmt = (sql, args = []) => ({
    bind: (...a) => stmt(sql, a),
    async first() { return db.prepare(sql).get(...args) ?? null; },
    async all() { return { results: db.prepare(sql).all(...args) }; },
    async run() { const r = db.prepare(sql).run(...args); return { meta: { changes: Number(r.changes) } }; },
    _exec() { const p = db.prepare(sql); return /^\s*(select|insert.*returning)/i.test(sql) ? p.all(...args) : p.run(...args); }
  });
  return { prepare: sql => stmt(sql), async batch(list) { return list.map(s => s._exec()); }, _db: db };
}
/* ---- fake KV ---- */
function kv() {
  const m = new Map();
  return {
    async get(k, type) { if (!m.has(k)) return null; const v = m.get(k); if (type === 'json') return JSON.parse(typeof v === 'string' ? v : Buffer.from(v).toString()); if (type === 'arrayBuffer') return (typeof v === 'string' ? Buffer.from(v) : v).buffer.slice(0); return typeof v === 'string' ? v : Buffer.from(v).toString(); },
    async put(k, v) { m.set(k, v); }
  };
}

/* ---- keys, env ---- */
const { subtle } = globalThis.crypto;
const kp = await subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
const priv = await subtle.exportKey('jwk', kp.privateKey);
const serverKeyJwk = { kty: 'EC', crv: 'P-256', x: priv.x, y: priv.y };
const BEN = { pmp: '11111111-1111-1111-1111-111111111111', wp: '22222222-2222-2222-2222-222222222222', gisp: '33333333-3333-3333-3333-333333333333' };
const WHSEC = 'whsec_' + Buffer.from('webhook-test-secret-32-bytes-long!!').toString('base64');
const env = {
  DB: d1(), PACKS: kv(),
  SERVER_KEY_JWK: JSON.stringify(priv), PACK_SECRET: 'pack-secret-for-tests', POLAR_TOKEN: 'polar_oat_test', POLAR_ORG_ID: 'org-test',
  POLAR_WEBHOOK_SECRET: WHSEC, ADMIN_TOKEN: 'admin-token-for-tests-0123456789',
  POLAR_API: 'https://polar.fake', TRANSFERS_PER_YEAR: '2', POLAR_RECHECK_HOURS: '24', ACTIVATE_PER_HOUR: '20',
  APPS: JSON.stringify({ 'baseline-pmp': { benefits: [BEN.pmp] }, waypoint107: { benefits: [BEN.wp] }, benchmarkgisp: { benefits: [BEN.gisp] } })
};
resetKeyCache();

/* ---- fake Polar ---- */
const polarKeys = new Map([
  ['PMP-AAAA-1111', { benefit_id: BEN.pmp, email: 'buyer1@example.com', name: 'Buyer One' }],
  ['WP107-BBBB-2222', { benefit_id: BEN.wp, email: 'buyer2@example.com', name: null }],
  ['PMP-CCCC-3333', { benefit_id: BEN.pmp, email: 'buyer3@example.com', name: 'Buyer Three' }]
]);
let polarDown = false, polarCalls = 0;
globalThis.fetch = async (url, init) => {
  if (String(url).startsWith('https://polar.fake/v1/license-keys/validate')) {
    polarCalls++;
    if (polarDown) return new Response('{}', { status: 500 });
    if (init.headers.Authorization !== 'Bearer polar_oat_test') return new Response('{}', { status: 401 });
    const b = JSON.parse(init.body);
    const k = polarKeys.get(b.key);
    if (!k || b.organization_id !== 'org-test') return new Response('{"detail":"not found"}', { status: 404 });
    return new Response(JSON.stringify({ id: 'lk_' + b.key, status: 'granted', benefit_id: k.benefit_id, customer_id: 'cus_' + k.email, customer: { email: k.email, name: k.name } }), { status: 200 });
  }
  throw new Error('unexpected fetch ' + url);
};

/* ---- the paid content for one version ---- */
const CONTENT = { lessons: Array.from({ length: 26 }, (_, i) => ({ id: 'l' + i, text: 'درس ' + i + ' '.repeat(10) + 'x'.repeat(2000) })), questions: Array.from({ length: 2059 }, (_, i) => ({ id: 'q' + i, q: 'Question ' + i + ' — سؤال', a: [1, 2, 3, 4], expl: 'شرح '.repeat(80) })) };
const DATA = { CONTENT, VISUALS: { v: 1 }, AUDIO: { k: 'audio-key-xyz' } };
function uploadPack(app, ver) {
  const rest = Buffer.from(`"ver":${JSON.stringify(ver)},"data":${JSON.stringify(DATA)}}`, 'utf8');
  env.PACKS.put(`pack:${app}:${ver}`, new Uint8Array(deflateRawSync(rest, { level: 9 })));
  env.PACKS.put(`meta:${app}:${ver}`, JSON.stringify({ crc: crc32(rest), len: rest.length }));
  env.PACKS.put('current:' + app, ver);
  return rest.length;
}
const contentBytes = uploadPack('baseline-pmp', '2.7.4');

/* ---- the app side, as in vault.js ---- */
const te = new TextEncoder(), td = new TextDecoder();
async function appVerify(token, appId, dev, plat) {
  try {
    const [t, a] = token.trim().split('.');
    const k = await subtle.importKey('jwk', serverKeyJwk, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify']);
    if (!await subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, k, b64u.dec(a), te.encode(t))) return null;
    const n = JSON.parse(td.decode(b64u.dec(t)));
    return n.v !== 1 || n.app !== appId || n.dev !== dev || (n.plat && plat && n.plat !== plat) ? null : n;
  } catch { return null; }
}
async function appOpenPack(bytes, t) {
  const sha = async s => new Uint8Array(await subtle.digest('SHA-256', te.encode(s)));
  const w = b64u.dec(t.wk);
  const kek = await subtle.importKey('raw', await sha('baseline-dk|' + t.app + '|' + t.lic + '|' + t.dev), 'AES-GCM', false, ['decrypt']);
  const ck = await subtle.importKey('raw', new Uint8Array(await subtle.decrypt({ name: 'AES-GCM', iv: w.slice(0, 12) }, kek, w.slice(12))), 'AES-GCM', false, ['decrypt']);
  if (td.decode(bytes.slice(0, 4)) !== 'BLP1') throw new Error('bad pack');
  const plain = await subtle.decrypt({ name: 'AES-GCM', iv: bytes.slice(4, 16), additionalData: te.encode(t.lic) }, ck, bytes.slice(16));
  const txt = await new Response(new Blob([plain]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
  const n = JSON.parse(txt);
  if (n.lic !== t.lic || !n.data || !n.data.CONTENT) throw new Error('bad pack');
  return n;
}

/* ---- request helpers ---- */
const UA = { android: 'Mozilla/5.0 (Linux; Android 14; SM-A546E Build/UP1A; wv) AppleWebKit/537.36 Chrome/131.0 Mobile Safari/537.36', win: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Electron/33.0 Safari/537.36' };
let ipN = 0;
async function call(path, { method = 'POST', body, ua = UA.android, auth, headers = {}, ip } = {}) {
  const h = { 'Content-Type': 'application/json', 'User-Agent': ua, 'CF-Connecting-IP': ip || '10.0.0.' + (++ipN % 250), ...headers };
  if (auth) h.Authorization = 'Bearer ' + auth;
  const r = await worker.fetch(new Request('https://license.test' + path, { method, headers: h, body: body === undefined ? undefined : (typeof body === 'string' ? body : JSON.stringify(body)) }), env);
  const ct = r.headers.get('Content-Type') || '';
  return { status: r.status, headers: r.headers, body: ct.includes('json') ? await r.json() : new Uint8Array(await r.arrayBuffer()) };
}
const activate = (code, device, app = 'baseline-pmp', ua = UA.android, extra = {}) => call('/api/activate', { body: { code, device, app, ver: '2.7.4', ...extra }, ua });

console.log('Activation and the full version');
let r = await activate('pmp-aaaa-1111', 'A1A1-A1A1-A1A1-A1A1');
ok(r.status === 200 && r.body.token, 'Polar key activates on Android (code typed in lower case)', JSON.stringify(r.body));
const tokA = r.body.token;
const pA = await appVerify(tokA, 'baseline-pmp', 'A1A1-A1A1-A1A1-A1A1', 'android');
ok(pA && pA.plat === 'android' && pA.buyer === 'Buyer One', 'app accepts the token (signature, app, device, platform, buyer)');
ok(!(await appVerify(tokA, 'baseline-pmp', 'A1A1-A1A1-A1A1-A1A1', 'win')), 'the same token is refused by a Windows copy');
ok(!(await appVerify(tokA, 'baseline-pmp', 'OTHER-DEVICE', 'android')), 'the same token is refused on another device');
const t0 = performance.now();
r = await call('/api/pack', { method: 'GET', auth: tokA });
const packMs = performance.now() - t0;
ok(r.status === 200 && r.headers.get('Content-Length') === String(r.body.length), 'pack downloads with Content-Length', r.status);
let opened = null; try { opened = await appOpenPack(r.body, pA); } catch (e) { console.log(e); }
ok(opened && opened.ver === '2.7.4' && JSON.stringify(opened.data) === JSON.stringify(DATA), 'app decrypts and unzips the pack to the exact content');
console.log(`        content ${(contentBytes / 1e6).toFixed(2)} MB, pack ${(r.body.length / 1e6).toFixed(2)} MB, server time ${packMs.toFixed(1)} ms in Node (includes D1 + KV fakes)`);
r = await call('/api/pack', { method: 'GET', auth: tokA.slice(0, -3) + 'AAA' });
ok(r.status === 401 && r.body.error === 'bad_token', 'a changed token is refused');

console.log('One Android + one Windows');
r = await activate('PMP-AAAA-1111', 'W1W1-W1W1-W1W1-W1W1', 'baseline-pmp', UA.win);
ok(r.status === 200, 'same code activates one Windows PC');
const tokW = r.body.token;
ok(!!(await appVerify(tokW, 'baseline-pmp', 'W1W1-W1W1-W1W1-W1W1', 'win')), 'Windows token carries plat "win"');
r = await activate('PMP-AAAA-1111', 'A2A2-A2A2-A2A2-A2A2');
ok(r.status === 403 && r.body.error === 'device_limit', 'a second Android phone is refused (device_limit)');
r = await activate('PMP-AAAA-1111', 'W2W2', 'baseline-pmp', UA.win);
ok(r.status === 403 && r.body.error === 'device_limit', 'a second Windows PC is refused');
r = await activate('PMP-AAAA-1111', 'A1A1-A1A1-A1A1-A1A1');
ok(r.status === 200, 'reinstall on the same phone works again (same Device ID)');
r = await activate('PMP-AAAA-1111', 'A3A3', 'baseline-pmp', 'curl/8', { plat: 'android' });
ok(r.status === 403, 'an explicit plat value is honoured too');

console.log('Wrong codes');
r = await activate('WP107-BBBB-2222', 'A9', 'baseline-pmp');
ok(r.status === 400 && r.body.error === 'invalid_code', 'a Waypoint 107 key does not open Baseline PMP');
r = await activate('WP107-BBBB-2222', 'A9', 'waypoint107');
ok(r.status === 200, 'the Waypoint 107 key opens Waypoint 107');
r = await activate('NOPE-0000', 'A9');
ok(r.status === 400 && r.body.error === 'invalid_code', 'an unknown key is invalid_code');
r = await activate('TS-0000-0000-0000-0000', 'A9');
ok(r.status === 400 && r.body.error === 'invalid_code', 'an unknown manual code is invalid_code (no Polar call)');
r = await activate('PMP-AAAA-1111', 'A9', 'some-other-app');
ok(r.status === 400, 'an unknown app id is refused');
polarDown = true;
r = await activate('PMP-CCCC-3333', 'A5');
ok(r.status === 503 && r.body.error === 'server', 'Polar down on first use -> "server", nothing stored');
polarDown = false;

console.log('Check and transfers');
r = await call('/api/check', { body: { token: tokA } });
ok(r.status === 200 && r.body.status === 'active' && r.body.current === '2.7.4', 'check says active + current version');
r = await call('/api/deactivate', { body: { token: tokA } });
ok(r.status === 200 && r.body.ok, 'transfer button frees the Android slot');
r = await call('/api/check', { body: { token: tokA } });
ok(r.status === 403 && r.body.error === 'device_removed', 'old phone gets device_removed at its next check');
r = await call('/api/pack', { method: 'GET', auth: tokA });
ok(r.status === 403, 'old phone cannot download the pack any more');
let tok = (await activate('PMP-AAAA-1111', 'A2A2-A2A2-A2A2-A2A2')).body.token;
ok(!!tok, 'new phone activates (transfer 1)');
await call('/api/deactivate', { body: { token: tok } });
tok = (await activate('PMP-AAAA-1111', 'A3A3-A3A3-A3A3-A3A3')).body.token;
ok(!!tok, 'transfer 2 works');
await call('/api/deactivate', { body: { token: tok } });
r = await activate('PMP-AAAA-1111', 'A4A4-A4A4-A4A4-A4A4');
ok(r.status === 403 && r.body.error === 'device_limit', 'transfer 3 in the same year is refused (contact support)');

console.log('Admin');
const adm = (path, body) => call('/admin/api/' + path, { method: body ? 'POST' : 'GET', body, auth: env.ADMIN_TOKEN });
r = await call('/admin/api/stats', { method: 'GET', auth: 'wrong-token-wrong-token-wrong' });
ok(r.status === 403, 'admin refuses a wrong token');
r = await call('/admin', { method: 'GET' });
ok(r.status === 301 && r.headers.get('Location') === '/admin/', '/admin sends to the installable tool at /admin/');
r = await call('/admin/', { method: 'GET' });
const page = Buffer.from(r.body).toString();
ok(r.status === 200 && page.includes('<html') && !page.includes(env.ADMIN_TOKEN) && /connect-src 'self'/.test(r.headers.get('Content-Security-Policy') || ''), 'activation tool page loads with a strict CSP and holds no secret');
r = await call('/admin/manifest.webmanifest', { method: 'GET' });
const man = r.body instanceof Uint8Array ? JSON.parse(Buffer.from(r.body).toString()) : r.body;
ok(r.status === 200 && man.display === 'standalone' && man.start_url === '/admin/' && man.icons.some(i => i.sizes === '512x512'), 'installable: web manifest with 192/512 icons');
r = await call('/admin/sw.js', { method: 'GET' });
ok(r.status === 200 && /javascript/.test(r.headers.get('Content-Type')) && Buffer.from(r.body).toString().includes('/admin/api/'), 'service worker served and skips the admin API');
r = await call('/admin/icon-512.png', { method: 'GET' });
ok(r.status === 200 && r.body[1] === 0x50 && r.body[2] === 0x4e, 'app icon is a PNG');
const licA = pA.lic;
r = await adm('find?q=buyer1@example.com');
ok(r.status === 200 && r.body.licenses.length === 1 && r.body.licenses[0].devices.length >= 4, 'find by email shows the purchase with every device and transfer');
r = await adm('free', { lic: licA, plat: 'android' });
r = await activate('PMP-AAAA-1111', 'A4A4-A4A4-A4A4-A4A4');
ok(r.status === 403, 'nothing to free when no phone is active; limit still applies');
r = await adm('restore', { lic: licA });
env.DB._db.prepare("UPDATE devices SET removed = '2025-01-01T00:00:00Z' WHERE lic = ? AND removed_by = 'user'").run(licA);
r = await activate('PMP-AAAA-1111', 'A4A4-A4A4-A4A4-A4A4');
ok(r.status === 200, 'transfers older than a year no longer count');
const tokA4 = r.body.token;
r = await adm('free', { lic: licA, plat: 'android' });
ok(r.status === 200 && r.body.freed === 1, 'admin frees a lost phone (not counted as a transfer)');
r = await activate('PMP-AAAA-1111', 'A5A5-A5A5-A5A5-A5A5');
ok(r.status === 200, 'buyer activates the replacement phone');
r = await adm('issue', { app: 'benchmarkgisp', buyer: 'WhatsApp buyer', email: 'wa@example.com', note: 'bank transfer 123' });
ok(r.status === 200 && /^TS-/.test(r.body.code), 'manual sale issues a TS- code', JSON.stringify(r.body));
const manual = r.body.code;
const before = polarCalls;
r = await activate(manual, 'G1', 'benchmarkgisp', UA.win);
ok(r.status === 200 && polarCalls === before, 'manual code activates without asking Polar');
r = await adm('revoke', { lic: (await appVerify(r.body.token, 'benchmarkgisp', 'G1', 'win')).lic, reason: 'test' });
ok(r.body.changed === 1, 'admin can revoke');
r = await activate(manual, 'G1', 'benchmarkgisp', UA.win);
ok(r.status === 403 && r.body.error === 'revoked', 'revoked code stops working');

console.log('Wrong codes before Polar is set up');
{
  const saved = { t: env.POLAR_TOKEN, o: env.POLAR_ORG_ID, a: env.APPS };
  const before = polarCalls;
  env.POLAR_TOKEN = ''; env.POLAR_ORG_ID = '';
  r = await activate('WRONG-CODE-123', 'X1', 'waypoint107', UA.android);
  ok(r.status === 400 && r.body.error === 'invalid_code', 'no Polar account yet: a mistyped code is invalid_code, not a server error', JSON.stringify(r.body));
  r = await activate('ts-abcd-efgh-jkmn-pqrs', 'X1', 'waypoint107', UA.android);
  ok(r.status === 400 && r.body.error === 'invalid_code', 'no Polar account yet: an unknown TS code is invalid_code');
  env.POLAR_TOKEN = saved.t; env.POLAR_ORG_ID = saved.o;
  env.APPS = JSON.stringify({ 'baseline-pmp': { benefits: [] }, waypoint107: { benefits: [] }, benchmarkgisp: { benefits: [] } });
  r = await activate('WRONG-CODE-123', 'X1', 'waypoint107', UA.android);
  ok(r.status === 400 && r.body.error === 'invalid_code' && polarCalls === before, 'Polar set up but no benefit for the app: invalid_code without asking Polar');
  env.APPS = saved.a;
  polarDown = true;
  r = await activate('WRONG-CODE-123', 'X1', 'waypoint107', UA.android);
  ok(r.status === 503 && r.body.error === 'server', 'Polar set up and down: still "server" (try again later)');
  polarDown = false;
}

console.log('Activation tool (manual sales)');
r = await adm('issue', { app: 'waypoint107', buyer: 'أحمد', phone: '+20 101 234 5678', amount: '1750', currency: 'egp', method: 'InstaPay', note: 'ref 998' });
ok(r.status === 200 && /^TS-/.test(r.body.code) && r.body.app === 'waypoint107', 'sale with phone, amount, currency and payment method');
const wpCode = r.body.code;
r = await adm('find?q=01012345678');
ok(r.body.licenses.length === 1 && r.body.licenses[0].code === wpCode && r.body.licenses[0].phone === '+201012345678' && r.body.licenses[0].amount === 1750 && r.body.licenses[0].currency === 'EGP' && r.body.licenses[0].method === 'InstaPay', 'find by the local phone number (without country code)');
r = await adm('find?q=abc');
ok(!r.body.licenses.some(l => l.code === wpCode), 'a short text search does not match every phone');
r = await adm('issue', { apps: ['baseline-pmp', 'waypoint107', 'benchmarkgisp'], buyer: 'Bundle buyer', phone: '966500000000', amount: 63.6, currency: 'USD', method: 'بطاقة / Polar' });
ok(r.status === 200 && r.body.bundle && r.body.codes.length === 3 && new Set(r.body.codes.map(c => c.app)).size === 3, 'bundle sale issues 3 codes, one per app', JSON.stringify(r.body));
const bundle = r.body;
r = await adm('find?q=' + bundle.bundle);
ok(r.body.licenses.length === 3 && Math.round(r.body.licenses.reduce((t, l) => t + l.amount, 0) * 100) / 100 === 63.6 && r.body.licenses.every(l => l.amount > 0 && Math.abs(l.bundle_total - 63.6) < 1e-9), 'bundle codes share one bundle id; their parts add up to the price paid');
r = await activate(bundle.codes.find(c => c.app === 'waypoint107').code, 'W9', 'waypoint107', UA.win);
ok(r.status === 200, 'bundle code activates its own app');
r = await activate(bundle.codes.find(c => c.app === 'waypoint107').code, 'W9b', 'baseline-pmp', UA.android);
ok(r.status === 400 && r.body.error === 'invalid_code', 'a bundle code does not open another app');
r = await adm('issue', { app: 'nope', buyer: 'x' });
ok(r.status === 400, 'unknown app refused');
r = await adm('issue', { apps: ['waypoint107', 'nope'], buyer: 'x' });
ok(r.status === 400, 'bundle with an unknown app refused (nothing issued)');
r = await adm('recent?app=waypoint107');
ok(r.status === 200 && r.body.licenses.some(l => l.code === wpCode) && r.body.licenses.every(l => l.app === 'waypoint107') && r.body.licenses.some(l => l.active === 1), 'recent sales per app, with active device count');
r = await call('/admin/api/export', { method: 'GET', auth: env.ADMIN_TOKEN });
const csv = Buffer.from(r.body).toString();
ok(r.status === 200 && csv.startsWith('\ufeffcreated,app,code') && csv.includes(wpCode) && csv.includes('win:W9'), 'sales export opens in Excel (CSV with devices)');
await adm('issue', { app: 'waypoint107', buyer: '=HYPERLINK("x")' });
r = await call('/admin/api/export', { method: 'GET', auth: env.ADMIN_TOKEN });
ok(Buffer.from(r.body).toString().includes(`"'=HYPERLINK(""x"")"`), 'export defuses spreadsheet formulas in names');
r = await call('/admin/api/export', { method: 'GET', auth: 'wrong-token-wrong-token-wrong' });
ok(r.status === 403, 'export needs the admin token');

console.log('Content upload from the tool');
{
  const full = { ver: '1.0.0', data: { CONTENT: { q: ['Waypoint question 1', 'سؤال 2'] }, VISUALS: {}, AUDIO: { k: 'wk-audio' } } };
  const rest = Buffer.from(`"ver":${JSON.stringify(full.ver)},"data":${JSON.stringify(full.data)}}`, 'utf8');
  const up = (q, h, b, auth = env.ADMIN_TOKEN) => worker.fetch(new Request('https://license.test/admin/api/upload-pack?' + q, { method: 'POST', headers: { Authorization: 'Bearer ' + auth, 'Content-Type': 'application/octet-stream', ...h }, body: b }), env);
  let u = await up('app=waypoint107&ver=1.0.0', { 'X-Pack-Crc': String(crc32(rest)), 'X-Pack-Len': String(rest.length) }, deflateRawSync(rest), 'wrong-token-wrong-token-wrong');
  ok(u.status === 403, 'content upload needs the admin token');
  u = await up('app=nope&ver=1.0.0', { 'X-Pack-Crc': '1', 'X-Pack-Len': '99' }, deflateRawSync(rest));
  ok(u.status === 400, 'content upload refuses an unknown app');
  u = await up('app=waypoint107&ver=1.0.0', { 'X-Pack-Crc': String(crc32(rest)), 'X-Pack-Len': String(rest.length) }, deflateRawSync(rest));
  const uj = await u.json();
  ok(u.status === 200 && uj.current === '1.0.0', 'content uploaded from the tool becomes the current version', JSON.stringify(uj));
  const sale = await adm('issue', { app: 'waypoint107', buyer: 'Pack test' });
  r = await activate(sale.body.code, 'WP-PACK-TEST-0001', 'waypoint107', UA.android, { plat: 'android' });
  const pt = await appVerify(r.body.token, 'waypoint107', 'WP-PACK-TEST-0001', 'android');
  r = await call('/api/pack', { method: 'GET', headers: { Authorization: 'Bearer ' + r.body.token } });
  let opened = null; try { opened = await appOpenPack(r.body, pt); } catch (e) { opened = String(e); }
  ok(opened && opened.ver === '1.0.0' && opened.data.CONTENT.q[1] === 'سؤال 2', 'the app opens the uploaded content with its TS code', JSON.stringify(opened).slice(0, 200));
}

console.log('Refunds');
polarKeys.delete('PMP-AAAA-1111');
r = await call('/api/check', { body: { token: tokW } });
ok(r.status === 200, 'within 24 h of the last Polar check the app keeps working');
env.DB._db.prepare("UPDATE licenses SET polar_checked = '2025-01-01T00:00:00Z' WHERE lic = ?").run(licA);
r = await call('/api/check', { body: { token: tokW } });
ok(r.status === 403 && r.body.error === 'revoked', 'after a refund, the next daily check returns revoked');

/* webhooks */
async function hook(event, { secret = WHSEC, id = 'msg_' + Math.random(), ts = Math.floor(Date.now() / 1000) } = {}) {
  const raw = JSON.stringify(event);
  const { createHmac } = await import('node:crypto');
  const sig = createHmac('sha256', Buffer.from(secret.replace('whsec_', ''), 'base64')).update(`${id}.${ts}.${raw}`).digest('base64');
  return call('/webhook/polar', { body: raw, headers: { 'webhook-id': id, 'webhook-timestamp': String(ts), 'webhook-signature': 'v1,' + sig } });
}
r = await hook({ type: 'order.paid', data: { id: 'ord_1', status: 'paid', created_at: '2026-12-20T10:00:00Z', customer: { email: 'buyer3@example.com' }, product: { name: 'Baseline PMP' }, total_amount: 3200, currency: 'usd' } });
ok(r.status === 202, 'signed order.paid accepted');
r = await adm('find?q=buyer3@example.com');
ok(r.body.orders.length === 1 && r.body.orders[0].amount === 3200, 'order is in the purchase record');
r = await hook({ type: 'order.paid', data: { id: 'ord_2' } }, { secret: 'whsec_' + Buffer.from('wrong').toString('base64') });
ok(r.status === 403, 'webhook with a wrong signature is refused');
r = await hook({ type: 'order.paid', data: { id: 'ord_3' } }, { ts: Math.floor(Date.now() / 1000) - 3600 });
ok(r.status === 403, 'webhook older than 5 minutes is refused');
r = await activate('PMP-CCCC-3333', 'A7A7-A7A7-A7A7-A7A7');
const t3 = r.body.token;
r = await hook({ type: 'benefit_grant.revoked', data: { id: 'bg_1', properties: { license_key_id: 'lk_PMP-CCCC-3333' } } });
r = await call('/api/check', { body: { token: t3 } });
ok(r.status === 403 && r.body.error === 'revoked', 'benefit_grant.revoked stops that key at once');

console.log('Discount codes and marketers');
r = await adm('partner-save', { code: 'ahmed20', name: 'Ahmed', phone: '+20 100 000 0000', discount_pct: 20, commission_pct: 20 });
ok(r.status === 200 && r.body.code === 'AHMED20' && /^[0-9a-f]{16}$/.test(r.body.fingerprint), 'marketer saved, code upper-cased, fingerprint for the site');
{ const { createHash } = await import('node:crypto'); ok(r.body.fingerprint === createHash('sha256').update('trigpoint-code|AHMED20').digest('hex').slice(0, 16), 'fingerprint matches the one shop.js computes'); }
r = await adm('partner-save', { code: 'A-1', name: 'x' }); ok(r.status === 400, 'marketer code must be letters and digits (Polar rule)');
r = await adm('partner-save', { code: 'SARA20', name: '' }); ok(r.status === 400, 'marketer needs a name');
r = await adm('partner-save', { code: 'SARA20', name: 'Sara', polar_discount_id: 'disc_sara' });
r = await adm('issue', { app: 'baseline-pmp', buyer: 'P1', amount: 1280, currency: 'EGP', method: 'InstaPay', ref: 'ahmed20' });
ok(r.status === 200, 'sale issued with a marketer code');
const refLic = r.body.lic;
r = await adm('issue', { app: 'waypoint107', buyer: 'P2', amount: 28, currency: 'USD', method: 'Polar', ref: 'AHMED20' });
r = await adm('issue', { apps: ['baseline-pmp', 'waypoint107', 'benchmarkgisp'], buyer: 'P3', amount: 3180, currency: 'EGP', method: 'InstaPay', ref: 'AHMED20' });
r = await adm('issue', { app: 'benchmarkgisp', buyer: 'P4', amount: 1755, currency: 'EGP', method: 'InstaPay', ref: 'launch10' });
r = await hook({ type: 'order.paid', data: { id: 'ord_ref1', created_at: new Date().toISOString(), customer: { email: 'x@example.com' }, product: { name: 'Benchmark GISP' }, total_amount: 3120, currency: 'usd', discount_id: 'disc_sara' } });
r = await hook({ type: 'order.paid', data: { id: 'ord_ref2', created_at: new Date().toISOString(), total_amount: 2880, currency: 'usd', discount: { code: 'ahmed20' } } });
r = await adm('partners');
{
  const P = Object.fromEntries(r.body.partners.map(p => [p.code, p]));
  ok(P.AHMED20.sales === 4, 'AHMED20: 4 sales (2 manual apps, 1 bundle counted once, 1 Polar order)', JSON.stringify(P.AHMED20));
  ok(P.AHMED20.paid.EGP === 4460 && P.AHMED20.paid.USD === 56.8, 'paid per currency (bundle amount once)', JSON.stringify(P.AHMED20.paid));
  ok(P.AHMED20.commission.EGP === 892 && P.AHMED20.commission.USD === 11.36, '20% commission on what was paid', JSON.stringify(P.AHMED20.commission));
  ok(P.SARA20.sales === 1 && P.SARA20.commission.USD === 6.24, 'Polar order matched to the marketer by its Polar discount id', JSON.stringify(P.SARA20));
  ok(r.body.other.length === 1 && r.body.other[0].code === 'LAUNCH10' && r.body.other[0].sales === 1, 'site launch code listed apart, no commission');
}
await adm('revoke', { lic: refLic, reason: 'refund' });
r = await adm('partners');
ok(r.body.partners.find(p => p.code === 'AHMED20').paid.EGP === 3180, 'a revoked (refunded) sale stops counting for commission');
r = await adm('find?q=AHMED20'); ok(r.body.licenses.length >= 3, 'search finds sales by discount code');
r = await call('/admin/api/export', { method: 'GET', auth: env.ADMIN_TOKEN });
ok(Buffer.from(r.body).toString().split('\r\n')[0].includes(',ref,'), 'export has the discount code column');
{ /* a database made before the ref column existed gets it on first use */
  const { DatabaseSync } = await import('node:sqlite');
  const old = d1(); old._db.exec("CREATE TABLE licenses (lic TEXT PRIMARY KEY, code TEXT NOT NULL UNIQUE, app TEXT NOT NULL, source TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'active', polar_key_id TEXT, customer_id TEXT, buyer TEXT, email TEXT, note TEXT, created TEXT NOT NULL, polar_checked TEXT, phone TEXT, amount REAL, currency TEXT, method TEXT, bundle TEXT); CREATE TABLE orders (id TEXT PRIMARY KEY, created TEXT NOT NULL, email TEXT, product TEXT, amount INTEGER, currency TEXT, status TEXT NOT NULL DEFAULT 'paid', raw TEXT)");
  const { resetSchemaForTests } = await import('../src/index.js');
  resetSchemaForTests();
  const env2 = { ...env, DB: old };
  const rr = await worker.fetch(new Request('https://license.test/admin/api/issue', { method: 'POST', headers: { Authorization: 'Bearer ' + env.ADMIN_TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify({ app: 'baseline-pmp', buyer: 'Old', ref: 'AHMED20' }) }), env2);
  ok(rr.status === 200 && old._db.prepare('SELECT ref, commission_pct FROM licenses').get().ref === 'AHMED20', 'old database gets the ref column and keeps working');
  resetSchemaForTests();
}

console.log('Fixes of 25 Dec 2026');
{
  const who = async c => (await adm('partners')).body.partners.find(p => p.code === c);
  await adm('partner-save', { code: 'NOUR20', name: 'Nour', commission_pct: 20 });
  r = await adm('issue', { apps: ['baseline-pmp', 'waypoint107', 'benchmarkgisp'], buyer: 'B', amount: 3180, currency: 'EGP', method: 'InstaPay', ref: 'NOUR20' });
  const c = Object.fromEntries(r.body.codes.map(x => [x.app, x.lic]));
  await adm('revoke', { lic: c['baseline-pmp'] });
  let p = await who('NOUR20');
  ok(p.sales === 1 && p.paid.EGP === 2220 && p.commission.EGP === 444, 'stopping the first app of a bundle takes off only its part (960)', JSON.stringify(p));
  await adm('restore', { lic: c['baseline-pmp'] }); await adm('revoke', { lic: c.waypoint107 }); p = await who('NOUR20');
  ok(p.paid.EGP === 2130 && p.commission.EGP === 426, 'stopping the second app takes off its part (1050)', JSON.stringify(p));
  await adm('revoke', { lic: c['baseline-pmp'] }); await adm('revoke', { lic: c.benchmarkgisp }); p = await who('NOUR20');
  ok(p.sales === 0 && !p.commission.EGP, 'a fully stopped bundle is no sale at all');
  for (const x of Object.values(c)) await adm('restore', { lic: x });
  env.DB._db.prepare('UPDATE licenses SET amount = CASE WHEN lic = ? THEN 3180 ELSE NULL END, commission_pct = NULL WHERE bundle = (SELECT bundle FROM licenses WHERE lic = ?)').run(c['baseline-pmp'], c['baseline-pmp']);
  await adm('revoke', { lic: c['baseline-pmp'] }); p = await who('NOUR20');
  ok(p.paid.EGP === 2220, 'a bundle sold before this fix is shared the same way', JSON.stringify(p));
  await adm('restore', { lic: c['baseline-pmp'] });
  await adm('partner-save', { code: 'NOUR20', name: 'Nour', commission_pct: 10 }); p = await who('NOUR20');
  ok(p.commission_pct === 10 && p.commission.EGP === 636, 'a new commission rate leaves old sales alone (also those saved without a rate)', JSON.stringify(p));
  await adm('issue', { app: 'baseline-pmp', buyer: 'N', amount: 1280, currency: 'EGP', ref: 'NOUR20' }); p = await who('NOUR20');
  ok(p.commission.EGP === 764, 'and applies to new sales (636 + 128)', JSON.stringify(p));
  r = await adm('issue', { app: 'waypoint107', buyer: 'Gift', amount: 1750, currency: 'EGP', method: 'هدية / تجربة', ref: 'NOUR20' });
  const g = (await adm('find?q=' + r.body.code)).body.licenses[0]; p = await who('NOUR20');
  ok(g.amount === 0 && p.sales === 2 && p.commission.EGP === 764, 'a gift is saved as 0 and is not a sale', JSON.stringify([g.amount, p]));
  for (const bad of [-500, 'abc']) { r = await adm('issue', { app: 'waypoint107', buyer: 'x', amount: bad }); ok(r.status === 400, 'amount refused: ' + bad); }
  r = await adm('partner-save', { code: 'LAUNCH10', name: 'x' }); ok(r.status === 400, 'the site launch code cannot become a marketer code');
  r = await adm('issue', { apps: ['waypoint107', 'benchmarkgisp'], buyer: 'Two', amount: 51.8, currency: 'USD' });
  const two = (await adm('find?q=' + r.body.bundle)).body.licenses;
  ok(two.length === 2 && Math.round(two.reduce((t, l) => t + l.amount, 0) * 100) === 5180, 'a bundle of two apps');
  for (let i = 0; i < 34; i++) await adm('issue', { app: 'waypoint107', buyer: 'M' + i, amount: 1750, currency: 'EGP' });
  r = await adm('recent?bundle=1'); ok(r.body.licenses.length >= 5 && r.body.licenses.every(l => l.bundle), 'bundles stay listed after 34 newer sales');
  const p1 = (await adm('recent?app=waypoint107')).body, p2 = (await adm('recent?app=waypoint107&skip=30')).body;
  ok(p1.licenses.length === 30 && p1.more && p2.licenses.length >= 6 && !p2.licenses.some(l => p1.licenses.some(x => x.lic === l.lic)), 'older sales on the next page, none twice');
  /* the database fails once while a paid order is saved, then Polar retries the same event */
  const real = env.DB; let broken = true;
  const wrap = (q, st) => ({ bind: (...x) => wrap(q, st.bind(...x)), first: () => st.first(), all: () => st.all(), run: async () => { if (broken && /INTO orders/.test(q)) { broken = false; throw new Error('D1 temporary'); } return st.run(); }, _exec: () => st._exec() });
  env.DB = { ...real, prepare: q => wrap(q, real.prepare(q)) };
  const paid = id => ({ type: 'order.paid', data: { id, status: 'paid', customer: { email: id + '@example.com' }, total_amount: 3200, currency: 'usd', discount: { code: 'NOUR20' } } });
  const a1 = await hook(paid('retry1'), { id: 'm-retry' }), a2 = await hook(paid('retry1'), { id: 'm-retry' }), a3 = await hook(paid('retry1'), { id: 'm-retry' });
  env.DB = real;
  const count = id => real._db.prepare('SELECT count(*) AS n FROM orders WHERE id = ?').get(id).n;
  ok(a1.status === 500 && a2.status === 202 && a3.status === 202 && count('retry1') === 1, 'an order survives a database failure: saved on the retry, once');
  await hook({ type: 'order.refunded', data: { ...paid('early').data, status: 'refunded' } }); await hook(paid('early'));
  const o = (await adm('find?q=early@example.com')).body.orders; p = await who('NOUR20');
  ok(o.length === 1 && o[0].status === 'refunded' && p.paid.USD === 32, 'a refund that arrives before the payment stays a refund', JSON.stringify([o, p.paid]));
}

console.log('Abuse limit');
let last;
for (let i = 0; i < 22; i++) last = await call('/api/activate', { body: { code: 'GUESS-' + i, device: 'X', app: 'baseline-pmp' }, ip: '203.0.113.9' });
ok(last.status === 429, 'more than 20 activation tries per hour from one address are refused');

console.log(`\n${pass} passed, ${failN} failed`);
process.exit(failN ? 1 : 0);
