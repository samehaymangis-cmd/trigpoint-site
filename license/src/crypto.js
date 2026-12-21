/* Small crypto helpers on Web Crypto (Cloudflare Workers and Node 22 both have it).
   The token and pack formats here must match vault.js inside the apps (Baseline template). */
const te = new TextEncoder();

export const b64u = {
  enc(bytes) {
    const a = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes);
    let s = '';
    for (let i = 0; i < a.length; i += 32768) s += String.fromCharCode.apply(null, a.subarray(i, i + 32768));
    return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  },
  dec(str) {
    let s = String(str).replace(/-/g, '+').replace(/_/g, '/');
    while (s.length % 4) s += '=';
    const bin = atob(s), out = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }
};

export const utf8 = s => te.encode(s);
export const sha256 = async data => new Uint8Array(await crypto.subtle.digest('SHA-256', typeof data === 'string' ? te.encode(data) : data));

export async function hmac(keyBytes, msg) {
  const k = await crypto.subtle.importKey('raw', keyBytes, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return new Uint8Array(await crypto.subtle.sign('HMAC', k, typeof msg === 'string' ? te.encode(msg) : msg));
}

export function randomId(bytes = 10) {
  const a = crypto.getRandomValues(new Uint8Array(bytes));
  return Array.from(a, b => b.toString(16).padStart(2, '0')).join('');
}

/* Manual purchase codes: TS-XXXX-XXXX-XXXX-XXXX (Crockford base32, 80 random bits). */
export function manualCode() {
  const A = '0123456789ABCDEFGHJKMNPQRSTVWXYZ';
  const a = crypto.getRandomValues(new Uint8Array(16));
  let s = '';
  for (let i = 0; i < 16; i++) s += A[a[i] & 31];
  return 'TS-' + s.match(/.{4}/g).join('-');
}
export const isManualCode = c => /^TS-[0-9A-Z]{4}(-[0-9A-Z]{4}){3}$/.test(c);

/* Constant-time string compare (admin token). */
export function sameText(a, b) {
  a = String(a || ''); b = String(b || '');
  let d = a.length ^ b.length;
  for (let i = 0; i < Math.max(a.length, b.length); i++) d |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
  return d === 0 && a.length > 0;
}

/* ---- ECDSA P-256 tokens: "<b64u(json)>.<b64u(raw r||s)>", signature over the first part's text ---- */
let signKeyCache = null, verifyKeyCache = null;
async function keys(env) {
  if (!signKeyCache) {
    const jwk = typeof env.SERVER_KEY_JWK === 'string' ? JSON.parse(env.SERVER_KEY_JWK) : env.SERVER_KEY_JWK;
    if (!jwk || !jwk.d) throw new Error('SERVER_KEY_JWK missing');
    signKeyCache = await crypto.subtle.importKey('jwk', { kty: 'EC', crv: 'P-256', x: jwk.x, y: jwk.y, d: jwk.d }, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
    verifyKeyCache = await crypto.subtle.importKey('jwk', { kty: 'EC', crv: 'P-256', x: jwk.x, y: jwk.y }, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify']);
  }
  return { sign: signKeyCache, verify: verifyKeyCache };
}
export function resetKeyCache() { signKeyCache = verifyKeyCache = null; }

export async function signToken(env, payload) {
  const body = b64u.enc(te.encode(JSON.stringify(payload)));
  const sig = new Uint8Array(await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, (await keys(env)).sign, te.encode(body)));
  return body + '.' + b64u.enc(sig);
}

export async function readToken(env, token) {
  try {
    const [body, sig] = String(token || '').trim().split('.');
    if (!body || !sig) return null;
    const ok = await crypto.subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, (await keys(env)).verify, b64u.dec(sig), te.encode(body));
    if (!ok) return null;
    const p = JSON.parse(new TextDecoder().decode(b64u.dec(body)));
    return p && p.v === 1 ? p : null;
  } catch { return null; }
}

/* ---- Content keys ----
   ck  = HMAC(PACK_SECRET, "ck|app|lic")   one AES-256 key per license, never stored
   wk  = iv(12) || AES-GCM(SHA-256("baseline-dk|app|lic|device"), ck)   (vault.js unwraps it) */
export async function contentKey(env, app, lic) {
  if (!env.PACK_SECRET) throw new Error('PACK_SECRET missing');
  return hmac(te.encode(env.PACK_SECRET), `ck|${app}|${lic}`);
}

export async function wrapKey(app, lic, dev, ck) {
  const k = await crypto.subtle.importKey('raw', await sha256(`baseline-dk|${app}|${lic}|${dev}`), 'AES-GCM', false, ['encrypt']);
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, k, ck));
  const out = new Uint8Array(12 + ct.length); out.set(iv); out.set(ct, 12);
  return b64u.enc(out);
}

