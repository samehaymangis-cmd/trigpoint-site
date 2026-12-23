/* Runs in each tool view. Electron has no window.prompt(), so it is supplied here as a small box. */
const { ipcRenderer, contextBridge, webFrame } = require('electron');
contextBridge.exposeInMainWorld('__tpPrompt', (m, d) => ipcRenderer.sendSync('tp-prompt', m == null ? '' : String(m), d == null ? '' : String(d)));
webFrame.executeJavaScript('window.prompt = function (m, d) { return window.__tpPrompt(m, d); };');
