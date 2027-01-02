/* IdeiasLab — JavaScript comum a todas as páginas.
   Mude a versão só aqui: ela aparece no menu de todas as páginas. */
var IDEIASLAB_VERSAO = 'V_1.9.8';

/* ---- float ---- */
(function () {
  var barra = document.querySelector('.flutuante');
  var topo = document.querySelector('.topo');
  if (!barra) return;
  var ultimo = window.scrollY, timer, travado = false;
  function topoVisivel(v) { if (topo) topo.classList.toggle('visivel', v && window.scrollY > 240); }
  function mostrar() { barra.classList.remove('escondida'); topoVisivel(true); }
  function esconder() { if (barra.classList.contains('busca-aberta')) return; barra.classList.add('escondida'); topoVisivel(false); }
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

/* ---- bolha: pausa a animação quando a ilustração sai da tela ---- */
(function () {
  var artes = document.querySelectorAll('.arte-lab');
  if (!artes.length || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (e) { e.target.classList.toggle('pausado', !e.isIntersecting); });
  });
  artes.forEach(function (a) { io.observe(a); });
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
      function limpar() { raiz.classList.remove('tema-trocando'); }
      raiz.classList.add('tema-trocando');
      var t = document.startViewTransition(function () { aplicar(novo); });
      if (t.finished) t.finished.then(limpar, limpar);
      setTimeout(limpar, 900);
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
  var largo = window.matchMedia('(min-width: 900px)');
  var abertoEm = 0;
  function abrir() {
    var b = btn.getBoundingClientRect(), r = barra.getBoundingClientRect(), w = window.innerWidth, dir = Math.max(12, w - r.right);
    if (largo.matches) {
      /* no computador o painel abre para baixo da barra de cima, em duas colunas (CSS) */
      painel.style.bottom = ''; painel.style.right = ''; painel.style.transformOrigin = '';
    } else {
      painel.style.bottom = (window.innerHeight - r.top + 10) + 'px';
      painel.style.right = dir + 'px';
      painel.style.transformOrigin = 'calc(100% - ' + Math.max(0, (w - dir) - (b.left + b.width / 2)) + 'px) 100%';
    }
    painel.classList.add('aberta'); veu.classList.add('aberta');
    btn.setAttribute('aria-expanded', 'true');
    /* o toque as vezes faz a pagina rolar (foco no botao ou barra do navegador);
       guarda o instante para o scroll nao fechar o menu logo depois de abrir */
    abertoEm = Date.now();
  }
  function fechar() {
    painel.classList.remove('aberta'); veu.classList.remove('aberta');
    btn.setAttribute('aria-expanded', 'false');
  }
  btn.addEventListener('click', function () { if (painel.classList.contains('aberta')) fechar(); else abrir(); });
  painel.addEventListener('click', function (e) { if (e.target.closest('a')) fechar(); });
  document.addEventListener('click', function (e) { if (!painel.contains(e.target) && !btn.contains(e.target)) fechar(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && painel.classList.contains('aberta')) { fechar(); btn.focus(); } });
  window.addEventListener('scroll', function () {
    if (Date.now() - abertoEm < 600) return;
    fechar();
  }, { passive: true });
  window.addEventListener('resize', fechar);
  /* marca no painel a pagina em que a pessoa esta */
  (function () {
    var aqui = (location.pathname.split('/').pop() || 'index.html');
    painel.querySelectorAll('a[href]').forEach(function (a) {
      var h = a.getAttribute('href').split('#')[0].split('/').pop();
      if (h && h === aqui) a.setAttribute('aria-current', 'page');
    });
    if (!painel.querySelector('a[aria-current="page"]')) {
      var secao = /^tema/.test(aqui) ? 'temas.html' : (/^guia-/.test(aqui) ? 'guias.html' : '');
      var linkSecao = secao && painel.querySelector('a[href="' + secao + '"]');
      if (linkSecao) linkSecao.setAttribute('aria-current', 'page');
    }
  })();
})();

/* ---- pilula do menu de baixo: desliza entre os itens e de uma pagina para outra ---- */
(function () {
  var barra = document.querySelector('.flutuante');
  if (!barra) return;
  var itens = barra.querySelectorAll('.item');
  if (!itens.length) return;
  var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var aqui = (location.pathname.split('/').pop() || 'index.html');
  if (aqui !== 'index.html' && !barra.querySelector('.item[aria-current]')) {
    barra.querySelectorAll('a.item').forEach(function (a) {
      var h = (a.getAttribute('href') || '').split('#')[0].split('/').pop();
      if (h && h === aqui) a.setAttribute('aria-current', 'true');
    });
  }
  var pilula = document.createElement('span');
  pilula.className = 'pilula'; pilula.setAttribute('aria-hidden', 'true');
  barra.insertBefore(pilula, barra.firstChild);
  var CH = 'ideiaslab-menu-anterior';
  function ativo() {
    return barra.querySelector('.item[aria-expanded="true"]') || barra.querySelector('.item[aria-current="true"]');
  }
  function por(el, anima) {
    if (!el) { barra.classList.remove('com-pilula'); return; }
    if (!anima) pilula.style.transition = 'none';
    pilula.style.width = el.offsetWidth + 'px';
    pilula.style.transform = 'translateX(' + el.offsetLeft + 'px)';
    barra.classList.add('com-pilula');
    if (!anima) { void pilula.offsetWidth; pilula.style.transition = ''; }
  }
  var atual = ativo(), anterior = null, antigo = null;
  try { anterior = sessionStorage.getItem(CH); } catch (e) {}
  if (anterior) itens.forEach(function (a) { if ((a.getAttribute('href') || '') === anterior) antigo = a; });
  if (antigo && antigo !== atual && !reduz) {
    por(antigo, false);
    requestAnimationFrame(function () { requestAnimationFrame(function () { por(atual, true); }); });
  } else {
    por(atual, false);
  }
  var agendado = false;
  function atualizar() {
    if (agendado) return; agendado = true;
    requestAnimationFrame(function () { agendado = false; por(ativo(), true); });
  }
  if (window.MutationObserver) itens.forEach(function (el) {
    new MutationObserver(atualizar).observe(el, { attributes: true, attributeFilter: ['aria-current', 'aria-expanded'] });
  });
  barra.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a.item');
    if (a) { try { sessionStorage.setItem(CH, a.getAttribute('href')); } catch (err) {} }
  });
  window.addEventListener('resize', function () { por(ativo(), false); });
  window.addEventListener('load', function () { por(ativo(), false); });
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
    if (window.Android && typeof window.Android.compartilhar === 'function') { window.Android.compartilhar(dados.title, dados.text, dados.url); return; }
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
    var d = { title: 'IdeiasLab', text: 'Conserte seu celular Android: guias passo a passo, dicas e soluções que funcionam sem internet.', url: location.origin + '/' };
    if (window.Android && typeof window.Android.compartilhar === 'function') { window.Android.compartilhar(d.title, d.text, d.url); return; }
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
  // No app do Android as paginas ja estao guardadas: o service worker atrapalha.
  if ('serviceWorker' in navigator && !/;\s*wv\)/.test(navigator.userAgent)) {
    navigator.serviceWorker.register('sw.js').then(function (reg) {
      if (!navigator.serviceWorker.controller || !reg.waiting) return;
      aviso('Versão nova pronta. Feche e abra o site para usar.');
    }).catch(function () {});
  }
})();

