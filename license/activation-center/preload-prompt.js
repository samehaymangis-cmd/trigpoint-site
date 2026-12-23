const { ipcRenderer, contextBridge } = require('electron');
contextBridge.exposeInMainWorld('tp', { answer: v => ipcRenderer.send('tp-prompt-answer', v) });
