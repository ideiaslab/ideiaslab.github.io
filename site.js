/* IdeiasLab — JavaScript comum a todas as páginas.
   Mude a versão só aqui: ela aparece no menu de todas as páginas. */
var IDEIASLAB_VERSAO = 'V_0.8.9.6-Alpha';

/* ---- float ---- */
(function () {
  var barra = document.querySelector('.flutuante');
  var topo = document.querySelector('.topo');
  if (!barra) return;
  var ultimo = window.scrollY, timer, travado = false;
  function topoVisivel(v) { if (topo) topo.classList.toggle('visivel', v && window.scrollY > 240); }
  function mostrar() { barra.classList.remove('escondida'); topoVisivel(true); }
  function esconder() { barra.classList.add('escondida'); topoVisivel(false); }
  window.addEventListener('scroll', function () {
    var y = Math.max(0, window.scrollY), d = y - ultimo;
    ultimo = y;
    if (!travado) {
      if (d > 4 && y > 80) esconder();
      else if (d < -4 || y <= 80) mostrar();
    }
    clearTimeout(timer);
    timer = setTimeout(mostrar, 200);
  }, { passive: true });
  barra.addEventListener('click', function () {
    travado = true; mostrar();
    setTimeout(function () { travado = false; }, 900);
  });
  barra.addEventListener('focusin', mostrar);
  if (topo) topo.addEventListener('click', function () {
    var curto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: curto ? 'auto' : 'smooth' });
  });
  mostrar();
})();

/* ---- reveal ---- */
(function () {
  var cards = document.querySelectorAll('.cartao');
  function mostrarTudo() { cards.forEach(function (c) { c.classList.add('visto'); }); }
  try {
    if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { mostrarTudo(); return; }
    var io = new IntersectionObserver(function (entradas) {
      var n = 0;
      entradas.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.style.setProperty('--atraso', Math.min(n * 70, 350) + 'ms');
        e.target.classList.add('visto');
        io.unobserve(e.target);
        n++;
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    var observar = function (lista) {
      lista.forEach(function (c) { c.classList.remove('visto'); io.unobserve(c); io.observe(c); });
    };
    observar(cards);
    document.addEventListener('filtrado', function () { observar(document.querySelectorAll('#dicas .cartao')); });
  } catch (e) { mostrarTudo(); }
})();

/* ---- theme ---- */
(function () {
  var raiz = document.documentElement, tema = document.getElementById('tema'), btn = document.getElementById('menu-btn');
  var caixa = document.getElementById('menu-caixa'), barra = document.querySelector('.flutuante-topo');
  var mq = window.matchMedia('(prefers-color-scheme: dark)');
  function escuro() { var t = raiz.getAttribute('data-theme'); return t ? t === 'dark' : mq.matches; }
  function atualizar() {
    var d = escuro();
    tema.setAttribute('data-modo', d ? 'dark' : 'light');
    tema.setAttribute('aria-label', d ? 'Mudar para modo claro' : 'Mudar para modo escuro');
    document.querySelectorAll('meta[name="theme-color"]').forEach(function (m) { m.setAttribute('content', d ? '#13141b' : '#f6f8fc'); });
  }
  function aplicar(novo) {
    raiz.setAttribute('data-theme', novo);
    try { localStorage.setItem('ideiaslab-tema', novo); } catch (e) {}
    atualizar();
  }
  tema.addEventListener('click', function () {
    var novo = escuro() ? 'light' : 'dark';
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { aplicar(novo); return; }
    if (document.startViewTransition) {
      var r = tema.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
      var raio = Math.hypot(Math.max(x, window.innerWidth - x), Math.max(y, window.innerHeight - y));
      var t = document.startViewTransition(function () { aplicar(novo); });
      t.ready.then(function () {
        raiz.animate(
          { clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + raio + 'px at ' + x + 'px ' + y + 'px)'] },
          { duration: 650, easing: 'cubic-bezier(.4,0,.2,1)', pseudoElement: '::view-transition-new(root)' }
        );
      }).catch(function () {});
    } else {
      raiz.classList.add('tema-animando');
      aplicar(novo);
      setTimeout(function () { raiz.classList.remove('tema-animando'); }, 600);
    }
  });
  if (mq.addEventListener) mq.addEventListener('change', atualizar);
  atualizar();
  requestAnimationFrame(function () { requestAnimationFrame(function () { raiz.classList.add('pronto'); }); });
  function menu(abre) {
    caixa.classList.toggle('aberta', abre);
    var v = document.getElementById('menu-veu-topo'); if (v) v.classList.toggle('aberta', abre);
    btn.setAttribute('aria-expanded', abre ? 'true' : 'false');
    btn.setAttribute('aria-label', abre ? 'Fechar menu' : 'Abrir menu');
  }
  btn.addEventListener('click', function () { menu(!caixa.classList.contains('aberta')); });
  caixa.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  document.addEventListener('click', function (e) { if (!caixa.contains(e.target) && !btn.contains(e.target)) menu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && caixa.classList.contains('aberta')) { menu(false); btn.focus(); } });
  var ultimo = window.scrollY, timer;
  function mostrar() { barra.classList.remove('escondida'); }
  window.addEventListener('scroll', function () {
    var y = Math.max(0, window.scrollY), d = y - ultimo;
    ultimo = y;
    if (caixa.classList.contains('aberta')) menu(false);
    if (d > 4 && y > 80) barra.classList.add('escondida'); else if (d < -4 || y <= 80) mostrar();
    clearTimeout(timer); timer = setTimeout(mostrar, 200);
  }, { passive: true });
})();

