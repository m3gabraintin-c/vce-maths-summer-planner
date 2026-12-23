/* Service worker: keeps the site usable with no connection. Generated into ../sw.js by src/build.py,
   which fills in VERSION from the built pages, so every content change makes a new cache.
   Pages: network first (always the newest when online), cache when offline.
   KaTeX (pinned 0.16.11) and Google Fonts: cache first, since those URLs never change. */
const VERSION='c8941fa86a3f', CACHE='vce-maths-'+VERSION;
const PAGES=['./','index.html','methods.html','specialist.html','specialist34.html'];
const KATEX='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/';
const STATIC=[KATEX+'katex.min.css',KATEX+'katex.min.js',KATEX+'contrib/auto-render.min.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(async c=>{
  await c.addAll(PAGES.map(p=>new Request(p,{cache:'reload'})));
  await Promise.all(STATIC.map(u=>fetch(u,{mode:'cors'}).then(r=>r.ok&&c.put(u,r)).catch(()=>{}))); // offline at install: fetched later
}))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('vce-maths-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('message',e=>{if(e.data==='skipWaiting')self.skipWaiting()});
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
  if(u.origin===location.origin){ // pages: network first, fall back to the cache (ignoring #hash and ?query)
    e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res})
      .catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match(r.mode==='navigate'?'index.html':r))));
    return}
  if(r.url.startsWith(KATEX)||/^fonts\.(googleapis|gstatic)\.com$/.test(u.host)){ // fixed versions: cache first
    e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res})))}
});
