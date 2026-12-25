// Tests counter worker /feedback with an in-memory stand-in for D1.
const dir = process.argv[2] || new URL('../../counter', import.meta.url).pathname;
const { default: worker } = await import(dir + '/src/index.js');
const rows = []; let fails = 0;
const ok = (c, m) => { console.log(c ? 'ok  ' : 'FAIL', m); if (!c) fails++; };
const stmt = (sql) => ({ sql, args: [], bind(...a) { this.args = a; return this; },
  async run() { if (/^INSERT INTO feedback/.test(sql)) rows.push({ id: rows.length + 1, created: this.args[0], app: this.args[1], version: this.args[2], platform: this.args[3], lang: this.args[4], stars: this.args[5], text: this.args[6], contact: this.args[7], unanswered: this.args[8], ip_day: this.args[9] }); return {}; },
  async first() { if (/COUNT/.test(sql)) return { n: rows.filter(r => r.ip_day === this.args[0]).length }; return null; },
  async all() { if (/GROUP BY app/.test(sql)) return { results: [] }; return { results: rows.slice().reverse() }; } });
const DB = { prepare: stmt, batch: async () => [] };
let limited = 0;
const env = { DB, ALLOWED_ORIGINS: 'https://trigpointstudio.com', FEEDBACK_LIMIT: { limit: async () => ({ success: limited++ < 100 }) } };
const post = (body, hdr = {}) => worker.fetch(new Request('https://count.trigpointstudio.com/feedback', { method: 'POST', headers: { 'Content-Type': 'application/json', 'CF-Connecting-IP': '1.2.3.4', ...hdr }, body: typeof body === 'string' ? body : JSON.stringify(body) }), env, {});
let r = await worker.fetch(new Request('https://count.trigpointstudio.com/feedback', { method: 'OPTIONS', headers: { Origin: 'null' } }), env, {});
ok(r.headers.get('Access-Control-Allow-Origin') === '*', 'preflight open to the apps');
r = await post({ app: 'baseline-pmp', version: '1.0.0', platform: 'android', lang: 'ar', stars: 4, text: 'محتاج أسئلة أكتر', contact: '', unanswered: ['سؤال؟'] });
ok(r.status === 200 && rows.length === 1 && rows[0].stars === 4, 'good rating saved');
ok(!JSON.stringify(rows).includes('1.2.3.4'), 'IP not stored');
for (const [b, why] of [[{ app: 'x', stars: 4 }, 'unknown app'], [{ app: 'waypoint107', stars: 9 }, 'stars out of range'], [{ app: 'waypoint107', stars: 2.5 }, 'stars not whole'], ['{bad', 'bad json'], [{ app: 'waypoint107', stars: 3, text: 'x'.repeat(9000) }, 'too big']]) {
  r = await post(b); ok(r.status === 400, 'rejects ' + why);
}
r = await post({ app: 'waypoint107', stars: 5, text: 'a'.repeat(1500), unanswered: Array(30).fill('q'), lang: 'xx', platform: 'evil' });
const last = rows[rows.length - 1];
ok(r.status === 200 && last.text.length === 1000 && JSON.parse(last.unanswered).length === 10 && last.lang === '' && last.platform === '', 'cuts long fields, drops unknown lang/platform');
for (let i = 0; i < 40; i++) await post({ app: 'benchmark-gisp', stars: 3 });
ok(rows.length === 30, 'stops at 30 a day per address (' + rows.length + ')');
limited = 1000; r = await post({ app: 'benchmark-gisp', stars: 3 }, { 'CF-Connecting-IP': '9.9.9.9' });
ok(r.status === 429, 'per-minute limit');
r = await worker.fetch(new Request('https://count.trigpointstudio.com/review/feedback/list'), env, {});
ok(r.status === 403, 'private list closed without Cloudflare Access');
r = await worker.fetch(new Request('https://count.trigpointstudio.com/stats'), env, {}).catch(e => ({ status: 'err' }));
console.log(fails ? fails + ' FAILED' : 'ALL PASSED');
