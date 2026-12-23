const { ipcRenderer, contextBridge } = require('electron');
contextBridge.exposeInMainWorld('hub', {
  state: () => ipcRenderer.invoke('state'),
  show: id => ipcRenderer.invoke('show', id),
  pick: id => ipcRenderer.invoke('pick', id),
  forget: id => ipcRenderer.invoke('forget', id),
  server: u => ipcRenderer.invoke('server', u),
  reload: id => ipcRenderer.invoke('reload', id),
  reveal: id => ipcRenderer.invoke('reveal', id),
  onState: f => ipcRenderer.on('state', (_e, s) => f(s))
});
