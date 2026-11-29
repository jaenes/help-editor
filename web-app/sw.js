// HeLP-Editor · Offline-Speicher der Web-App
// Die Version wird beim Bauen aus dem Inhalt von index.html berechnet. Ändert sich der Editor,
// ändert sich diese Datei – der Browser lädt dann die neue Version und der Editor meldet „Neue Version“.
const VERSION = 'c11d36223ad6';
const CACHE = 'help-editor-' + VERSION;
const DATEIEN = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/maskable-512.png',
  './icons/apple-touch-icon.png',
  './icons/favicon-64.png',
];

self.addEventListener('install', e => {
  // cache: 'reload' umgeht den Browser-Zwischenspeicher – sonst landet bei einem Update evtl. die alte Seite im neuen Speicher
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k.startsWith('help-editor-') && k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Zuerst aus dem Offline-Speicher, sonst aus dem Netz; Seitenaufrufe ohne Netz bekommen immer den Editor.
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  e.respondWith(
    caches.match(req, { ignoreSearch: true }).then(treffer => treffer || fetch(req).catch(() =>
      req.mode === 'navigate' ? caches.match('./index.html') : Response.error()))
  );
});