/* ---- menub ---- */
(function () {
  var btn = document.getElementById('menu-baixo'), painel = document.getElementById('menu-baixo-painel'), veu = document.getElementById('menu-veu'), barra = document.querySelector('.flutuante');
  if (!btn || !painel || !barra) return;
  function abrir() {
    var b = btn.getBoundingClientRect(), r = barra.getBoundingClientRect(), w = window.innerWidth, dir = Math.max(12, w - r.right);
    painel.style.bottom = (window.innerHeight - r.top + 10) + 'px';
    painel.style.right = dir + 'px';
    painel.style.transformOrigin = 'calc(100% - ' + Math.max(0, (w - dir) - (b.left + b.width / 2)) + 'px) 100%';
    painel.classList.add('aberta'); veu.classList.add('aberta');
    btn.setAttribute('aria-expanded', 'true');
  }
  function fechar() {
    painel.classList.remove('aberta'); veu.classList.remove('aberta');
    btn.setAttribute('aria-expanded', 'false');
  }
  btn.addEventListener('click', function () { if (painel.classList.contains('aberta')) fechar(); else abrir(); });
  painel.addEventListener('click', function (e) { if (e.target.closest('a')) fechar(); });
  document.addEventListener('click', function (e) { if (!painel.contains(e.target) && !btn.contains(e.target)) fechar(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && painel.classList.contains('aberta')) { fechar(); btn.focus(); } });
  window.addEventListener('scroll', fechar, { passive: true });
  window.addEventListener('resize', fechar);
})();

