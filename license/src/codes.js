/* Fingerprint of a discount code, the same one the site's shop.js computes (CODES list),
   so the site can recognise a marketer's code without the code or the name being readable in its source. */
export async function codeFingerprint(code) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('trigpoint-code|' + code));
  return Array.from(new Uint8Array(b).slice(0, 8), x => x.toString(16).padStart(2, '0')).join('');
}
