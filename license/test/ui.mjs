/* Drives the real /admin/ page in jsdom, like a phone user would. Needs: npm i jsdom (outside the repo), and test/ui-serve.mjs running. Run: node --no-warnings license/test/ui.mjs */
import { JSDOM } from 'jsdom';
import { webcrypto } from 'node:crypto';
const BASE = 'http://localhost:8787', TOKEN = 'ui-test-admin-token-0123456789abcdef';
const html = await (await fetch(BASE + '/admin/')).text();
let pass = 0, fail = 0; const ok = (c, n, x = '') => { c ? pass++ : fail++; console.log(c ? '  ok  ' : '  FAIL', n, c ? '' : x); };
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function until(f, ms = 15000) { const t = Date.now(); while (Date.now() - t < ms) { try { if (await f()) return true; } catch {} await sleep(50); } return false; }
let store = {};
function open() {
  const dom = new JSDOM(html, { url: BASE + '/admin/', runScripts: 'dangerously', pretendToBeVisual: true,
    beforeParse(w) {
      Object.defineProperty(w, 'crypto', { value: webcrypto });
      w.fetch = (u, o) => fetch(new URL(u, BASE), o);
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; w.__dlg = this; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.alert = m => { w.__alerts = (w.__alerts || []).concat(m); };
      w.confirm = () => true; w.prompt = () => 'refund test';
      for (const [k, v] of Object.entries(store)) w.localStorage.setItem(k, v);
      w.TextEncoder = TextEncoder; w.TextDecoder = TextDecoder; w.CompressionStream = CompressionStream; w.DecompressionStream = DecompressionStream; w.Response = Response; w.Blob = Blob;
      Object.defineProperty(w.navigator, 'clipboard', { value: { writeText: async t => { w.__clip = t; } } });
      w.Element.prototype.scrollIntoView = () => {};
    } });
  return dom.window;
}
const save = w => { store = {}; for (let i = 0; i < w.localStorage.length; i++) { const k = w.localStorage.key(i); store[k] = w.localStorage.getItem(k); } };
const $ = (w, id) => w.document.getElementById(id);
const type = (w, id, v) => { const e = $(w, id); e.value = v; e.dispatchEvent(new w.Event('input', { bubbles: true })); };
const yes = async w => { await until(() => w.__dlg && w.__dlg.open); $(w, 'confirmYes').click(); };

console.log('First use');
let w = open();
ok(!$(w, 'setup').hidden && $(w, 'unlock').hidden, 'first open asks for the admin token and a PIN');
type(w, 'tok', 'wrong-token-wrong-token-wrong-token'); type(w, 'pin1', '135790'); type(w, 'pin2', '135790'); $(w, 'setupGo').click();
ok(await until(() => /رفض/.test($(w, 'setupMsg').textContent)), 'a wrong admin token is refused by the server');
type(w, 'tok', TOKEN); type(w, 'pin1', '1234'); type(w, 'pin2', '1234'); $(w, 'setupGo').click();
ok(/6/.test($(w, 'setupMsg').textContent), 'PIN shorter than 6 digits is refused');
type(w, 'pin1', '135790'); type(w, 'pin2', '135790'); $(w, 'setupGo').click();
ok(await until(() => !$(w, 'appView').hidden), 'right token + PIN opens the tool');
const vault = w.localStorage.getItem('tp-admin-vault');
ok(vault && !vault.includes(TOKEN) && JSON.parse(vault).ct, 'the token is stored only encrypted');

