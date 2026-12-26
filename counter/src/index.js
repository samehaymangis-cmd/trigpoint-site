/* Trigpoint counter — real visit and download counts (Cloudflare Worker + D1, free plan).
   POST /hit  {"k":"visit" | "dl:app:<id>:<android|windows>" | "dl:tool:<id>"}
   GET  /stats  -> { counts:{key:n}, week:{key:n}, github:{appId:n}, at }
   No cookies, no IPs stored. Keys outside the allow-list are ignored.
   Community tools (see community.js):
   GET  /submit  -> { open }            POST /submit  form from /contribute (Turnstile checked)
   GET  /confirm  confirmation link mailed to whoever sends a tool (when RESEND_API_KEY + MAIL_FROM are set)
   GET  /review  private review page    (Cloudflare Access only; fails closed when not set up)
   POST /pay/eg  Egypt wallet details for the site assistant, only after the visitor says they are in Egypt.
                 The numbers live only in the worker secrets EG_VODAFONE and EG_INSTAPAY (never in this public repo or
                 the page code). Site origins only, 5 a minute per visitor address, never cached.
   POST /feedback  rating + note from the in-app help assistant (see feedback.js); private list at /review/feedback */
import { handleSubmit, submitStatus, handleReview, handleConfirm, accessUser } from './community.js';
import { handleFeedback, handleFeedbackReview, feedbackOptions } from './feedback.js';
const APPS = ['waypoint107', 'benchmark-gisp', 'baseline-pmp'];
const TOOLS = ['geoconvert', 'xyz2cad', 'geoformats', 'tppts', 'legend', 'kml', 'sosa', 'geokml', 'excel2cad', 'coordconv', 'dwgkmlvlx', 'ecoor', 'poa', 'arearon', 'autodim', 'dgrid'];
const EXT = ['webodm','emlid','swmaps','cloudcompare','projectlibre','leemac','qfield','whitebox','mapshaper','ganttproject','rtklib','missionplanner','b4ufly'];
const GH_APP = { 'waypoint-': 'waypoint107', 'gisp-': 'benchmark-gisp', 'pmp-': 'baseline-pmp' };
const OK = new Set(['visit', ...APPS.flatMap(a => [`dl:app:${a}:android`, `dl:app:${a}:windows`]), ...TOOLS.map(t => `dl:tool:${t}`), ...EXT.map(t => `out:${t}`)]);
const recent = new Map(); // best-effort per-isolate flood guard

function cors(req, env) {
  const o = req.headers.get('Origin') || '';
  const allow = (env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim());
  return { 'Access-Control-Allow-Origin': allow.includes(o) ? o : allow[0], 'Access-Control-Allow-Methods': 'GET,POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Vary': 'Origin' };
}
const json = (data, h, extra = {}) => new Response(JSON.stringify(data), { headers: { 'Content-Type': 'application/json; charset=utf-8', ...h, ...extra } });

async function githubCounts(env) {
  try {
    const r = await fetch(`https://api.github.com/repos/${env.GITHUB_REPO}/releases?per_page=100`, { headers: { 'User-Agent': 'trigpoint-counter', 'Accept': 'application/vnd.github+json' }, cf: { cacheTtl: 3600, cacheEverything: true } });
    if (!r.ok) return {};
    const out = {};
    for (const rel of await r.json()) {
      const app = Object.entries(GH_APP).find(([p]) => rel.tag_name.startsWith(p))?.[1];
      if (!app) continue;
      out[app] = (out[app] || 0) + rel.assets.reduce((s, a) => s + (a.download_count || 0), 0);
    }
    return out;
  } catch { return {}; }
}

