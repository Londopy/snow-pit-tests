// Offline support: everything the page needs is cached on the first visit.
const PREFIX = 'snow-pit-tests-';
const CACHE = PREFIX + '1';
const FILES = [
  './',
  'favicon.svg',
  'vendor/three.min.js',
  'fonts/ibm-plex-mono-400.woff2',
  'fonts/ibm-plex-mono-500.woff2',
  'fonts/ibm-plex-sans.woff2',
  'fonts/space-grotesk.woff2'
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});

// other sites share this origin, so only this page's old caches are removed
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith(PREFIX) && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Answer from the cache straight away and refresh it in the background. A weak signal never holds
// the page up, and the next visit gets whatever changed.
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(caches.open(CACHE).then(cache => cache.match(req, {ignoreSearch: true}).then(hit => {
    const fresh = fetch(req).then(res => {
      if (res.ok) cache.put(req, res.clone());
      return res;
    });
    if (!hit) return fresh;
    e.waitUntil(fresh.catch(() => {}));
    return hit;
  })));
});
