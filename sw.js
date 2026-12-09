// Offline support: everything the page needs is cached on the first visit.
const PREFIX = 'snow-pit-tests-';
const CACHE = PREFIX + '2';
const FILES = [
  './',
  'favicon.svg',
  'manifest.webmanifest',
  'icons/icon-192.png',
  'icons/icon-512.png',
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

const HOME = new URL('./', location).pathname;
const type = res => (res.headers.get('content-type') || '').split(';')[0];

// Answer from the cache straight away and refresh it in the background. A weak signal never holds
// the page up, and the next visit gets whatever changed.
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  // the page is one entry whatever its query string, so links with tracking on them still update
  const page = req.mode === 'navigate' && (url.pathname === HOME || url.pathname === HOME + 'index.html');
  const key = page ? './' : req;
  e.respondWith(caches.open(CACHE).then(cache => cache.match(key).then(hit => {
    if (!hit) return fetch(req);
    // a wifi login page answers 200 for any address: never let one replace a cached file
    const fresh = fetch(req).then(res => {
      if (res.ok && !res.redirected && type(res) === type(hit)) return cache.put(key, res);
    });
    e.waitUntil(fresh.catch(() => {}));
    return hit;
  })));
});
