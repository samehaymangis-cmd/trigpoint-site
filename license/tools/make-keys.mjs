/* Makes a new ECDSA P-256 key pair for the license server.
   Use it ONLY if the app has no server key yet. Baseline PMP already ships a public server key
   (APP_CONFIG.activation.serverKeyJwk); if you still have its private half from the app's license
   maker, use that one instead, so copies already installed keep working.
   Run:  node license/tools/make-keys.mjs
   - SERVER_KEY_JWK (private): paste into the Worker as a secret, keep a backup offline, never commit it.
   - serverKeyJwk (public): goes into the app's config. */
const { subtle } = globalThis.crypto;
const kp = await subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
const priv = await subtle.exportKey('jwk', kp.privateKey);
const pub = await subtle.exportKey('jwk', kp.publicKey);
const rnd = n => Buffer.from(crypto.getRandomValues(new Uint8Array(n))).toString('base64url');
console.log('SERVER_KEY_JWK (secret, private):');
console.log(JSON.stringify({ kty: 'EC', crv: 'P-256', x: priv.x, y: priv.y, d: priv.d }));
console.log('\nserverKeyJwk for the app config (public):');
console.log(JSON.stringify({ kty: 'EC', crv: 'P-256', x: pub.x, y: pub.y }));
console.log('\nPACK_SECRET (secret):', rnd(32));
console.log('ADMIN_TOKEN (secret):', rnd(32));
