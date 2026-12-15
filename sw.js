// Service worker: guarda uma cópia do site para abrir sem internet. Com internet, sempre busca a versão mais nova.
const VERSAO = 'ideiaslab-202612151030';
const ARQUIVOS = ["./", "404.html", "buscar.html", "celular.html", "checklist-seguranca.html", "comecar.html", "dados.json", "diagnostico.html", "estilo.css", "feedback-config.js", "feedback.html", "feedbacks.html", "ferramentas.html", "glossario.html", "guia-adb.html", "guia-backup-fotos-contatos.html", "guia-bateria-durando-mais.html", "guia-bateria-nao-carrega.html", "guia-celular-como-webcam.html", "guia-checklist-antes-de-mexer.html", "guia-liberar-espaco.html", "guia-limpar-contas-antigas.html", "guia-opcoes-desenvolvedor.html", "guia-root.html", "guia-trocar-de-celular.html", "guia-wifi-lento.html", "guias.html", "icon-180.png", "icon-192.png", "icon-512.png", "index.html", "linha-do-tempo.html", "manifest.webmanifest", "novidades.html", "og-image.jpg", "projetos.html", "quiz.html", "salvos.html", "site.js", "sobre.html"];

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
      return caches.match(req, { ignoreSearch: true }).then(function (r) {
        if (r) return r;
        if (req.mode === 'navigate') return caches.match('index.html');
        return new Response('Sem conexão.', { status: 503, statusText: 'Offline', headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
      });
    }));
  } else {
    e.respondWith(caches.match(req).then(function (h) {
      var rede = fetch(req).then(function (r) { return guardar(req, r); }).catch(function () { return h; });
      return h || rede;
    }));
  }
});
