// Service worker: guarda uma cópia do site para abrir sem internet. Com internet, sempre busca a versão mais nova.
const VERSAO = 'ideiaslab-202612142144';
const ARQUIVOS = ["./", "buscar.html", "celular.html", "diagnostico.html", "feedback-config.js", "feedback.html", "feedbacks.html", "ferramentas.html", "glossario.html", "guias.html", "icon-180.png", "icon-192.png", "icon-512.png", "index.html", "linha-do-tempo.html", "manifest.webmanifest", "novidades.html", "og-image.png", "projetos.html", "quiz.html", "sobre.html"];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSAO).then(function (c) { return Promise.all(ARQUIVOS.map(function (a) { return c.add(a).catch(function () {}); })); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== VERSAO; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); }));
});
function guardar(req, r) { if (r && (r.ok || r.type === 'opaque')) { var c = r.clone(); caches.open(VERSAO).then(function (ch) { ch.put(req, c); }); } return r; }
self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var u = new URL(req.url), mesmo = u.origin === self.location.origin;
  var fonte = u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com';
  if (!mesmo && !fonte) return;
  if (mesmo) {
    e.respondWith(fetch(req).then(function (r) { return guardar(req, r); }).catch(function () {
      return caches.match(req, { ignoreSearch: true }).then(function (r) { return r || caches.match('index.html'); });
    }));
  } else {
    e.respondWith(caches.match(req).then(function (h) {
      var rede = fetch(req).then(function (r) { return guardar(req, r); }).catch(function () { return h; });
      return h || rede;
    }));
  }
});
