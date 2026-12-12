// HeLP Desk · Offline-Speicher der Web-App
// Die Version wird beim Bauen aus dem Inhalt von index.html berechnet. Ändert sich der Editor,
// ändert sich diese Datei – der Browser lädt dann die neue Version und der Editor meldet „Neue Version“.
// Live (…/help-editor/) und Beta (…/help-editor/beta/) haben getrennte Speicher.
const VERSION = '__VERSION__';
const KANAL = '__KANAL__';
const PREFIX = 'help-editor-' + KANAL + '-';
const CACHE = PREFIX + VERSION;
const DATEIEN = [
  './',
  './index.html',
  './manifest.webmanifest',
  './neuigkeiten.json',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/maskable-512.png',
  './icons/apple-touch-icon.png',
  './icons/favicon-64.png',
];
const BASIS = new URL('./', self.location).pathname;

self.addEventListener('install', e => {
  // cache: 'reload' umgeht den Browser-Zwischenspeicher – sonst landet bei einem Update evtl. die alte Seite im neuen Speicher
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

// Alte Speicher dieses Kanals aufräumen (Live räumt auch die Speicher der früheren Versionen ohne Kanal auf)
const alt = k => k !== CACHE && (k.startsWith(PREFIX) || (KANAL === 'live' && /^help-editor-[0-9a-f]{12}$/.test(k)));
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(alt).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

// Zuerst aus dem Offline-Speicher, sonst aus dem Netz; Seitenaufrufe ohne Netz bekommen immer den Editor.
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  // Die Live-Version mischt sich nicht in die Beta ein (die liegt in einem Unterordner)
  if (KANAL === 'live' && url.pathname.startsWith(BASIS + 'beta/')) return;
  // HeLP Manager (Unterordner manager/) hat einen eigenen Offline-Speicher
  if (url.pathname.startsWith(BASIS + 'manager/')) return;
  // Die Microsoft-Anmeldung (msal/) lädt nur, wer die Teams-Anbindung aktiviert hat – sie kommt erst beim ersten Abruf in den Speicher.
  const merken = url.pathname.startsWith(BASIS + 'msal/');
  e.respondWith(
    caches.open(CACHE).then(c => c.match(req, { ignoreSearch: true }).then(treffer => treffer || fetch(req).then(antwort => {
      if (merken && antwort.ok) c.put(req, antwort.clone());
      return antwort;
    }).catch(() =>
      req.mode === 'navigate' ? c.match('./index.html') : Response.error())))
  );
});