/* ---- share ---- */
(function () {
  var C = window.IDEIASLAB || {};
  if (C.GOATCOUNTER) {
    var g = document.createElement('script');
    g.async = true; g.src = 'https://gc.zgo.at/count.js';
    g.setAttribute('data-goatcounter', 'https://' + C.GOATCOUNTER + '.goatcounter.com/count');
    document.head.appendChild(g);
  }
  var toast = document.createElement('div'), tt;
  toast.className = 'toast'; toast.setAttribute('role', 'status'); document.body.appendChild(toast);
  function aviso(msg) { toast.textContent = msg; toast.classList.add('on'); clearTimeout(tt); tt = setTimeout(function () { toast.classList.remove('on'); }, 4500); }
  var ICO = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>';
  function enviar(card) {
    var h = card.querySelector('h3'), p = card.querySelector('p');
    var titulo = h ? h.textContent.trim() : document.title, texto = p ? p.textContent.trim() : '';
    var sec = card.closest('section[id]'), url = location.href.split('#')[0] + (sec ? '#' + sec.id : '');
    var dados = { title: titulo, text: (titulo + (texto ? ': ' + texto : '')).slice(0, 220), url: url };
    if (navigator.share) { navigator.share(dados).catch(function () {}); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(dados.text + ' ' + url).then(function () { aviso('Link copiado para compartilhar.'); }, function () { aviso('Não consegui copiar o link.'); });
    } else { aviso('Seu navegador não permite compartilhar por aqui.'); }
  }
  document.querySelectorAll('#dicas .cartao, #curiosidades .cartao, #dica-do-dia .cartao, .guia').forEach(function (card) {
    var b = document.createElement('button'), guia = card.classList.contains('guia'), h = card.querySelector('h3');
    b.type = 'button'; b.className = 'compartilhar' + (guia ? ' compartilhar-fim' : '');
    b.setAttribute('aria-label', 'Compartilhar: ' + (h ? h.textContent.trim() : 'esta página'));
    b.innerHTML = ICO + (guia ? '<span>Compartilhar este guia</span>' : '');
    b.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); enviar(card); });
    if (!guia) card.classList.add('com-share');
    card.appendChild(b);
  });
  var inst = document.getElementById('instalar'), evento = null;
  if (inst && ((window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone)) inst.style.display = 'none';
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); evento = e; });
  window.addEventListener('appinstalled', function () { evento = null; if (inst) inst.style.display = 'none'; aviso('App instalado!'); });
  if (inst) inst.addEventListener('click', function (e) {
    e.preventDefault();
    if (evento) { var ev = evento; evento = null; ev.prompt(); return; }
    aviso(/iphone|ipad|ipod/i.test(navigator.userAgent)
      ? 'No iPhone: toque em Compartilhar e depois em “Adicionar à Tela de Início”.'
      : 'Abra o menu do navegador (⋮) e escolha “Instalar app” ou “Adicionar à tela inicial”.');
  });
  var cs = document.getElementById('compartilhar-site');
  if (cs) cs.addEventListener('click', function (e) {
    e.preventDefault();
    var d = { title: 'IdeiasLab', text: 'Dicas e projetos de tecnologia, testados na prática.', url: location.origin + '/' };
    if (navigator.share) { navigator.share(d).catch(function () {}); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(d.url).then(function () { aviso('Link do site copiado.'); }, function () { aviso('Não consegui copiar o link.'); });
    else aviso('Seu navegador não permite compartilhar por aqui.');
  });
  window.ideiasAviso = aviso;
  window.addEventListener('offline', function () { aviso('Você está offline. Mostrando a versão salva do site.'); });
  window.addEventListener('online', function () { aviso('Conexão de volta.'); });
  (function () {
    var logo = document.querySelector('header .logo'), cab = document.querySelector('header'), raiz = document.documentElement, canto = false;
    if (!logo || !cab) return;
    var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function mover(vai) {
      if (vai && !cab.style.minHeight) { cab.style.boxSizing = 'border-box'; cab.style.minHeight = cab.offsetHeight + 'px'; }
      var a = logo.getBoundingClientRect();
      raiz.classList.toggle('logo-canto', vai); canto = vai;
      if (!vai) cab.style.minHeight = '';
      if (reduz || !logo.animate) return;
      var b = logo.getBoundingClientRect(), s = a.width / b.width;
      logo.animate([
        { transformOrigin: 'top left', transform: 'translate(' + (a.left - b.left) + 'px,' + (a.top - b.top) + 'px) scale(' + s + ')' },
        { transformOrigin: 'top left', transform: 'none' }
      ], { duration: 480, easing: 'cubic-bezier(.22,1.25,.36,1)' });
    }
    function checar() { var y = window.scrollY; if (!canto && y > 80) mover(true); else if (canto && y < 20) mover(false); }
    window.addEventListener('scroll', checar, { passive: true });
    checar();
  })();
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () {});
})();

/* Mostra a versão em todos os lugares que usam a classe .versao */
(function () {
  document.querySelectorAll('.versao').forEach(function (el) { el.textContent = IDEIASLAB_VERSAO; });
})();

