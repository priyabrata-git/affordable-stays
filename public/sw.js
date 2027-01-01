// Affordable Stays service worker — v136-2027-01-01
// Versioned cache: bump VERSION every deploy; activate deletes old
// stays caches (cache bust). Images/fonts:
// cache-first. HTML: stale-while-revalidate, no disruptive auto-reload.
const VERSION = "v136-2027-01-01";
const CACHE = "stays-" + VERSION;
const MAX_ENTRIES = 700;
const CORE = ["/", "/stays-manifest.webmanifest", "/assets/stays-latin.woff2", "/assets/stays-bn.woff2"];
let writes = 0;

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE)
    .then((c) => Promise.allSettled(CORE.map(url => c.add(url))))
    .then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys()
    .then((keys) => Promise.all(keys
      .filter((k) => k.startsWith("stays-") && k !== CACHE)
      .map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});

async function prune(cache) {
  const keys = (await cache.keys()).filter(req => !CORE.includes(new URL(req.url).pathname));
  if (keys.length > MAX_ENTRIES)
    await Promise.all(keys.slice(0, keys.length - MAX_ENTRIES)
      .map((k) => cache.delete(k)));
}

function isCacheFirst(url) {
  if (url.origin === self.location.origin)
    return url.pathname.startsWith("/assets/") || url.pathname.startsWith("/stays-images/") ||
      /\.(?:webp|jpe?g|png|svg|ico|woff2?|ttf)$/.test(url.pathname);
  // Let MapLibre and HTTP cache manage vector resources without duplicate writes
  return url.hostname === "stays-images.nothipotro.workers.dev" || url.hostname === "images.priyabrata.fun" ||
    url.hostname === "fonts.gstatic.com" ||
    url.hostname === "fonts.googleapis.com";
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);

  // HTML: stale-while-revalidate
  if (req.mode === "navigate" ||
      (url.origin === self.location.origin &&
       (url.pathname === "/" || url.pathname === "/stays" ||
        url.pathname === "/stays.html"))) {
    const cache = caches.open(CACHE);
    const cached = cache.then(async c => await c.match(req, {ignoreSearch:true}) || await c.match("/"));
    const network = fetch(req, {cache:"no-store"}).then(async res => {
      if(res.ok) await (await cache).put("/",res.clone());
      return res;
    }).catch(()=>cached);
    e.waitUntil(network.then(()=>{},()=>{}));
    e.respondWith(cached.then(hit=>hit || network).then(res=>res || Response.error()));
    return;
  }

  // Cache bundled assets and approved photo and font hosts first.
  if (isCacheFirst(url)) {
    const cache = caches.open(CACHE);
    let save = Promise.resolve();
    const response = cache.then(async c=>{
      const hit = await c.match(req);
      if(hit) return hit;
      const res = await fetch(req);
      if(res.ok || res.type==="opaque"){
        save = c.put(req,res.clone()).then(async ()=>{
          if(++writes % 32===0) await prune(c);
        }).catch(()=>{});
      }
      return res;
    });
    e.waitUntil(response.then(()=>save,()=>{}));
    e.respondWith(response);
  }
});