console.log('Sell Waypoint 107 in EGP');
w.document.querySelector('nav button[data-tab="waypoint107"]').click();
ok($(w, 'issueTitle').textContent.includes('Waypoint 107') && $(w, 'amount').value === '1750' && $(w, 'currency').value === 'EGP', 'Waypoint tab: price 1750 EGP filled in');
$(w, 'currency').value = 'USD'; $(w, 'currency').dispatchEvent(new w.Event('change'));
ok($(w, 'amount').value === '35', 'switching to USD shows $35');
$(w, 'currency').value = 'EGP'; $(w, 'currency').dispatchEvent(new w.Event('change'));
type(w, 'buyer', 'محمد علي'); type(w, 'phone', '+20 100 111 2222'); $(w, 'method').value = 'فودافون كاش';
$(w, 'issue').click(); await yes(w);
ok(await until(() => !$(w, 'resultCard').hidden), 'code issued');
const code1 = $(w, 'codes').textContent.match(/TS-[0-9A-Z-]{19}/)?.[0];
ok(!!code1, 'the code is shown', $(w, 'codes').textContent);
ok($(w, 'msg').value.includes(code1) && $(w, 'msg').value.includes('محمد علي') && $(w, 'msg').value.includes('Waypoint 107'), 'ready message has name, app and code');
let opened = ''; w.open = u => { opened = u; return {}; };
$(w, 'sendWa').click();
ok(opened.startsWith('https://wa.me/201001112222?text=') && decodeURIComponent(opened).includes(code1), 'WhatsApp opens to the buyer with the message');
$(w, 'copyCode').click(); await sleep(30);
ok(w.__clip === code1, 'copy code puts just the code on the clipboard');
ok(await until(() => $(w, 'recent').textContent.includes(code1) && $(w, 'recent').textContent.includes('1,750 EGP')), 'sale shows in the Waypoint recent list with amount');

console.log('GISP launch price + bundle');
w.document.querySelector('nav button[data-tab="benchmarkgisp"]').click();
const chips = $(w, 'priceChips').textContent;
ok(chips.includes('1950') && (new Date() > new Date('2026-12-31T23:59:59') || chips.includes('1450')), 'GISP shows 1950 EGP and the launch price until 31 Dec');
w.document.querySelector('nav button[data-tab="bundle"]').click();
ok($(w, 'amount').value === '3180', 'bundle tab: 3180 EGP');
type(w, 'buyer', 'Sara'); type(w, 'phone', '966500000001'); $(w, 'issue').click(); await yes(w);
ok(await until(() => ($(w, 'codes').textContent.match(/TS-/g) || []).length === 3), 'bundle gives 3 codes at once');
ok(['Baseline PMP', 'Waypoint 107', 'Benchmark GISP'].every(n => $(w, 'msg').value.includes(n)), 'bundle message names each app above its code');

console.log('Marketers and discount codes');
w.document.querySelector('nav button[data-tab="partners"]').click();
ok(!$(w, 'partnersCard').hidden && $(w, 'issueCard').hidden, 'marketers tab opens its own card');
type(w, 'pCode', 'omar20'); type(w, 'pName', 'Omar'); $(w, 'pSave').click();
ok(await until(() => /[0-9a-f]{16}/.test($(w, 'pMsg').textContent) && $(w, 'partners').textContent.includes('OMAR20')), 'save a marketer; the site line (fingerprint) is shown');
type(w, 'pCode', 'LAUNCH10'); type(w, 'pName', 'x'); $(w, 'pSave').click();
ok(/كود الموقع/.test($(w, 'pMsg').textContent), 'the public launch code cannot be given to a marketer');
w.document.querySelector('nav button[data-tab="baseline-pmp"]').click();
type(w, 'ref', 'omar20');
ok($(w, 'amount').value === '1280' && /Omar/.test($(w, 'refMsg').textContent), 'marketer code on PMP: 1600 -20% = 1280 EGP');
type(w, 'ref', 'LAUNCH10');
ok($(w, 'amount').value === '1440', 'launch code on PMP: 1440 EGP');
w.document.querySelector('nav button[data-tab="bundle"]').click(); type(w, 'ref', 'OMAR20');
ok($(w, 'amount').value === '3180', 'codes do not change the bundle price');
w.document.querySelector('nav button[data-tab="baseline-pmp"]').click(); type(w, 'ref', 'OMAR20');
type(w, 'buyer', 'Mona'); $(w, 'issue').click(); await yes(w);
ok(await until(() => !$(w, 'resultCard').hidden), 'sale with a marketer code issued');
w.document.querySelector('nav button[data-tab="partners"]').click();
ok(await until(() => /256 EGP/.test($(w, 'partners').textContent)), 'commission shows 20% of 1280 = 256 EGP');

