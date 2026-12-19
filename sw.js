// Service worker: fa funzionare l'app anche senza rete.
// Quando cambi i file, aumenta il numero di versione qui sotto.
const VERSIONE = 'squadra-v23';
const FILE = ['./', './index.html', './config.js', './manifest.json', './dati.json', './img/logo.png',
  './icons/icon-192.png', './icons/icon-512.png', './icons/apple-touch-icon.png',
  './img/foto/cena.jpg',
  './img/shop/banner.jpg', './img/shop/bundle.jpg',
  './img/shop/felpa.jpg',
  './img/shop/tshirt.jpg',
  './img/shop/cappello.jpg',
  './img/shop/berretto.jpg',
  './img/sponsor/bianco/sport24.png', './img/sponsor/bianco/faraona.png', './img/sponsor/bianco/grucar.png', './img/sponsor/bianco/pavem.png', './img/sponsor/bianco/tecnograff.png', './img/sponsor/bianco/blade.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSIONE).then(c => c.addAll(FILE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSIONE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Prima la rete (dati sempre aggiornati), se manca si usa la copia salvata
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(
    fetch(e.request)
      .then(r => { const copia = r.clone(); caches.open(VERSIONE).then(c => c.put(e.request, copia)); return r; })
      .catch(() => caches.match(e.request).then(r => r || caches.match('./index.html')))
  );
});