/* ---- Termos do glossÃ¡rio clicÃ¡veis nos guias ---- */
(function () {
    var T = {"adb": "Ferramenta de linha de comando do computador para conversar com o celular por cabo USB, depois de ativar a depuração USB.", "apk": "Arquivo de instalação de apps Android. Instalar APKs de fontes desconhecidas é arriscado, então baixe só de sites confiáveis.", "bootloader": "Programa que roda quando o celular liga e carrega o sistema. Vem bloqueado de fábrica, e desbloqueá-lo costuma apagar todos os dados.", "brick": "Celular que não liga nem responde, como um tijolo. O soft brick tem conserto por software, e o hard brick costuma precisar de assistência.", "fastboot": "Modo do celular, ligado ao bootloader, em que o computador envia arquivos e comandos para as partições do aparelho.", "flash": "Gravar um arquivo, como uma ROM, um kernel ou um recovery, direto na memória do aparelho.", "kernel": "O núcleo do sistema, que faz a ponte entre o hardware e o Android. Cada modelo tem o seu.", "kernelsu": "Solução de root que funciona dentro do kernel e libera o acesso de administrador só para os apps que você autorizar. Exige um kernel compatível.", "knox": "Plataforma de segurança da Samsung. Mexer no sistema pode disparar o contador Knox e desativar recursos como o Samsung Pay e a Pasta Segura.", "ota": "Atualização enviada “pelo ar” pelo fabricante. Em aparelhos modificados, ela pode falhar ou desfazer alterações.", "recovery": "Modo de recuperação, separado do Android, usado para restaurar o aparelho de fábrica e instalar atualizações.", "rom": "Versão do sistema instalada no celular. A stock é a original do fabricante, e a custom é feita pela comunidade, como a LineageOS.", "root": "Acesso de administrador ao sistema Android. Permite mexer em partes protegidas, mas pode anular a garantia e bloquear apps de banco.", "twrp": "Recovery personalizado muito conhecido, usado para fazer backup completo e instalar arquivos. Não existe para todos os modelos."}, nomes = Object.keys(T).sort(function (a, b) { return b.length - a.length; });
    var re = new RegExp('\\b(' + nomes.join('|') + ')\\b', 'gi'), pop = document.createElement('div');
    pop.className = 'termo-pop'; pop.setAttribute('role', 'dialog'); document.body.appendChild(pop);
    function fechar() { pop.classList.remove('on'); }
    document.querySelectorAll('.guia li').forEach(function (li) {
      var texto = li.textContent, usados = {}, ult = 0, frag = document.createDocumentFragment(), m;
      re.lastIndex = 0;
      while ((m = re.exec(texto))) {
        var k = m[1].toLowerCase();
        if (usados[k]) continue;
        usados[k] = 1;
        frag.appendChild(document.createTextNode(texto.slice(ult, m.index)));
        var b = document.createElement('button'); b.type = 'button'; b.className = 'termo'; b.textContent = m[1]; b.dataset.k = k;
        frag.appendChild(b); ult = m.index + m[1].length;
      }
      if (ult) {
        frag.appendChild(document.createTextNode(texto.slice(ult)));
        var w = document.createElement('span'); w.appendChild(frag); li.textContent = ''; li.appendChild(w);
      }
    });
    document.addEventListener('click', function (e) {
      var b = e.target.closest('.termo');
      if (!b) { if (!pop.contains(e.target)) fechar(); return; }
      var r = b.getBoundingClientRect(), w = Math.min(300, window.innerWidth - 24), abaixo = window.innerHeight - r.bottom > 220;
      pop.textContent = '';
      var h = document.createElement('b'), p = document.createElement('p'), a = document.createElement('a');
      h.textContent = b.textContent; p.textContent = T[b.dataset.k]; a.href = 'glossario.html'; a.textContent = 'Ver no glossário';
      pop.appendChild(h); pop.appendChild(p); pop.appendChild(a);
      pop.style.width = w + 'px'; pop.style.left = Math.max(12, Math.min(r.left, window.innerWidth - w - 12)) + 'px';
      pop.style.top = abaixo ? (r.bottom + 8) + 'px' : 'auto'; pop.style.bottom = abaixo ? 'auto' : (window.innerHeight - r.top + 8) + 'px';
      pop.classList.add('on');
    });
    window.addEventListener('scroll', fechar, { passive: true });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') fechar(); });
  })();

/* ---- Conta as dicas de cada tema nos cartões da página inicial ---- */
(function () {
  var cards = document.querySelectorAll('#temas .tema-card');
  if (!cards.length) return;
  var dicas = document.querySelectorAll('#dicas .cartao');
  cards.forEach(function (b) {
    var n = 0;
    dicas.forEach(function (c) { if (c.dataset.tema === b.dataset.valor) n++; });
    var s = b.querySelector('small');
    if (s && n) s.textContent = n + ' dicas';
  });
})();
