/* Trigpoint Studio WhatsApp bot (WhatsApp Cloud API from Meta, no paid platform in between).
   GET  /webhook  Meta checks the address once (hub.verify_token must equal the secret WA_VERIFY_TOKEN)
   POST /webhook  messages from customers: checked against WA_APP_SECRET, answered from the site's questions (bot.js)
   GET  /         a one-line health check
   Secrets (npx wrangler secret put NAME): WA_TOKEN, WA_APP_SECRET, WA_VERIFY_TOKEN, WA_PHONE_ID, EG_VODAFONE (EG_INSTAPAY optional) */
import { handle } from './bot.js';

const enc = new TextEncoder();
async function validSignature(raw, header, secret) {
  if (!secret || !header || !header.startsWith('sha256=')) return false;
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const mac = new Uint8Array(await crypto.subtle.sign('HMAC', key, enc.encode(raw)));
  const hex = [...mac].map(b => b.toString(16).padStart(2, '0')).join(''), got = header.slice(7).toLowerCase();
  if (got.length !== hex.length) return false;
  let diff = 0; for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ got.charCodeAt(i);
  return diff === 0;
}
async function send(env, to, body) {
  const url = `https://graph.facebook.com/${env.GRAPH_VERSION || 'v25.0'}/${env.WA_PHONE_ID}/messages`;
  const r = await fetch(url, { method: 'POST', headers: { Authorization: 'Bearer ' + env.WA_TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify(Object.assign({ messaging_product: 'whatsapp', recipient_type: 'individual', to }, body)) });
  if (!r.ok) console.log('send failed', r.status, (await r.text()).slice(0, 300));
}
async function markRead(env, id) {
  await fetch(`https://graph.facebook.com/${env.GRAPH_VERSION || 'v25.0'}/${env.WA_PHONE_ID}/messages`, { method: 'POST',
    headers: { Authorization: 'Bearer ' + env.WA_TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify({ messaging_product: 'whatsapp', status: 'read', message_id: id }) }).catch(() => {});
}
/* Meta may deliver the same message twice: answer each message id once */
async function firstTime(id) {
  if (typeof caches === 'undefined') return true;
  const key = new Request('https://wa-dedupe.invalid/' + encodeURIComponent(id));
  if (await caches.default.match(key)) return false;
  await caches.default.put(key, new Response('1', { headers: { 'Cache-Control': 'max-age=86400' } }));
  return true;
}
export function toInput(m) {
  if (m.type === 'text') return { kind: 'text', text: m.text && m.text.body };
  if (m.type === 'interactive') { const r = m.interactive && (m.interactive.button_reply || m.interactive.list_reply); return { kind: 'reply', id: r && r.id }; }
  if (m.type === 'button') return { kind: 'text', text: m.button && m.button.text };
  return { kind: 'other' };
}
async function process(env, payload) {
  for (const entry of payload.entry || []) for (const ch of entry.changes || []) {
    const v = ch.value || {};
    if (env.WA_PHONE_ID && v.metadata && v.metadata.phone_number_id !== env.WA_PHONE_ID) continue;
    for (const m of v.messages || []) {
      if (!m.from || !m.id || !(await firstTime(m.id))) continue;
      await markRead(env, m.id);
      for (const body of handle(toInput(m), env)) await send(env, m.from, body);
    }
  }
}
export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (url.pathname === '/webhook' && req.method === 'GET') {
      const ok = url.searchParams.get('hub.mode') === 'subscribe' && env.WA_VERIFY_TOKEN && url.searchParams.get('hub.verify_token') === env.WA_VERIFY_TOKEN;
      return ok ? new Response(url.searchParams.get('hub.challenge') || '', { status: 200 }) : new Response('forbidden', { status: 403 });
    }
    if (url.pathname === '/webhook' && req.method === 'POST') {
      const raw = await req.text();
      if (!(await validSignature(raw, req.headers.get('X-Hub-Signature-256'), env.WA_APP_SECRET))) return new Response('bad signature', { status: 401 });
      let payload = {}; try { payload = JSON.parse(raw); } catch (e) { return new Response('ok'); }
      ctx.waitUntil(process(env, payload).catch(e => console.log('error', e && e.message)));
      return new Response('ok');   // answer Meta at once; the replies go out in the background
    }
    if (url.pathname === '/') return new Response('Trigpoint WhatsApp bot');
    return new Response('not found', { status: 404 });
  }
};
