/* In-app help feedback (app-help/tp-help.js in the three paid apps).
   POST /feedback          {app, version, platform, lang, stars 1-5, text?, contact?, unanswered?[]}
                           Public: the apps run from file:// or a local WebView, so there is no site Origin to check.
                           Limits: fixed fields and lengths, 5 a minute per address (FEEDBACK_LIMIT), 30 a day per address.
                           IPs are not stored: only a hash of (IP + day) to count the daily limit.
   GET  /review/feedback   private page (same Cloudflare Access check as /review)
   GET  /review/feedback/list?app=   JSON, newest first
   POST /review/feedback/delete {id}  */

const APPS = ['waypoint107', 'benchmark-gisp', 'baseline-pmp', 'site'];
const LANGS = ['ar', 'en', 'ur', 'tr', 'fr', 'de', 'es'];
const PLATFORMS = ['android', 'windows', 'ios', 'mac', 'web', ''];
const PER_DAY = 30;
const HSEC = { 'Cache-Control': 'no-store', 'X-Frame-Options': 'DENY', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer' };
const OPEN = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type', 'Cache-Control': 'no-store' };
const json = (data, h = {}, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', ...h } });
const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
const clean = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '').trim().slice(0, max);

let ready = false;
async function ensure(env) {
  if (ready) return;
  await env.DB.batch([
    env.DB.prepare(`CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL, app TEXT NOT NULL,
      version TEXT, platform TEXT, lang TEXT, stars INTEGER NOT NULL, text TEXT, contact TEXT, unanswered TEXT, ip_day TEXT)`),
    env.DB.prepare('CREATE INDEX IF NOT EXISTS feedback_app ON feedback (app, id)'),
    env.DB.prepare('CREATE INDEX IF NOT EXISTS feedback_ip_day ON feedback (ip_day)')
  ]);
  ready = true;
}

export function feedbackOptions() { return new Response(null, { headers: OPEN }); }

export async function handleFeedback(req, env) {
  if (!env.DB) return json({ ok: false }, OPEN, 503);
  const len = +(req.headers.get('Content-Length') || 0);
  if (len > 8000) return json({ ok: false, error: 'too_big' }, OPEN, 400);
  let b; try { b = JSON.parse((await req.text()).slice(0, 8000)); } catch { return json({ ok: false, error: 'bad_json' }, OPEN, 400); }
  if (!b || typeof b !== 'object') return json({ ok: false }, OPEN, 400);
  const app = clean(b.app, 20), stars = Number(b.stars);
  if (!APPS.includes(app) || !Number.isInteger(stars) || stars < 1 || stars > 5) return json({ ok: false, error: 'invalid' }, OPEN, 400);
  const lang = LANGS.includes(b.lang) ? b.lang : '', platform = PLATFORMS.includes(b.platform) ? b.platform : '';
  const unanswered = (Array.isArray(b.unanswered) ? b.unanswered : []).slice(0, 10).map(q => clean(q, 200)).filter(Boolean);
  const ip = req.headers.get('CF-Connecting-IP') || '';
  if (env.FEEDBACK_LIMIT && ip) {
    try { const { success } = await env.FEEDBACK_LIMIT.limit({ key: ip }); if (!success) return json({ ok: false, limited: true }, OPEN, 429); } catch {}
  }
  await ensure(env);
  const day = new Date().toISOString().slice(0, 10);
  const ipDay = ip ? hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip + '|' + day + '|' + (env.FEEDBACK_SALT || 'tp')))).slice(0, 32) : '';
  if (ipDay) {
    const c = await env.DB.prepare('SELECT COUNT(*) AS n FROM feedback WHERE ip_day = ?1').bind(ipDay).first();
    if (c && c.n >= PER_DAY) return json({ ok: false, limited: true }, OPEN, 429);
  }
  await env.DB.prepare('INSERT INTO feedback (created, app, version, platform, lang, stars, text, contact, unanswered, ip_day) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10)')
    .bind(new Date().toISOString(), app, clean(b.version, 20), platform, lang, stars, clean(b.text, 1000), clean(b.contact, 120), JSON.stringify(unanswered), ipDay).run();
  return json({ ok: true }, OPEN);
}

