/* Trigpoint Activation Center (Windows): one window, one tab per activation tool.
   - "Server codes" tab: the online tool on the license server (all three apps, TS- codes).
   - One tab per app for its existing offline seller tool (license-maker HTML on this PC).
   The seller tools run unchanged, each in its own sandboxed view with its own saved data.
   This app never reads, copies or sends the tools' keys: it only opens the HTML file you pick. */
const { app, BrowserWindow, WebContentsView, ipcMain, dialog, shell, session, Menu } = require('electron');
const path = require('path');
const fs = require('fs');
const { pathToFileURL } = require('url');

const TABS = [
  { id: 'server', title: 'أكواد الخادم', sub: 'التطبيقات التلاتة', kind: 'server' },
  { id: 'baseline-pmp', title: 'Baseline PMP', sub: 'ملفات التفعيل', kind: 'tool' },
  { id: 'waypoint107', title: 'Waypoint 107', sub: 'ملفات التفعيل', kind: 'tool' },
  { id: 'benchmarkgisp', title: 'Benchmark GISP', sub: 'ملفات التفعيل', kind: 'tool' },
  { id: 'settings', title: 'الإعدادات', sub: '', kind: 'settings' }
];
const DEFAULT_SERVER = 'https://license.trigpointstudio.com/admin/';
const BAR = 56;

app.setName('Trigpoint Activation');
if (process.env.TP_USERDATA) app.setPath('userData', process.env.TP_USERDATA);
if (!app.requestSingleInstanceLock()) app.quit();

const cfgFile = () => path.join(app.getPath('userData'), 'config.json');
function loadCfg() {
  try { const c = JSON.parse(fs.readFileSync(cfgFile(), 'utf8')); return { server: c.server || DEFAULT_SERVER, tools: c.tools || {}, last: c.last || 'server' }; }
  catch { return { server: DEFAULT_SERVER, tools: {}, last: 'server' }; }
}
let CFG;
const saveCfg = () => { fs.mkdirSync(path.dirname(cfgFile()), { recursive: true }); fs.writeFileSync(cfgFile(), JSON.stringify(CFG, null, 2)); };

let win, current = null;
const views = {};

function validServer(u) { try { const x = new URL(u); return x.protocol === 'https:' || (x.protocol === 'http:' && ['localhost', '127.0.0.1'].includes(x.hostname)); } catch { return false; } }

function targetUrl(id) {
  if (id === 'server') return validServer(CFG.server) ? CFG.server : null;
  const f = CFG.tools[id];
  return f && fs.existsSync(f) ? pathToFileURL(f).href : null;
}
function tabState(id) {
  const t = TABS.find(x => x.id === id);
  if (t.kind === 'settings') return { ready: false };
  if (t.kind === 'server') return { ready: !!targetUrl(id), url: CFG.server };
  const f = CFG.tools[id];
  return { ready: !!targetUrl(id), file: f || '', missing: !!f && !fs.existsSync(f) };
}
function state() { return { tabs: TABS.map(t => ({ ...t, ...tabState(t.id) })), current, server: CFG.server, defaultServer: DEFAULT_SERVER }; }
const push = () => win && !win.isDestroyed() && win.webContents.send('state', state());

