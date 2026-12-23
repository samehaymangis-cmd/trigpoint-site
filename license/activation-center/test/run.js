/* Electron test of the activation center (Linux, under xvfb). Needs test/ui-serve of the license server on :8787.
   Run: TP_SHOTS=/tmp/shots xvfb-run -a npx electron test/run.js */
const path = require('path'), fs = require('fs'), os = require('os');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tp-hub-'));
fs.writeFileSync(path.join(tmp, 'config.json'), JSON.stringify({ server: 'http://localhost:8787/admin/', tools: { waypoint107: path.join(__dirname, 'fixtures/waypoint107.html'), benchmarkgisp: path.join(__dirname, 'fixtures/benchmarkgisp.html'), 'baseline-pmp': '/nowhere/missing.html' }, last: 'server' }));
process.env.TP_TEST = '1'; process.env.TP_USERDATA = tmp;
const { app, shell, BrowserWindow } = require('electron');
const opened = []; shell.openExternal = async u => { opened.push(u); };
const M = require('../main.js');
let pass = 0, fail = 0; const ok = (c, n, x = '') => { c ? pass++ : fail++; console.log(c ? '  ok  ' : '  FAIL', n, c ? '' : x); };
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function until(f, ms = 15000) { const t = Date.now(); while (Date.now() - t < ms) { try { if (await f()) return true; } catch {} await sleep(100); } return false; }
const shots = process.env.TP_SHOTS; if (shots) fs.mkdirSync(shots, { recursive: true });
async function shot(name) {
  if (!shots) return; await sleep(500);
  fs.writeFileSync(path.join(shots, name + '-shell.png'), (await M.win.webContents.capturePage()).toPNG());
  const v = M.views[M.CFG.last]; if (v) fs.writeFileSync(path.join(shots, name + '-view.png'), (await v.view.webContents.capturePage()).toPNG());
}
const js = (id, code) => M.views[id].view.webContents.executeJavaScript(code);
app.whenReady().then(async () => {
  await until(() => M.win && M.views.server);
  const W = M.win; W.setContentSize(1100, 800);
  console.log('Shell and server tab');
  ok(await until(() => js('server', "!!document.getElementById('setup') && !document.getElementById('setup').hidden")), 'server tab opens the online tool (first-use screen)');
  await shot('1-server-setup');
  await js('server', `document.getElementById('tok').value='ui-test-admin-token-0123456789abcdef';document.getElementById('pin1').value='135790';document.getElementById('pin2').value='135790';document.getElementById('setupGo').click();`);
  ok(await until(() => js('server', "!document.getElementById('appView').hidden")), 'admin token + PIN accepted inside the Windows app');
  await js('server', `document.querySelector('nav button[data-tab="waypoint107"]').click(); document.getElementById('buyer').value='Windows buyer'; document.getElementById('phone').value='201001234567'; document.getElementById('issue').click();`);
  await until(() => js('server', "document.getElementById('confirmDlg').open")); await js('server', "document.getElementById('confirmYes').click()");
  ok(await until(() => js('server', "/TS-/.test(document.getElementById('codes').textContent)")), 'a TS- code is issued from the Windows app');
  await shot('2-server-code');
  await js('server', "document.getElementById('sendWa').click()");
  ok(await until(() => opened.some(u => u.startsWith('https://wa.me/201001234567?text='))), 'WhatsApp link opens outside the app (default browser / WhatsApp)');
  console.log('Seller tool tabs');
  M.show('waypoint107');
  ok(await until(() => M.views.waypoint107 && js('waypoint107', "document.title === 'fake seller tool waypoint107'")), 'Waypoint tab opens the seller tool chosen on this PC');
  await shot('3-waypoint-tool');
  const p = js('waypoint107', "document.getElementById('b').click(); document.getElementById('o').textContent");
  ok(await until(() => BrowserWindow.getAllWindows().some(b => b !== W && b.isVisible())), 'prompt() in a seller tool shows a box (Electron has none)');
  const pw = BrowserWindow.getAllWindows().find(b => b !== W);
  await shot('4-prompt'); if (shots) fs.writeFileSync(path.join(shots, '4b-prompt-box.png'), (await pw.webContents.capturePage()).toPNG());
  await pw.webContents.executeJavaScript("document.getElementById('v').value='استرجاع'; document.getElementById('ok').click()");
  ok((await p) === 'استرجاع', 'the typed answer reaches the seller tool');
  await js('waypoint107', "document.getElementById('ext').click()");
  ok(await until(() => opened.includes('https://wa.me/200000000')), 'a link in a seller tool opens outside, the tool stays');
  ok(await js('waypoint107', "document.title") === 'fake seller tool waypoint107', 'the tool page is still loaded after the link');
  M.show('benchmarkgisp');
  await until(() => M.views.benchmarkgisp && js('benchmarkgisp', "document.readyState === 'complete'"));
  ok(await js('benchmarkgisp', "localStorage.getItem('seen-waypoint107') === null && localStorage.getItem('seen-benchmarkgisp') === '1'"), 'each tool keeps its own saved data (GISP cannot see Waypoint data)');
  ok(!(await js('benchmarkgisp', "typeof require !== 'undefined' || typeof process !== 'undefined'")), 'seller tools run sandboxed (no Node access)');
  M.show('baseline-pmp');
  await sleep(500);
  ok(!M.views['baseline-pmp'] && await W.webContents.executeJavaScript("!document.getElementById('empty').hidden && /اتنقل أو اتمسح/.test(document.getElementById('empty').textContent)"), 'a moved tool file shows a clear message and a button to pick it again');
  await shot('5-pmp-missing');
  M.show('settings'); await sleep(400);
  ok(await W.webContents.executeJavaScript("!document.getElementById('settings').hidden && [...document.querySelectorAll('#settings .path')].filter(e => e.id !== 'genOut').length === 3"), 'settings list the three tools');
  await W.webContents.executeJavaScript("document.getElementById('genBtn').click()");
  const g = await W.webContents.executeJavaScript("document.getElementById('genOut').textContent");
  ok(/^[A-Za-z0-9_-]{48}$/.test(g), 'secret generator makes a 48-character random value', g);
  await shot('6-settings');
  W.webContents.sendInputEvent({ type: 'keyDown', keyCode: '3', modifiers: ['control'] }); await sleep(300);
  ok(M.CFG.last === 'waypoint107', 'Ctrl+3 jumps to the Waypoint tab');
  ok(JSON.parse(fs.readFileSync(path.join(tmp, 'config.json'), 'utf8')).tools.waypoint107.endsWith('waypoint107.html'), 'chosen tool files are remembered (paths only, no keys)');
  console.log(`\n${pass} passed, ${fail} failed`);
  app.exit(fail ? 1 : 0);
});