export default {
  async fetch(req, env, ctx) {
    const h = cors(req, env), url = new URL(req.url);
    if (url.pathname === '/feedback') return req.method === 'POST' ? handleFeedback(req, env) : feedbackOptions();
    if (req.method === 'OPTIONS') return new Response(null, { headers: h });

    if (url.pathname === '/submit') return req.method === 'POST' ? handleSubmit(req, env, h) : submitStatus(env, h);
    if (url.pathname === '/confirm' && req.method === 'GET') return handleConfirm(req, env, url);
    if (url.pathname === '/review/feedback' || url.pathname.startsWith('/review/feedback/')) return handleFeedbackReview(req, env, url, accessUser);
    if (url.pathname === '/review' || url.pathname.startsWith('/review/')) return handleReview(req, env, url);

    if (url.pathname === '/pay/eg' && req.method === 'POST') {
      const origin = req.headers.get('Origin') || '';
      const nc = { 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' };
      if (!(env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim()).includes(origin)) return json({ ok: false }, h, nc);
      let b = {}; try { b = await req.json(); } catch {}
      if (b.country !== 'eg') return json({ ok: false }, h, nc);
      const ip = req.headers.get('CF-Connecting-IP') || '';
      if (env.PAY_LIMIT && ip) {
        try { const { success } = await env.PAY_LIMIT.limit({ key: ip }); if (!success) return json({ ok: false, limited: true }, h, nc); } catch {}
      }
      const vodafone = String(env.EG_VODAFONE || '').trim(), instapay = String(env.EG_INSTAPAY || '').trim();
      if (!vodafone && !instapay) return json({ ok: false }, h, nc);
      return json({ ok: true, vodafone, instapay }, h, nc);
    }

    if (url.pathname === '/hit' && req.method === 'POST') {
      let k = ''; try { k = String((await req.json()).k || ''); } catch {}
      if (!OK.has(k)) return json({ ok: false }, h);
      const origin = req.headers.get('Origin') || '';
      if (!(env.ALLOWED_ORIGINS || '').split(',').map(s => s.trim()).includes(origin)) return json({ ok: false }, h);
      const ip = req.headers.get('CF-Connecting-IP') || '';
      if (env.HIT_LIMIT && ip) {   // Workers rate limiting binding: stops scripts from inflating the counts
        try { const { success } = await env.HIT_LIMIT.limit({ key: ip }); if (!success) return json({ ok: false, limited: true }, h); } catch {}
      }
      const tag = ip + '|' + k, now = Date.now();
      if (recent.has(tag) && now - recent.get(tag) < 60000) return json({ ok: true, dup: true }, h);
      recent.set(tag, now); if (recent.size > 5000) recent.clear();
      const day = new Date().toISOString().slice(0, 10);
      await env.DB.batch([
        env.DB.prepare('INSERT INTO counts (k, n) VALUES (?1, 1) ON CONFLICT(k) DO UPDATE SET n = n + 1').bind(k),
        env.DB.prepare('INSERT INTO daily (k, d, n) VALUES (?1, ?2, 1) ON CONFLICT(k, d) DO UPDATE SET n = n + 1').bind(k, day)
      ]);
      return json({ ok: true }, h);
    }

    if (url.pathname === '/stats') {
      const cache = caches.default, key = new Request(url.origin + '/stats');
      const hit = await cache.match(key); if (hit) { const r = new Response(hit.body, hit); Object.entries(h).forEach(([a, b]) => r.headers.set(a, b)); return r; }
      const since = new Date(Date.now() - 7 * 864e5).toISOString().slice(0, 10);
      const [c, w] = await Promise.all([
        env.DB.prepare('SELECT k, n FROM counts').all(),
        env.DB.prepare('SELECT k, SUM(n) AS n FROM daily WHERE d >= ?1 GROUP BY k').bind(since).all()
      ]);
      const data = { counts: Object.fromEntries(c.results.map(r => [r.k, r.n])), week: Object.fromEntries(w.results.map(r => [r.k, r.n])), github: await githubCounts(env), at: new Date().toISOString() };
      const res = json(data, h, { 'Cache-Control': 'public, max-age=300' });
      ctx.waitUntil(cache.put(key, res.clone()));
      return res;
    }
    return json({ ok: true, service: 'trigpoint-counter' }, h);
  }
};