console.log('Search, free a slot, revoke');
const act = await fetch(BASE + '/api/activate', { method: 'POST', headers: { 'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; wv)' }, body: JSON.stringify({ code: code1, device: 'WP-TEST-0001-AAAA', app: 'waypoint107', ver: '1.0.0', plat: 'android' }) });
ok(act.status === 200, 'buyer activates the code on Android (server side)');
w.document.querySelector('nav button[data-tab="search"]').click();
type(w, 'q', '01001112222'); $(w, 'find').click();
ok(await until(() => $(w, 'found').textContent.includes('WP-TEST-0001-AAAA')), 'search by local phone number finds the sale and its device');
w.document.querySelector('[data-free][data-plat="android"]').click(); await yes(w);
ok(await until(() => (w.__alerts || []).some(a => a.includes('اتفضّت'))), 'free the Android slot');
w.document.querySelector('[data-rev]').click();
await until(() => w.__dlg && w.__dlg.open && !$(w, 'confirmInput').hidden); $(w, 'confirmInput').value = 'refund test'; $(w, 'confirmYes').click();
ok(await until(() => $(w, 'found').textContent.includes('موقوف') && $(w, 'found').textContent.includes('refund test')), 'revoke the code, with the reason typed in the box');
const act2 = await fetch(BASE + '/api/activate', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ code: code1, device: 'WP-TEST-0002-BBBB', app: 'waypoint107', ver: '1.0.0', plat: 'android' }) });
ok(act2.status === 403, 'revoked code no longer activates');
const full = JSON.stringify({ ver: '9.9.9', data: { CONTENT: { q: ['x'] }, VISUALS: {}, AUDIO: {} } });
Object.defineProperty($(w, 'packFile'), 'files', { value: [new Blob([full], { type: 'application/json' })], configurable: true });
$(w, 'packApp').value = 'benchmarkgisp'; $(w, 'packGo').click(); await yes(w);
ok(await until(() => /اترفع/.test($(w, 'packMsg').textContent), 20000), 'upload a full.json from the tool', $(w, 'packMsg').textContent);
$(w, 'stats').click();
ok(await until(() => /Waypoint 107/.test($(w, 'st').textContent) && /Benchmark GISP على الخادم: 9.9.9/.test($(w, 'st').textContent)), 'stats show counts per app and the uploaded version', $(w, 'st').textContent);
save(w); w.close();

console.log('Next opening: PIN');
w = open();
ok(!$(w, 'unlock').hidden && $(w, 'setup').hidden, 'reopening asks only for the PIN');
type(w, 'pin', '135790'); $(w, 'unlockGo').click();
ok(await until(() => !$(w, 'appView').hidden), 'right PIN opens it');
$(w, 'lockBtn').click();
ok(!$(w, 'unlock').hidden, 'lock button locks');
for (let i = 0; i < 4; i++) { $(w, 'unlockMsg').textContent = ''; type(w, 'pin', '000000'); $(w, 'unlockGo').click(); await until(() => /باقي/.test($(w, 'unlockMsg').textContent) && !$(w, 'unlockGo').disabled); }
ok(/باقي 1/.test($(w, 'unlockMsg').textContent), 'wrong PINs count down', $(w, 'unlockMsg').textContent);
type(w, 'pin', '000000'); $(w, 'unlockGo').click();
ok(await until(() => !w.localStorage.getItem('tp-admin-vault') && !$(w, 'setup').hidden), 'after 5 wrong PINs the stored token is wiped');
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