/* ---- Aviso de versão nova: aparece uma vez quando o site muda ---- */
(function () {
  var CH = 'ideiaslab-versao-vista', antes = null;
  try { antes = localStorage.getItem(CH); localStorage.setItem(CH, IDEIASLAB_VERSAO); } catch (e) {}
  if (!antes || antes === IDEIASLAB_VERSAO) return;
  function mostrar() {
    var caixa = document.createElement('div'), txt = document.createElement('span'), link = document.createElement('a'), fechar = document.createElement('button');
    caixa.className = 'aviso-versao'; caixa.setAttribute('role', 'status');
    txt.textContent = 'Site atualizado: ' + IDEIASLAB_VERSAO + '.';
    link.href = 'novidades.html'; link.textContent = 'Ver o que mudou';
    fechar.type = 'button'; fechar.textContent = 'Fechar'; fechar.setAttribute('aria-label', 'Fechar o aviso de versão nova');
    fechar.addEventListener('click', function () { caixa.remove(); });
    caixa.appendChild(txt); caixa.appendChild(link); caixa.appendChild(fechar);
    document.body.appendChild(caixa);
  }
  setTimeout(mostrar, 1200);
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
      var usados = {}, andar = document.createTreeWalker(li, NodeFilter.SHOW_TEXT, null), nos = [], n;
      while ((n = andar.nextNode())) nos.push(n);
      nos.forEach(function (no) {
        var texto = no.nodeValue, ult = 0, frag, m;
        re.lastIndex = 0;
        while ((m = re.exec(texto))) {
          var k = m[1].toLowerCase();
          if (usados[k]) continue;
          usados[k] = 1;
          if (!frag) frag = document.createDocumentFragment();
          frag.appendChild(document.createTextNode(texto.slice(ult, m.index)));
          var b = document.createElement('button'); b.type = 'button'; b.className = 'termo'; b.textContent = m[1]; b.dataset.k = k;
          frag.appendChild(b); ult = m.index + m[1].length;
        }
        if (frag) {
          frag.appendChild(document.createTextNode(texto.slice(ult)));
          no.parentNode.replaceChild(frag, no);
        }
      });
    });
    document.addEventListener('click', function (e) {
      var b = e.target.closest('.termo');
      if (!b) { if (!pop.contains(e.target)) fechar(); return; }
      var r = b.getBoundingClientRect(), w = Math.min(300, window.innerWidth - 24), abaixo = window.innerHeight - r.bottom > 220;
      pop.textContent = '';
      var h = document.createElement('b'), p = document.createElement('p'), a = document.createElement('a');
      h.textContent = b.textContent; p.textContent = T[b.dataset.k]; a.href = 'glossario.html#' + b.dataset.k; a.textContent = 'Ver no glossário';
      pop.appendChild(h); pop.appendChild(p); pop.appendChild(a);
      var G = {'adb': ['guia-adb.html', 'Guia do ADB'], 'bootloader': ['guia-root.html', 'Guia do root'], 'kernel': ['guia-root.html', 'Guia do root'], 'kernelsu': ['guia-root.html', 'Guia do root'], 'recovery': ['guia-root.html', 'Guia do root'], 'twrp': ['guia-root.html', 'Guia do root'], 'flash': ['guia-root.html', 'Guia do root'], 'rom': ['guia-root.html', 'Guia do root'], 'root': ['guia-root.html', 'Guia do root'], 'ota': ['guia-checklist-antes-de-mexer.html', 'Checklist antes de mexer'], 'knox': ['guia-checklist-antes-de-mexer.html', 'Checklist antes de mexer'], 'brick': ['guia-checklist-antes-de-mexer.html', 'Checklist antes de mexer']};
      var g = G[b.dataset.k];
      if (g) { var ag = document.createElement('a'); ag.href = g[0]; ag.textContent = g[1]; pop.appendChild(ag); }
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

/* ---- Botão de leitura na barra de cima (ao lado dos três pontinhos) ---- */
(function () {
  var barra = document.querySelector('.flutuante-topo'), menu = document.getElementById('menu-btn');
  if (!barra || !menu) return;
  var raiz = document.documentElement, CH = 'ideiaslab-leitura';
  var b = document.createElement('button');
  b.type = 'button'; b.id = 'ler';
  b.innerHTML = '<span aria-hidden="true">A</span>';
  b.setAttribute('aria-pressed', 'false');
  b.setAttribute('aria-label', 'Aumentar o texto para leitura');
  barra.insertBefore(b, menu);
  var nivel = 0;
  try { nivel = Number(localStorage.getItem(CH)) || 0; } catch (e) {}
  function pintar() {
    var rot = ['A', 'A+', 'A++'][nivel];
    b.firstChild.textContent = rot;
    b.setAttribute('aria-pressed', nivel ? 'true' : 'false');
    b.setAttribute('aria-label', nivel ? 'Texto maior. Toque para ' + (nivel === 1 ? 'aumentar mais' : 'voltar ao normal') : 'Aumentar o texto para leitura');
    if (nivel) raiz.setAttribute('data-leitura', String(nivel)); else raiz.removeAttribute('data-leitura');
  }
  b.addEventListener('click', function () {
    nivel = (nivel + 1) % 3;
    try { localStorage.setItem(CH, String(nivel)); } catch (e) {}
    pintar();
    if (window.ideiasAviso) window.ideiasAviso(nivel ? 'Texto em ' + ['', 'tamanho médio', 'tamanho grande'][nivel] + '. Toque de novo para mudar.' : 'Texto no tamanho normal.');
  });
  pintar();
})();

/* ---- Salvar dicas e guias no próprio aparelho ---- */
(function () {
  var CH = 'ideiaslab-salvos';
  function ler() {
    try { var l = JSON.parse(localStorage.getItem(CH) || '[]'); return Array.isArray(l) ? l : []; } catch (e) { return []; }
  }
  function gravar(l) { try { localStorage.setItem(CH, JSON.stringify(l)); } catch (e) {} }
  function chave(t) { return location.pathname.split('/').pop() + '#' + t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').slice(0, 60); }
  var ICO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>';
  function botao(card, titulo, texto, link) {
    var k = chave(titulo), lista = ler(), salvo = lista.some(function (x) { return x.k === k; });
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'salvar'; b.innerHTML = ICO;
    b.setAttribute('aria-pressed', salvo ? 'true' : 'false');
    b.setAttribute('aria-label', (salvo ? 'Remover dos salvos: ' : 'Salvar: ') + titulo);
    b.addEventListener('click', function (e) {
      e.preventDefault(); e.stopPropagation();
      var l = ler(), i = l.findIndex(function (x) { return x.k === k; });
      if (i > -1) { l.splice(i, 1); b.setAttribute('aria-pressed', 'false'); if (window.ideiasAviso) window.ideiasAviso('Removido das suas dicas.'); }
      else { l.unshift({ k: k, t: titulo, p: texto, u: link, d: new Date().toISOString().slice(0, 10) }); b.setAttribute('aria-pressed', 'true'); if (window.ideiasAviso) window.ideiasAviso('Salvo em Minhas dicas.'); }
      gravar(l.slice(0, 200));
    });
    card.appendChild(b);
  }
  document.querySelectorAll('#dicas .cartao, #dica-do-dia .cartao').forEach(function (c) {
    var h = c.querySelector('h3'), p = c.querySelector('p');
    if (!h) return;
    c.classList.add('com-salvar');
    botao(c, h.textContent.trim(), p ? p.textContent.trim() : '', location.pathname.split('/').pop() + '#dicas');
  });
  var guia = document.querySelector('main > article.guia');
  if (guia) {
    var h1 = document.querySelector('main h1'), resumo = document.querySelector('.hero p');
    if (h1) {
      var k = chave(h1.textContent), lista = ler(), salvo = lista.some(function (x) { return x.k === k; });
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'salvar-fim'; b.innerHTML = ICO + '<span>' + (salvo ? 'Salvo em Minhas dicas' : 'Salvar este guia') + '</span>';
      b.setAttribute('aria-pressed', salvo ? 'true' : 'false');
      b.addEventListener('click', function () {
        var l = ler(), i = l.findIndex(function (x) { return x.k === k; });
        if (i > -1) { l.splice(i, 1); b.querySelector('span').textContent = 'Salvar este guia'; b.setAttribute('aria-pressed', 'false'); if (window.ideiasAviso) window.ideiasAviso('Removido das suas dicas.'); }
        else { l.unshift({ k: k, t: h1.textContent.trim(), p: resumo ? resumo.textContent.trim() : '', u: location.pathname.split('/').pop(), d: new Date().toISOString().slice(0, 10) }); b.querySelector('span').textContent = 'Salvo em Minhas dicas'; b.setAttribute('aria-pressed', 'true'); if (window.ideiasAviso) window.ideiasAviso('Guia salvo em Minhas dicas.'); }
        gravar(l.slice(0, 200));
      });
      var fim = document.querySelector('.guia-fim');
      if (fim) fim.appendChild(b); else guia.appendChild(b);
    }
  }
  window.ideiasSalvos = { ler: ler, gravar: gravar };
})();

/* ---- Guias: barra de progresso e sumário dos passos ---- */
(function () {
  var guia = document.querySelector('main > article.guia'), corpo = guia && guia.querySelector('ol');
  if (!corpo) return;
  var passos = corpo.querySelectorAll('li');
  document.body.classList.add('tem-guia');
  var barra = document.createElement('div');
  barra.className = 'progresso-leitura'; barra.setAttribute('aria-hidden', 'true');
  document.body.appendChild(barra);
  function atualizar() {
    var r = guia.getBoundingClientRect(), h = r.height, janela = window.innerHeight;
    var visto = Math.min(Math.max(janela * 0.35 - r.top, 0), h);
    barra.style.transform = 'scaleX(' + (h ? (visto / h).toFixed(4) : 0) + ')';
  }
  window.addEventListener('scroll', atualizar, { passive: true });
  window.addEventListener('resize', atualizar);
  atualizar();
  if (passos.length < 3) return;
  var det = document.createElement('details'), sum = document.createElement('summary'), ol = document.createElement('ol');
  det.className = 'sumario'; sum.textContent = 'Ver os ' + passos.length + ' passos deste guia';
  passos.forEach(function (li, i) {
    if (!li.id) li.id = 'passo-' + (i + 1);
    var a = document.createElement('a'), texto = li.textContent.trim();
    a.href = '#' + li.id; a.textContent = texto.length > 72 ? texto.slice(0, 72).replace(/\s+\S*$/, '') + '…' : texto;
    var item = document.createElement('li'); item.appendChild(a); ol.appendChild(item);
  });
  det.appendChild(sum); det.appendChild(ol);
  if (window.matchMedia('(min-width: 1100px)').matches) det.open = true;
  guia.parentNode.insertBefore(det, guia);
})();

/* ====== aviso de cookies: guarda so a marca de "ja vi" ====== */
(function () {
  var CH = 'ideiaslab-cookies';
  try { if (localStorage.getItem(CH)) return; } catch (e) { return; }
  var cx = document.createElement('div');
  cx.className = 'aviso-cookies';
  cx.setAttribute('role', 'region');
  cx.setAttribute('aria-label', 'Aviso de cookies');
  cx.innerHTML = '<p>O site guarda no seu aparelho o tema e as dicas salvas. Se houver anúncio, o Google pode usar cookies. <a href="privacidade.html">Saiba mais</a>.</p>'
    + '<button type="button" class="botao">Entendi</button>';
  document.body.appendChild(cx);
  cx.querySelector('button').addEventListener('click', function () {
    try { localStorage.setItem(CH, '1'); } catch (e) {}
    cx.remove();
  });
})();

/* ====== marcar cada passo do guia como feito ====== */
(function () {
  var guia = document.querySelector('main > article.guia'), ol = guia && guia.querySelector('ol');
  if (!ol) return;
  var passos = ol.querySelectorAll(':scope > li');
  if (!passos.length) return;
  var CH = 'ideiaslab-passos-' + (location.pathname.split('/').pop() || 'index.html');
  function ler() { try { var l = JSON.parse(localStorage.getItem(CH) || '[]'); return Array.isArray(l) ? l : []; } catch (e) { return []; } }
  function gravar(l) { try { localStorage.setItem(CH, JSON.stringify(l)); } catch (e) {} }
  var feitos = ler();
  function pintar() {
    var n = 0;
    passos.forEach(function (li, i) {
      var ok = feitos.indexOf(i) > -1;
      if (ok) n++;
      li.classList.toggle('feito', ok);
      var b = li.querySelector('.passo-check');
      if (b) b.setAttribute('aria-pressed', ok ? 'true' : 'false');
    });
    var st = document.getElementById('passos-status');
    if (st) st.textContent = n + ' de ' + passos.length + ' passos feitos' + (n === passos.length ? '. Guia completo!' : '.');
  }
  passos.forEach(function (li, i) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'passo-check';
    b.setAttribute('aria-label', 'Marcar passo ' + (i + 1) + ' como feito');
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';
    b.addEventListener('click', function () {
      var k = feitos.indexOf(i);
      if (k > -1) feitos.splice(k, 1); else feitos.push(i);
      gravar(feitos); pintar();
    });
    li.appendChild(b);
  });
  var st = document.createElement('p');
  st.className = 'aviso'; st.id = 'passos-status'; st.setAttribute('role', 'status');
  var det = document.querySelector('.sumario');
  if (det && det.parentNode) det.parentNode.insertBefore(st, det.nextSibling); else ol.parentNode.insertBefore(st, ol);
  pintar();
})();

/* ====== voto "isto resolveu?" no fim de cada guia ====== */
(function () {
  var cx = document.querySelector('.guia-ajudou');
  if (!cx) return;
  var CH = 'ideiaslab-voto-' + (location.pathname.split('/').pop() || 'index.html');
  var voto = null; try { voto = localStorage.getItem(CH); } catch (e) {}
  var rot = cx.querySelector('span');
  if (!rot) return;
  function mostrar() {
    cx.querySelectorAll('button').forEach(function (x) { x.remove(); });
    if (voto === 'sim') { rot.textContent = 'Que bom! Compartilhe com quem precisa.'; return; }
    if (voto === 'nao') { rot.textContent = 'Veja os links de "Não resolveu?" abaixo ou use a busca.'; return; }
    rot.textContent = 'Isto resolveu o seu problema?';
    [['sim', 'Resolveu'], ['nao', 'Não resolveu']].forEach(function (p) {
      var bt = document.createElement('button'); bt.type = 'button'; bt.className = 'botao-sec'; bt.textContent = p[1];
      bt.addEventListener('click', function () {
        voto = p[0]; try { localStorage.setItem(CH, voto); } catch (e) {}
        mostrar();
        if (window.ideiasAviso) window.ideiasAviso('Obrigado pela resposta.');
      });
      cx.appendChild(bt);
    });
  }
  mostrar();
})();

/* ====== lembrete semanal da dica ====== */
(function () {
  var CH = 'ideiaslab-lembrete';
  var btn = document.getElementById('lembrete-btn'), estado = document.getElementById('lembrete-estado');
  if (!btn || !('Notification' in window)) return;
  function pintar() {
    if (Notification.permission === 'granted') {
      btn.hidden = true;
      if (estado) estado.textContent = 'Lembrete ligado neste aparelho.';
    } else if (Notification.permission === 'denied') {
      btn.hidden = true;
      if (estado) estado.textContent = 'O navegador bloqueou o aviso. Libere as notificações nas configurações do site.';
    }
  }
  btn.addEventListener('click', function () {
    Notification.requestPermission().then(function () {
      pintar();
      if (Notification.permission === 'granted' && window.ideiasAviso) window.ideiasAviso('Lembrete ligado.');
    });
  });
  pintar();
  if (Notification.permission !== 'granted') return;
  var ultimo = 0;
  try { ultimo = Number(localStorage.getItem(CH)) || 0; } catch (e) {}
  if (Date.now() - ultimo < 7 * 24 * 60 * 60 * 1000) return;
  try { localStorage.setItem(CH, String(Date.now())); } catch (e) {}
  var n = new Notification('Dica da semana do IdeiasLab', {
    body: 'Tem dica nova para aplicar hoje no seu celular.',
    icon: 'icon-192.png',
    tag: 'ideiaslab-semana'
  });
  n.onclick = function () { window.focus(); location.href = 'dica-da-semana.html'; };
})();

/* ---- Busca na barra de baixo: a barra vira caixa de pesquisa.
   Os resultados saem de busca.json, dados.json, index.html, glossario.html e guias.html.
   Cada pagina tem um bloco de vidro. Duas dicas da mesma pagina ficam no mesmo bloco,
   separadas por uma linha fina. ---- */
(function () {
  var barra = document.querySelector('.flutuante');
  var topo = document.querySelector('.flutuante-topo');
  var menuBtn = document.getElementById('menu-btn');
  if (!barra || !topo || !menuBtn) return;
  var tema = document.getElementById('tema');

  var ICO = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7.5"/><path d="M21 21l-4.3-4.3"/></svg>';

  var lupa = document.createElement('button');
  lupa.type = 'button'; lupa.id = 'lupa';
  lupa.setAttribute('aria-label', 'Buscar no site');
  lupa.setAttribute('aria-expanded', 'false');
  lupa.innerHTML = '<span class="anel" aria-hidden="true"></span>' + ICO;
  if (tema && tema.nextSibling) topo.insertBefore(lupa, tema.nextSibling);
  else topo.insertBefore(lupa, menuBtn);

  var campo = document.createElement('div');
  campo.className = 'campo';
  campo.innerHTML = ICO + '<input id="busca-barra" type="search" placeholder="O que você procura? Ex.: bateria" aria-label="Buscar no site" autocomplete="off"><button type="button" class="limpar" aria-label="Limpar busca">✕</button>';
  barra.appendChild(campo);
  var caixa = campo.querySelector('input'), limpar = campo.querySelector('.limpar');

  var veu = document.createElement('div');
  veu.className = 'busca-veu';
  document.body.appendChild(veu);

  var achados = document.createElement('div');
  achados.className = 'achados'; achados.id = 'achados';
  achados.setAttribute('aria-live', 'polite');
  document.body.appendChild(achados);

  /* caixa com os icones das outras paginas, no topo dos resultados */
  var atalhos = document.createElement('nav');
  atalhos.className = 'atalhos';
  atalhos.setAttribute('aria-label', 'Ir para outra pagina');
  [
    ['guias.html', 'Guias', '#ffd84a', '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H19v20H6.5A2.5 2.5 0 0 1 4 19.5v-15z"/><path d="M8 7h7M8 11h5"/>'],
    ['temas.html', 'Temas', '#5aa9ff', '<path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 13l9 5 9-5"/>'],
    ['ferramentas.html', 'Ferramentas', '#2fbf71', '<path d="M4 7h9M18 7h2M4 17h3M12 17h8"/><circle cx="15.5" cy="7" r="2.2"/><circle cx="9.5" cy="17" r="2.2"/>'],
    ['glossario.html', 'Glossário', '#a98bff', '<path d="M5 19l5.5-14L16 19"/><path d="M7.3 14h6.4"/>'],
    ['quiz.html', 'Quiz', '#ff9f45', '<circle cx="12" cy="12" r="9"/><path d="M9.6 9.3a2.5 2.5 0 1 1 3.7 2.2c-.8.5-1.3 1-1.3 2"/><path d="M12 17h.01"/>']
  ].forEach(function (p) {
    var a = document.createElement('a');
    a.href = p[0];
    a.style.setProperty('--ton', p[2]);
    var ico = document.createElement('span');
    ico.className = 'ico';
    ico.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + p[3] + '</svg>';
    var nome = document.createElement('b');
    nome.textContent = p[1];
    a.appendChild(ico); a.appendChild(nome);
    atalhos.appendChild(a);
  });
  achados.appendChild(atalhos);

  /* ---- historico e previas ficam lado a lado, num so bloco ---- */
  var meio = document.createElement('div');
  meio.className = 'meio';

  /* ---- historico de pesquisas: fica guardado neste aparelho ---- */
  var HIST = 'ideiaslab-buscas';
  var hist = document.createElement('section');
  hist.className = 'bhist';
  hist.setAttribute('aria-label', 'Histórico de pesquisas');
  var histTopo = document.createElement('div');
  histTopo.className = 'bhist-topo';
  var histNome = document.createElement('span');
  histNome.className = 'bhist-nome'; histNome.textContent = 'Histórico de pesquisas';
  var histLimpar = document.createElement('button');
  histLimpar.type = 'button'; histLimpar.className = 'bhist-limpar'; histLimpar.textContent = 'Limpar';
  histTopo.appendChild(histNome); histTopo.appendChild(histLimpar);
  var histChips = document.createElement('div');
  histChips.className = 'bhist-chips';
  hist.appendChild(histTopo); hist.appendChild(histChips);
  meio.appendChild(hist);

  function lerBuscas() {
    try { var l = JSON.parse(localStorage.getItem(HIST) || '[]'); return Array.isArray(l) ? l : []; } catch (e) { return []; }
  }
  function pintarHistorico() {
    var l = lerBuscas();
    histChips.textContent = '';
    histLimpar.hidden = !l.length;
    if (!l.length) {
      var v = document.createElement('p');
      v.className = 'bhist-nada'; v.textContent = 'As buscas que você fizer aparecem aqui.';
      histChips.appendChild(v);
      return;
    }
    l.forEach(function (t) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'bchip'; b.textContent = t;
      b.addEventListener('click', function () {
        caixa.value = t; guardarBusca(t); pintar(); caixa.focus();
      });
      histChips.appendChild(b);
    });
  }
  function guardarBusca(t) {
    t = (t || '').replace(/\s+/g, ' ').trim();
    if (t.length < 2) return;
    var l = lerBuscas().filter(function (x) { return String(x).toLowerCase() !== t.toLowerCase(); });
    l.unshift(t);
    try { localStorage.setItem(HIST, JSON.stringify(l.slice(0, 6))); } catch (e) {}
    pintarHistorico();
  }
  histLimpar.addEventListener('click', function () {
    try { localStorage.removeItem(HIST); } catch (e) {}
    pintarHistorico();
  });
  pintarHistorico();

  /* ---- 5 previas em estilo story, com 5 pontos de navegacao ---- */
  var PREVIAS = [
    ['tema-bateria.html', 'Bateria e energia', 'O que estica a bateria e o que atrapalha o carregamento.', 'previa-bateria.jpg'],
    ['tema-espaco.html', 'Espaço e velocidade', 'Como liberar espaço e deixar o celular mais leve.', 'previa-espaco.jpg'],
    ['tema-camera-tela.html', 'Câmera e tela', 'Câmera embaçada, tela preta e o celular como webcam.', 'previa-camera.jpg'],
    ['tema-seguranca.html', 'Segurança e backup', 'Como guardar seus dados e proteger suas contas.', 'previa-seguranca.jpg'],
    ['tema-sistema.html', 'Sistema e manutenção', 'Opções escondidas, ADB, checklist e root.', 'previa-sistema.jpg']
  ];
  var previa = document.createElement('section');
  previa.className = 'previa';
  previa.setAttribute('aria-label', 'Assuntos interessantes do site');
  var previaNome = document.createElement('p');
  previaNome.className = 'previa-nome'; previaNome.textContent = 'Assuntos interessantes';
  var trilho = document.createElement('div');
  trilho.className = 'previa-trilho'; trilho.tabIndex = 0;
  var pontos = document.createElement('div');
  pontos.className = 'previa-pontos';
  PREVIAS.forEach(function (p, i) {
    var a = document.createElement('a');
    a.className = 'story' + (i ? '' : ' vendo'); a.href = p[0];
    var img = document.createElement('img');
    img.src = 'img/' + p[3]; img.alt = ''; img.loading = 'lazy'; img.decoding = 'async';
    var b = document.createElement('b'); b.textContent = p[1];
    var s = document.createElement('small'); s.textContent = p[2];
    var txt = document.createElement('span');
    txt.className = 'story-txt';
    txt.appendChild(b); txt.appendChild(s);
    a.appendChild(img); a.appendChild(txt);
    trilho.appendChild(a);
    var d = document.createElement('button');
    d.type = 'button'; d.className = 'ponto' + (i ? '' : ' on');
    d.setAttribute('aria-label', 'Assunto ' + (i + 1) + ' de ' + PREVIAS.length + ': ' + p[1]);
    d.addEventListener('click', function () {
      var passo = trilho.clientWidth + 8;
      trilho.scrollTo({ left: i * passo, behavior: reduz ? 'auto' : 'smooth' });
    });
    pontos.appendChild(d);
  });
  previa.appendChild(previaNome);
  previa.appendChild(trilho);
  previa.appendChild(pontos);
  meio.appendChild(previa);
  achados.appendChild(meio);

  var esperaPonto = 0;
  function pontoAtual() {
    var passo = trilho.clientWidth + 8;
    var i = Math.max(0, Math.min(PREVIAS.length - 1, Math.round(trilho.scrollLeft / (passo || 1))));
    Array.prototype.forEach.call(pontos.children, function (d, k) { d.classList.toggle('on', k === i); });
    Array.prototype.forEach.call(trilho.children, function (c, k) {
      c.classList.toggle('vendo', k === i);
      if (k === i && !reduz) {
        c.classList.remove('entra'); void c.offsetWidth; c.classList.add('entra');
      }
    });
  }
  trilho.addEventListener('scroll', function () {
    clearTimeout(esperaPonto); esperaPonto = setTimeout(pontoAtual, 90);
  }, { passive: true });

  var lista = document.createElement('div');
  lista.className = 'lista';
  lista.setAttribute('role', 'list');
  achados.appendChild(lista);

  function limparLista() {
    lista.textContent = '';
  }

  /* marca de que lado a lista está cortada, para o esbatimento aparecer só aí */
  function cortes() {
    lista.style.setProperty('--corte-cima', lista.scrollTop > 4 ? '32px' : '0px');
    lista.style.setProperty('--corte-baixo', lista.scrollTop + lista.clientHeight < lista.scrollHeight - 4 ? '56px' : '0px');
  }
  lista.addEventListener('scroll', cortes, { passive: true });

  var D = [], pronto = false, carregando = false;
  var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var estado = { aberto: false }, larguraFechada = 0;

  function n(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[-–—]/g, ' ').replace(/\s+/g, ' ').trim(); }
  var SIN = [['som', 'audio', 'alto-falante', 'volume'], ['lento', 'lentidao', 'travando', 'trava'], ['tela', 'display', 'ecra'], ['bateria', 'carga', 'carregador', 'carregar'], ['espaco', 'armazenamento', 'memoria', 'cheio'], ['internet', 'wifi', 'dados', 'rede', 'sinal'], ['foto', 'camera', 'imagem'], ['senha', 'pin', 'puk', 'bloqueio'], ['chip', 'sim', 'operadora'], ['backup', 'copia', 'nuvem', 'salvar']];
  function sinonimos(termos) {
    var extra = [];
    termos.forEach(function (t) {
      SIN.forEach(function (g) {
        if (g.indexOf(t) > -1) g.forEach(function (x) { if (termos.indexOf(x) < 0 && extra.indexOf(x) < 0) extra.push(x); });
      });
    });
    return extra;
  }
  function curto(s, m) { return s.length > m ? s.slice(0, m).replace(/\s+\S*$/, '') + '…' : s; }

  function trecho(s, termos, m) {
    if (s.length <= m) return s;
    var base = n(s), pos = -1, i;
    for (i = 0; i < termos.length && pos < 0; i++) pos = base.indexOf(termos[i]);
    if (pos < 0) return curto(s, m);
    var ini = Math.max(0, pos - Math.floor(m / 3));
    if (ini > 0) { var esp = s.indexOf(' ', ini); if (esp > -1 && esp < pos) ini = esp + 1; }
    var fim = Math.min(s.length, ini + m);
    if (fim < s.length) { var e2 = s.lastIndexOf(' ', fim); if (e2 > pos) fim = e2; }
    return (ini > 0 ? '…' : '') + s.slice(ini, fim).trim() + (fim < s.length ? '…' : '');
  }

  function marcar(texto, termos) {
    var base = texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), mapa = [], i, k;
    for (i = 0; i < texto.length; i++) {
      var c = texto[i].normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
      for (k = 0; k < c.length; k++) { mapa.push(i); }
    }
    var frag = document.createDocumentFragment(), ult = 0, achadosLista = [];
    termos.forEach(function (t) {
      var de = 0, p;
      while ((p = base.indexOf(t, de)) > -1) { achadosLista.push([mapa[p], mapa[p + t.length - 1] + 1]); de = p + t.length; }
    });
    achadosLista.sort(function (a, b) { return a[0] - b[0]; });
    achadosLista.forEach(function (r) {
      if (r[0] < ult) return;
      if (r[0] > ult) frag.appendChild(document.createTextNode(texto.slice(ult, r[0])));
      var m = document.createElement('mark');
      m.textContent = texto.slice(r[0], r[1]);
      frag.appendChild(m);
      ult = r[1];
    });
    if (ult < texto.length) frag.appendChild(document.createTextNode(texto.slice(ult)));
    return frag;
  }

  function ler(url, f) {
    return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
      .then(function (t) { f(new DOMParser().parseFromString(t, 'text/html')); }).catch(function () {});
  }

  function criar() {
    if (pronto || carregando) return;
    carregando = true;
    function add(g, t, p, u) { if (t) D.push({ g: g, t: t.trim(), p: (p || '').trim(), u: u }); }
    Promise.all([
      ler('index.html', function (d) {
        d.querySelectorAll('#dicas .cartao').forEach(function (c) {
          var h = c.querySelector('h3'), p = c.querySelector('p');
          add('Dica', h && h.textContent, p && p.textContent, 'index.html#dicas');
        });
        d.querySelectorAll('#curiosidades .cartao').forEach(function (c) {
          var p = c.querySelector('p');
          add('Curiosidade', p && p.textContent, '', 'index.html#curiosidades');
        });
      }),
      ler('glossario.html', function (d) {
        d.querySelectorAll('#lista .cartao').forEach(function (c) {
          var h = c.querySelector('h3'), p = c.querySelector('p'), id = (c.id || '');
          add('Glossário', h && h.textContent, p && p.textContent, 'glossario.html' + (id ? '#' + id : ''));
        });
      }),
      ler('guias.html', function (d) {
        d.querySelectorAll('main a.cartao').forEach(function (a) {
          var h = a.querySelector('h3'), p = a.querySelector('p'), titulo = h ? h.cloneNode(true) : null;
          if (titulo) titulo.querySelectorAll('.nivel, .data').forEach(function (x) { x.remove(); });
          add('Guia', titulo && titulo.textContent, p && p.textContent, a.getAttribute('href'));
        });
      })
    ]).then(function () {
      return fetch('busca.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (j) {
          D.forEach(function (d) {
            var chave = (d.u || '').split('#')[0];
            if (d.g === 'Guia' && j[chave]) d.p = (d.p ? d.p + ' ' : '') + j[chave];
          });
        }).catch(function () {});
    }).then(function () {
      return fetch('dados.json').then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (j) {
          (j.paginas || []).forEach(function (x) { add(x.tipo || 'Página', x.titulo, x.texto, x.link); });
        }).catch(function () {});
    }).then(function () {
      pronto = true;
      if (estado.aberto) pintar();
    });
  }

  function vazio(texto, sugestoes) {
    var v = document.createElement('div');
    v.className = 'vazio';
    var p = document.createElement('p');
    p.appendChild(texto);
    v.appendChild(p);
    if (sugestoes) {
      var cx = document.createElement('div');
      cx.className = 'sugs';
      ['bateria', 'wifi', 'lento', 'tela'].forEach(function (t) {
        var b = document.createElement('button');
        b.type = 'button'; b.textContent = t;
        b.addEventListener('click', function () { caixa.value = t; pintar(); caixa.focus(); });
        cx.appendChild(b);
      });
      v.appendChild(cx);
    }
    lista.appendChild(v);
  }

  function pintar() {
    var bruto = caixa.value.trim();
    limpar.classList.toggle('on', bruto.length > 0);
    if (bruto.length < 2) {
      limparLista();
      achados.classList.remove('com-busca');
      if (estado.aberto) achados.classList.add('aberto');
      return;
    }
    achados.classList.add('com-busca');
    var termos = n(bruto).split(/\s+/).filter(Boolean);
    limparLista();
    if (!pronto) {
      var carregandoTxt = document.createElement('span');
      carregandoTxt.textContent = 'Procurando no site…';
      vazio(carregandoTxt, false);
      achados.classList.add('aberto');
      return;
    }
    var ach = D.filter(function (d) {
      var alvo = n(d.t + ' ' + d.p + ' ' + d.g);
      return termos.every(function (x) { return alvo.indexOf(x) > -1; });
    });
    if (!ach.length) {
      var extras = sinonimos(termos);
      if (extras.length) {
        var outros = termos.concat(extras);
        ach = D.filter(function (d) {
          var alvo = n(d.t + ' ' + d.p + ' ' + d.g);
          return outros.some(function (x) { return alvo.indexOf(x) > -1; });
        });
      }
    }
    if (!ach.length) {
      var p = document.createElement('span');
      p.appendChild(document.createTextNode('Nada com '));
      var b = document.createElement('b');
      b.textContent = '«' + bruto + '»';
      p.appendChild(b);
      p.appendChild(document.createTextNode('. Tente:'));
      vazio(p, true);
    } else {
      var grupos = [], mapa = {};
      ach.slice(0, 16).forEach(function (d) {
        var chave = (d.u || '').split('#')[0];
        if (!mapa[chave]) { mapa[chave] = []; grupos.push(mapa[chave]); }
        mapa[chave].push(d);
      });
      grupos.slice(0, 7).forEach(function (grupo, i) {
        var bloco = document.createElement('div');
        bloco.className = 'achado';
        bloco.setAttribute('role', 'listitem');
        bloco.style.setProperty('--d', (reduz ? 0 : i * 70) + 'ms');
        grupo.forEach(function (d) {
          var a = document.createElement('a');
          a.className = 'linha'; a.href = d.u;
          var tag = document.createElement('span');
          tag.className = 'tag'; tag.setAttribute('data-t', d.g);
          tag.appendChild(document.createElement('i'));
          tag.appendChild(document.createTextNode(d.g));
          var titulo = document.createElement('b');
          titulo.appendChild(marcar(d.t, termos));
          var resumo = document.createElement('small');
          resumo.appendChild(marcar(trecho(d.p, termos, 90), termos));
          var seta = document.createElement('span');
          seta.className = 'seta'; seta.setAttribute('aria-hidden', 'true'); seta.textContent = '→';
          a.appendChild(tag); a.appendChild(titulo); a.appendChild(resumo); a.appendChild(seta);
          bloco.appendChild(a);
        });
        lista.appendChild(bloco);
      });
      if (ach.length > 1) {
        var mais = document.createElement('a');
        mais.className = 'mais';
        mais.href = 'buscar.html?q=' + encodeURIComponent(bruto);
        mais.textContent = 'Ver todos os resultados →';
        lista.appendChild(mais);
      }
    }
    achados.classList.add('aberto');
    cortes();
  }

  function fecharPainel() {
    var painel = document.getElementById('menu-baixo-painel');
    var vb = document.getElementById('menu-veu');
    var btn = document.getElementById('menu-baixo');
    var caixaTopo = document.getElementById('menu-caixa');
    var vTopo = document.getElementById('menu-veu-topo');
    if (painel && painel.classList.contains('aberta')) {
      painel.classList.remove('aberta');
      if (vb) vb.classList.remove('aberta');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    }
    if (caixaTopo && caixaTopo.classList.contains('aberta')) {
      caixaTopo.classList.remove('aberta');
      if (vTopo) vTopo.classList.remove('aberta');
    }
  }

  /* com o logo no canto, ele vira o nome da caixa de icones */
  var logo = document.querySelector('header .logo'), textoLogo = null;
  function logoVeja() {
    if (!logo) return;
    if (estado.aberto && document.documentElement.classList.contains('logo-canto')) {
      if (textoLogo === null) { textoLogo = logo.innerHTML; logo.textContent = 'VEJA TAMBÉM'; logo.classList.add('virou'); }
    } else if (textoLogo !== null) {
      logo.innerHTML = textoLogo; textoLogo = null; logo.classList.remove('virou');
    }
  }
  window.addEventListener('scroll', logoVeja, { passive: true });

  function abrir() {
    if (estado.aberto) return;
    fecharPainel();
    estado.aberto = true;
    document.documentElement.classList.add('buscando');
    criar();
    logoVeja();
    pintarHistorico();
    achados.classList.add('aberto');
    larguraFechada = Math.ceil(barra.getBoundingClientRect().width);
    barra.style.width = larguraFechada + 'px';
    void barra.offsetWidth;
    barra.classList.add('busca-aberta');
    barra.style.width = Math.min(520, window.innerWidth - 20) + 'px';
    lupa.setAttribute('aria-expanded', 'true');
    veu.classList.add('aberto');
    if (!reduz) {
      lupa.classList.add('bateu');
      setTimeout(function () { lupa.classList.remove('bateu'); }, 420);
    }
    setTimeout(function () { caixa.focus(); if (caixa.value) caixa.select(); pintar(); }, reduz ? 0 : 300);
  }

  function fechar() {
    if (!estado.aberto) return;
    guardarBusca(caixa.value);
    estado.aberto = false;
    document.documentElement.classList.remove('buscando');
    logoVeja();
    lupa.setAttribute('aria-expanded', 'false');
    barra.classList.remove('busca-aberta');
    if (larguraFechada) barra.style.width = larguraFechada + 'px';
    veu.classList.remove('aberto');
    achados.classList.remove('aberto');
    setTimeout(function () { limparLista(); barra.style.width = ''; }, 420);
  }

  lupa.addEventListener('click', function () { if (estado.aberto) fechar(); else abrir(); });
  veu.addEventListener('click', fechar);
  caixa.addEventListener('input', pintar);
  caixa.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { e.preventDefault(); fechar(); }
    if (e.key === 'Enter') {
      guardarBusca(caixa.value);
      /* no telemovel, esconde o teclado quando o usuario toca em Ok/Enter */
      if (window.matchMedia && window.matchMedia('(pointer: coarse)').matches) setTimeout(function () { caixa.blur(); }, 0);
    }
  });
  lista.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a') : null;
    if (a) guardarBusca(caixa.value);
  });
  limpar.addEventListener('click', function () { caixa.value = ''; pintar(); caixa.focus(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && estado.aberto) fechar();
    if (e.key === '/' && !estado.aberto && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
      e.preventDefault(); abrir();
    }
  });
})();

/* ---- parallax: a arte do hero da home desliza mais devagar que a pagina ---- */
(function () {
  var hero = document.querySelector('.hero-centro');
  if (!hero || !window.requestAnimationFrame) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var arte = hero.querySelector('.hero-arte-fundo');
  if (!arte) return;
  var pedido = false;
  function pintar() {
    pedido = false;
    var limite = Math.max(hero.offsetHeight || 1, 1);
    var p = Math.max(0, Math.min(1, window.scrollY / limite));
    arte.style.setProperty('--py', (p * 70).toFixed(1) + 'px');
  }
  function pedir() { if (!pedido) { pedido = true; window.requestAnimationFrame(pintar); } }
  window.addEventListener('scroll', pedir, { passive: true });
  window.addEventListener('resize', pedir, { passive: true });
  pintar();
})();
