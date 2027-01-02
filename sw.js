// Service worker: guarda uma cópia do site para abrir sem internet. Com internet, sempre busca a versão mais nova.
const VERSAO = 'ideiaslab-202701021453';
const ARQUIVOS_REMOVIDO = ["./", "404.html", "buscar.html", "celular-novo.html", "celular.html", "checklist-seguranca.html", "comecar.html", "comprar-celular-por-preco.html", "comprar-usado.html", "diagnostico.html", "dica-da-semana.html", "feedback.html", "feedbacks.html", "ferramentas.html", "glossario.html", "guia-adb.html", "guia-app-fecha-sozinho.html", "guia-app-nao-abre.html", "guia-app-nao-instala.html", "guia-backup-fotos-contatos.html", "guia-bateria-durando-mais.html", "guia-bateria-nao-carrega.html", "guia-bluetooth-nao-conecta.html", "guia-camera-embacada.html", "guia-camera-nao-abre.html", "guia-carregador-carrega-devagar.html", "guia-celular-com-anuncios.html", "guia-celular-como-webcam.html", "guia-celular-esquentando.html", "guia-celular-lento.html", "guia-celular-molhado.html", "guia-celular-nao-atualiza.html", "guia-celular-nao-liga.html", "guia-celular-nao-recebe-ligacoes.html", "guia-celular-nao-vibra.html", "guia-celular-reiniciando-sozinho.html", "guia-celular-roubado.html", "guia-checklist-antes-de-mexer.html", "guia-chip-sem-sinal.html", "guia-dados-moveis-sem-internet.html", "guia-esqueci-senha-celular.html", "guia-liberar-espaco.html", "guia-limpar-contas-antigas.html", "guia-microfone-nao-funciona.html", "guia-notificacoes-nao-chegam.html", "guia-opcoes-desenvolvedor.html", "guia-play-store-nao-baixa.html", "guia-recuperar-fotos-apagadas.html", "guia-root.html", "guia-som-baixo.html", "guia-tela-preta.html", "guia-touch-nao-funciona.html", "guia-trocar-de-celular.html", "guia-trocar-tela.html", "guia-whatsapp-sem-espaco.html", "guia-wifi-lento.html", "guia-wifi-nao-conecta.html", "guias.html", "index.html", "linha-do-tempo.html", "marca-motorola.html", "marca-samsung.html", "marca-xiaomi.html", "mitos.html", "novidades.html", "privacidade.html", "projetos.html", "quiz.html", "salvos.html", "sobre.html", "tema-bateria.html", "tema-camera-tela.html", "tema-espaco.html", "tema-seguranca.html", "tema-sistema.html", "temas.html", "estilo.min.css", "site.min.js", "feedback-config.js", "dados.json", "versao.json", "busca.json", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "og-image.jpg"];

/* NUCLEO: o pouco que precisa entrar no primeiro acesso. Antes o service worker
   baixava as 50 paginas na primeira visita e isso atrasava o carregamento no
   celular. As outras paginas entram no cache quando a pessoa abre cada uma. */
const NUCLEO = ['./', 'index.html', 'guias.html', 'buscar.html', 'estilo.min.css', 'site.min.js',
  'feedback-config.js', 'dados.json', 'versao.json', 'busca.json', 'manifest.webmanifest',
  'icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-192.png', 'icon-maskable-512.png'];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSAO).then(function (c) { return Promise.all(NUCLEO.map(function (a) { return c.add(a).catch(function () {}); })); }).then(function () { return self.skipWaiting(); }));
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