/* ---- one sandboxed view per tool, each with its own persistent storage (its sales records stay separate) ---- */
function sameDoc(a, b) { try { const x = new URL(a), y = new URL(b); return x.protocol === 'file:' ? x.pathname === y.pathname && y.protocol === 'file:' : x.origin === y.origin; } catch { return false; } }
function makeView(id) {
  const url = targetUrl(id);
  if (!url) return null;
  const v = new WebContentsView({ webPreferences: { partition: 'persist:' + id, contextIsolation: true, sandbox: true, nodeIntegration: false, preload: path.join(__dirname, 'preload-tool.js'), spellcheck: false } });
  const wc = v.webContents;
  wc.setWindowOpenHandler(({ url: u }) => { if (/^https:\/\//i.test(u)) shell.openExternal(u); return { action: 'deny' }; });
  wc.on('will-navigate', (e, u) => { if (!sameDoc(url, u)) { e.preventDefault(); if (/^https:\/\//i.test(u)) shell.openExternal(u); } });
  wc.on('will-redirect', (e, u) => { if (!sameDoc(url, u)) e.preventDefault(); });
  wc.on('before-input-event', (e, inp) => shortcut(e, inp));
  wc.loadURL(url);
  views[id] = { view: v, url };
  return v;
}
function layout() {
  if (!win) return;
  const [w, h] = win.getContentSize();
  for (const id of Object.keys(views)) views[id].view.setBounds({ x: 0, y: BAR, width: w, height: Math.max(0, h - BAR) });
}
function show(id) {
  if (!TABS.some(t => t.id === id)) return;
  current = id; CFG.last = id; saveCfg();
  for (const k of Object.keys(views)) views[k].view.setVisible(k === id);
  if (TABS.find(t => t.id === id).kind !== 'settings' && !views[id] && targetUrl(id)) {
    const v = makeView(id);
    if (v) { win.contentView.addChildView(v); layout(); v.setVisible(true); }
  }
  if (views[id]) views[id].view.webContents.focus(); else win.webContents.focus();
  push();
}
function drop(id) {
  const v = views[id]; if (!v) return;
  win.contentView.removeChildView(v.view); v.view.webContents.close(); delete views[id];
}
function shortcut(e, inp) {
  if (inp.type !== 'keyDown' || !inp.control) return;
  const n = Number(inp.key);
  if (n >= 1 && n <= TABS.length) { e.preventDefault(); show(TABS[n - 1].id); }
  if (inp.key.toLowerCase() === 'r' && views[current]) { e.preventDefault(); views[current].view.webContents.reload(); }
}

/* ---- prompt() for the tools (Electron has none): a small modal box ---- */
ipcMain.on('tp-prompt', (ev, msg, def) => {
  const parent = BrowserWindow.fromWebContents(ev.sender) || win;
  const p = new BrowserWindow({ parent, modal: true, width: 440, height: 230, resizable: false, minimizable: false, maximizable: false, show: false, title: 'Trigpoint',
    webPreferences: { contextIsolation: true, sandbox: true, preload: path.join(__dirname, 'preload-prompt.js') } });
  p.setMenu(null);
  let answered = false;
  const done = v => { if (answered) return; answered = true; ev.returnValue = v; if (!p.isDestroyed()) p.close(); };
  p.webContents.ipc.on('tp-prompt-answer', (_e, v) => done(typeof v === 'string' ? v : null));
  p.on('closed', () => done(null));
  p.loadFile(path.join(__dirname, 'prompt.html'), { query: { m: String(msg == null ? '' : msg).slice(0, 2000), d: String(def == null ? '' : def).slice(0, 2000) } });
  p.once('ready-to-show', () => p.show());
});

/* ---- shell UI ---- */
ipcMain.handle('state', () => state());
ipcMain.handle('show', (_e, id) => show(String(id)));
ipcMain.handle('pick', async (_e, id) => {
  id = String(id);
  if (!TABS.some(t => t.id === id && t.kind === 'tool')) return state();
  const r = await dialog.showOpenDialog(win, { title: 'اختار ملف أداة البائع (صفحة HTML)', properties: ['openFile'], filters: [{ name: 'أداة البائع (HTML)', extensions: ['html', 'htm'] }] });
  if (r.canceled || !r.filePaths[0]) return state();
  CFG.tools[id] = r.filePaths[0]; saveCfg(); drop(id); show(id);
  return state();
});
ipcMain.handle('forget', (_e, id) => { id = String(id); delete CFG.tools[id]; saveCfg(); drop(id); push(); return state(); });
ipcMain.handle('server', (_e, u) => {
  u = String(u || '').trim() || DEFAULT_SERVER;
  if (!validServer(u)) return { error: 'العنوان لازم يبدأ بـ https://' };
  CFG.server = u; saveCfg(); drop('server'); push(); return state();
});
ipcMain.handle('reload', (_e, id) => { if (views[id]) views[id].view.webContents.reload(); });
ipcMain.handle('reveal', (_e, id) => { const f = CFG.tools[String(id)]; if (f && fs.existsSync(f)) shell.showItemInFolder(f); });

function setupSession(id) {
  const s = session.fromPartition('persist:' + id);
  s.setPermissionRequestHandler((_wc, perm, cb) => cb(perm === 'clipboard-sanitized-write'));
  s.setPermissionCheckHandler((_wc, perm) => perm === 'clipboard-sanitized-write');
  /* downloads (activation files, backups, Excel exports): always ask where to save */
  s.on('will-download', (_e, item) => item.setSaveDialogOptions({ title: 'حفظ الملف', defaultPath: path.join(app.getPath('downloads'), item.getFilename()) }));
}

app.whenReady().then(() => {
  CFG = loadCfg();
  TABS.forEach(t => t.kind !== 'settings' && setupSession(t.id));
  Menu.setApplicationMenu(null);
  win = new BrowserWindow({ width: 1200, height: 860, minWidth: 420, minHeight: 500, title: 'Trigpoint — مركز التفعيل', icon: path.join(__dirname, 'build', 'icon.png'), backgroundColor: '#0b6e7f',
    webPreferences: { contextIsolation: true, sandbox: true, preload: path.join(__dirname, 'preload-shell.js') } });
  win.webContents.on('will-navigate', e => e.preventDefault());
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  win.webContents.on('before-input-event', (e, inp) => shortcut(e, inp));
  win.on('resize', layout);
  win.loadFile(path.join(__dirname, 'shell.html'));
  win.webContents.once('did-finish-load', () => show(TABS.some(t => t.id === CFG.last) ? CFG.last : 'server'));
});
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.on('window-all-closed', () => app.quit());

/* test hook (only when started with TP_TEST=1): lets the UI test drive the window */
if (process.env.TP_TEST === '1') module.exports = { get win() { return win; }, views, show, get CFG() { return CFG; }, saveCfg, drop };