export async function handleFeedbackReview(req, env, url, accessUser) {
  const user = await accessUser(req, env);
  if (!user) return new Response('Review page is not available.', { status: 403, headers: { 'Content-Type': 'text/plain; charset=utf-8', ...HSEC } });
  await ensure(env);
  if (url.pathname === '/review/feedback') return new Response(PAGE, { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Content-Security-Policy': "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'", ...HSEC } });
  if (url.pathname === '/review/feedback/list' && req.method === 'GET') {
    const app = url.searchParams.get('app');
    const q = APPS.includes(app) ? env.DB.prepare('SELECT * FROM feedback WHERE app = ?1 ORDER BY id DESC LIMIT 300').bind(app)
      : env.DB.prepare('SELECT * FROM feedback ORDER BY id DESC LIMIT 300');
    const rows = (await q.all()).results.map(r => ({ ...r, unanswered: JSON.parse(r.unanswered || '[]'), ip_day: undefined }));
    const avg = (await env.DB.prepare('SELECT app, COUNT(*) AS n, ROUND(AVG(stars), 2) AS avg FROM feedback GROUP BY app').all()).results;
    return json({ user, rows, avg }, HSEC);
  }
  if (url.pathname === '/review/feedback/delete' && req.method === 'POST') {
    const o = req.headers.get('Origin');
    if ((o && o !== url.origin) || !(req.headers.get('Content-Type') || '').startsWith('application/json')) return json({ ok: false }, HSEC, 403);
    let b; try { b = await req.json(); } catch { return json({ ok: false }, HSEC, 400); }
    if (!Number.isInteger(b.id)) return json({ ok: false }, HSEC, 400);
    await env.DB.prepare('DELETE FROM feedback WHERE id = ?1').bind(b.id).run();
    return json({ ok: true }, HSEC);
  }
  return json({ ok: false }, HSEC, 404);
}

const PAGE = `<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>تقييمات المساعد داخل التطبيقات</title><style>
body{font:15px/1.6 system-ui,Tahoma,sans-serif;margin:0;background:#f4f7f9;color:#14202b}header{background:#0b6e7f;color:#fff;padding:14px 18px}
main{max-width:900px;margin:auto;padding:14px}.sum{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:12px}.sum div{background:#fff;border-radius:12px;padding:10px 14px}
select{font:inherit;padding:6px}.c{background:#fff;border-radius:12px;padding:12px 14px;margin:10px 0;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.s{color:#f2a900;font-size:18px;letter-spacing:2px}.m{font-size:13px;color:#5a6b78}.u{background:#fff6e0;border-radius:8px;padding:6px 10px;margin-top:6px;font-size:14px}
button{font:inherit;border:1px solid #c7d6df;background:#fff;border-radius:8px;padding:3px 10px;cursor:pointer}</style></head><body>
<header><b>تقييمات المساعد داخل التطبيقات</b></header><main><div class="sum" id="sum"></div>
<label>التطبيق: <select id="app"><option value="">الكل</option><option>baseline-pmp</option><option>waypoint107</option><option>benchmark-gisp</option></select></label>
<div id="list"></div></main><script>
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
async function load(){const a=document.getElementById('app').value;const r=await fetch('/review/feedback/list'+(a?'?app='+a:''));const j=await r.json();
document.getElementById('sum').innerHTML=(j.avg||[]).map(x=>'<div><b>'+esc(x.app)+'</b><br>'+x.n+' تقييم · متوسط '+x.avg+' ★</div>').join('');
document.getElementById('list').innerHTML=(j.rows||[]).map(x=>'<div class="c"><div class="s">'+'★'.repeat(x.stars)+'☆'.repeat(5-x.stars)+'</div>'
+'<div class="m">'+esc(x.app)+' '+esc(x.version)+' · '+esc(x.platform)+' · '+esc(x.lang)+' · '+esc(x.created.slice(0,16).replace('T',' '))+'</div>'
+(x.text?'<p>'+esc(x.text)+'</p>':'')+(x.contact?'<div>للرد: '+esc(x.contact)+'</div>':'')
+(x.unanswered.length?'<div class="u"><b>أسئلة ما لقتش إجابة:</b><br>'+x.unanswered.map(esc).join('<br>')+'</div>':'')
+'<p><button data-id="'+x.id+'">حذف</button></p></div>').join('')||'<p>لسه مفيش تقييمات.</p>'}
document.getElementById('app').onchange=load;
document.getElementById('list').onclick=async e=>{const id=+e.target.dataset.id;if(!id||!confirm('حذف التقييم ده؟'))return;
await fetch('/review/feedback/delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id})});load()};load();
</script></body></html>`;
