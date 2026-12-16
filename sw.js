/* Trigpoint Studio service worker — lets the two online tools work offline once opened or installed.
   Pages: network first (always fresh when online). Versioned JS/CSS, vendor libs, icons, fonts: cache first.
   Everything else (other pages, map tiles, the counter) goes straight to the network. */
const V='tp-tools-v3';
const PAGES=['/tools/geoconvert','/tools/xyz2cad','/tools/geoformats'];
const EXTRA=['/assets/vendor/leaflet/leaflet.css','/assets/vendor/leaflet/leaflet.js','/favicon.svg','/assets/pwa/geoconvert-any-192.png','/assets/pwa/xyz2cad-any-192.png','/assets/pwa/geoformats-any-192.png','/assets/vendor/openlocationcode.js'];
async function precache(){const c=await caches.open(V);
 for(const p of PAGES){try{const r=await fetch(p,{cache:'no-store'});if(!r.ok)continue;await c.put(p,r.clone());const h=await r.text();
  const urls=[...h.matchAll(/(?:src|href)="([^"#:]+\.(?:js|css|png|svg|webmanifest)(?:\?v=[0-9a-f]+)?)"/g)].map(m=>new URL(m[1],self.location.origin+'/').href);
  await Promise.all(urls.map(u=>c.add(u).catch(()=>{})))}catch(e){}}
 await Promise.all(EXTRA.map(u=>c.add(u).catch(()=>{})))}
self.addEventListener('install',e=>{e.waitUntil(precache().then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('tp-')&&k!==V)await caches.delete(k);await self.clients.claim()})())});
const isTool=p=>PAGES.some(x=>p===x||p===x+'.html');
const cacheable=u=>u.origin===self.location.origin?(/[?&]v=[0-9a-f]+/.test(u.search)||u.pathname.startsWith('/assets/vendor/')||u.pathname.startsWith('/assets/pwa/')||u.pathname.startsWith('/assets/fonts/')||u.pathname==='/favicon.svg'):(u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com');
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(r.mode==='navigate'&&u.origin===self.location.origin&&isTool(u.pathname)){const key=u.pathname.replace(/\.html$/,'');
  e.respondWith((async()=>{const c=await caches.open(V);try{const ctl=new AbortController();const tm=setTimeout(()=>ctl.abort(),4000);const n=await fetch(r,{signal:ctl.signal});clearTimeout(tm);if(n.ok&&!n.redirected)c.put(key,n.clone());return n}catch(err){return (await c.match(key,{ignoreSearch:true}))||Response.error()}})());return}
 if(cacheable(u)){e.respondWith((async()=>{const c=await caches.open(V);const hit=await c.match(r);if(hit)return hit;try{const n=await fetch(r);if(n.ok||n.type==='opaque')c.put(r,n.clone());return n}catch(err){return hit||Response.error()}})())}
});
