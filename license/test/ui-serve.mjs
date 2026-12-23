/* Local server for the UI test: the real worker with in-memory D1/KV. Run: node --no-warnings license/test/ui-serve.mjs */
import http from 'node:http';
import { DatabaseSync } from 'node:sqlite';
const worker = (await import('../src/index.js')).default;
function d1() {
  const db = new DatabaseSync(':memory:');
  const stmt = (sql, args = []) => ({ bind: (...a) => stmt(sql, a), async first() { return db.prepare(sql).get(...args) ?? null; }, async all() { return { results: db.prepare(sql).all(...args) }; }, async run() { const r = db.prepare(sql).run(...args); return { meta: { changes: Number(r.changes) } }; }, _exec() { const p = db.prepare(sql); return /^\s*(select|insert.*returning)/i.test(sql) ? p.all(...args) : p.run(...args); } });
  return { prepare: sql => stmt(sql), async batch(l) { return l.map(s => s._exec()); } };
}
const m = new Map();
const kv = { async get(k) { return m.get(k) ?? null; }, async put(k, v) { m.set(k, v); } };
const kp = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
const env = { DB: d1(), PACKS: kv, SERVER_KEY_JWK: JSON.stringify(await crypto.subtle.exportKey('jwk', kp.privateKey)), PACK_SECRET: 'x', ADMIN_TOKEN: 'ui-test-admin-token-0123456789abcdef', APPS: JSON.stringify({ 'baseline-pmp': { benefits: [] }, waypoint107: { benefits: [] }, benchmarkgisp: { benefits: [] } }) };
http.createServer(async (q, s) => {
  const chunks = []; for await (const c of q) chunks.push(c);
  const req = new Request('http://localhost:8787' + q.url, { method: q.method, headers: q.headers, body: ['GET', 'HEAD'].includes(q.method) ? undefined : Buffer.concat(chunks) });
  const r = await worker.fetch(req, env);
  s.writeHead(r.status, Object.fromEntries(r.headers)); s.end(Buffer.from(await r.arrayBuffer()));
}).listen(8787, () => console.log('ready'));
