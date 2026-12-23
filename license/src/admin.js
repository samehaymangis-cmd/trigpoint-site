/* The installable activation tool (/admin/): one tab per app, a bundle tab, and search.
   It holds no secrets: the admin token is typed once per device and kept there encrypted with a PIN;
   the signing keys never leave the server. Source files: license/admin/ (built by tools/build-admin.mjs). */
import { ASSETS } from './admin-assets.js';

const CSP = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; manifest-src 'self'; worker-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'";

export function adminAsset(pathname) {
  if (pathname === '/admin' || pathname === '/admin/index.html') return new Response(null, { status: 301, headers: { Location: '/admin/' } });
  const a = ASSETS[pathname];
  if (!a) return null;
  const body = a.enc === 'b64' ? Uint8Array.from(atob(a.body), c => c.charCodeAt(0)) : a.body;
  const headers = { 'Content-Type': a.type, 'Cache-Control': 'no-cache', 'ETag': '"' + a.etag + '"', 'X-Robots-Tag': 'noindex', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer' };
  if (pathname === '/admin/') Object.assign(headers, { 'Content-Security-Policy': CSP, 'X-Frame-Options': 'DENY', 'Permissions-Policy': 'camera=(), microphone=(), geolocation=()' });
  if (pathname === '/admin/sw.js') headers['Service-Worker-Allowed'] = '/admin/';
  return new Response(body, { headers });
}