/* Pack = "BLP1" || iv(12) || AES-GCM(ck, gzip(json), aad = lic) */
export async function sealPack(ck, lic, gz) {
  const k = await crypto.subtle.importKey('raw', ck, 'AES-GCM', false, ['encrypt']);
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: te.encode(lic) }, k, gz));
  const out = new Uint8Array(4 + 12 + ct.length);
  out.set(te.encode('BLP1')); out.set(iv, 4); out.set(ct, 16);
  return out;
}

/* ---- gzip without compressing at request time ----
   The pack's JSON is  {"lic":"<id>",  +  REST  (REST = "ver":"x.y.z","data":{...}}).
   REST is deflated once, offline (tools/make-pack.mjs), and stored with its CRC-32 and length.
   Per request we only add a gzip header, one stored (uncompressed) deflate block holding the
   short prefix, the stored deflate of REST, and the combined CRC-32 + length trailer.
   That keeps each request far inside the 10 ms CPU limit of the Workers free plan. */
const CRC_TABLE = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
export function crc32(bytes, crc = 0) {
  crc = ~crc >>> 0;
  for (let i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
  return ~crc >>> 0;
}
/* zlib's crc32_combine: CRC of A||B from crc(A), crc(B) and len(B). */
function gf2Times(mat, vec) { let sum = 0, i = 0; while (vec) { if (vec & 1) sum ^= mat[i]; vec >>>= 1; i++; } return sum >>> 0; }
function gf2Square(sq, mat) { for (let n = 0; n < 32; n++) sq[n] = gf2Times(mat, mat[n]); }
export function crc32Combine(crc1, crc2, len2) {
  if (len2 <= 0) return crc1 >>> 0;
  const even = new Uint32Array(32), odd = new Uint32Array(32);
  odd[0] = 0xEDB88320; let row = 1;
  for (let n = 1; n < 32; n++) { odd[n] = row; row <<= 1; }
  gf2Square(even, odd); gf2Square(odd, even);
  do {
    gf2Square(even, odd); if (len2 & 1) crc1 = gf2Times(even, crc1); len2 = Math.floor(len2 / 2); if (!len2) break;
    gf2Square(odd, even); if (len2 & 1) crc1 = gf2Times(odd, crc1); len2 = Math.floor(len2 / 2);
  } while (len2);
  return (crc1 ^ crc2) >>> 0;
}

export function gzipWithPrefix(prefixText, restDeflate, restCrc, restLen) {
  const prefix = te.encode(prefixText);
  if (prefix.length > 65535) throw new Error('prefix too long');
  const crc = crc32Combine(crc32(prefix), restCrc >>> 0, restLen);
  const total = (prefix.length + restLen) >>> 0;
  const out = new Uint8Array(10 + 5 + prefix.length + restDeflate.length + 8);
  out.set([0x1f, 0x8b, 8, 0, 0, 0, 0, 0, 0, 0xff], 0);         // gzip header
  let p = 10;
  out[p++] = 0x00;                                              // stored block, not final
  out[p++] = prefix.length & 0xff; out[p++] = prefix.length >>> 8;
  out[p++] = ~prefix.length & 0xff; out[p++] = (~prefix.length >>> 8) & 0xff;
  out.set(prefix, p); p += prefix.length;
  out.set(restDeflate, p); p += restDeflate.length;
  const dv = new DataView(out.buffer);
  dv.setUint32(p, crc, true); dv.setUint32(p + 4, total, true);
  return out;
}
