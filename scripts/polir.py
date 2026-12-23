#!/usr/bin/env python3
"""Cria a página de preço e a de privacidade, o aviso de cookies, o lembrete
semanal e os ajustes de velocidade.

Rode com: python3 scripts/polir.py
Depois:   python3 scripts/gerar.py
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib_pagina as L  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent


# ---------- página de preço ----------
FAIXAS = [
    ('Até R$ 1.000', 'O básico que funciona',
     ['4 GB de memória. Menos que isso trava com dois apps abertos.',
      '64 GB ou 128 GB de armazenamento. 64 GB enche em poucos meses.',
      'Bateria de 5.000 mAh. É o que segura o dia inteiro.',
      'Uma ou duas atualizações do sistema. Confirme o prazo antes de comprar.'],
     'Serve para WhatsApp, chamada, banco e foto do dia a dia. Não espere jogo pesado nem câmera boa à noite.'),
    ('R$ 1.000 a R$ 1.800', 'O ponto de equilíbrio',
     ['6 GB ou 8 GB de memória.',
      '128 GB ou 256 GB de armazenamento.',
      'Tela OLED e leitor na tela em muitos modelos.',
      'Três ou quatro anos de atualização.'],
     'É a faixa que resolve melhor para a maioria. O ganho maior é a câmera e a duração da bateria.'),
    ('R$ 1.800 a R$ 3.000', 'Sem susto por alguns anos',
     ['8 GB de memória.',
      '256 GB de armazenamento.',
      'Câmera com estabilização óptica. Foto noturna melhora muito.',
      'Quatro anos de atualização e 5G.'],
     'Aqui entram aparelhos que duram de quatro a cinco anos com folga. Vale mais que trocar de celular todo ano.'),
    ('Acima de R$ 3.000', 'Topo de linha',
     ['12 GB de memória ou mais.',
      '256 GB a 512 GB de armazenamento.',
      'Zoom óptico, gravação em 4K e proteção contra água.',
      'Cinco anos ou mais de atualização.'],
     'O ganho sobre a faixa anterior é câmera, tela e acabamento. Para uso comum, não compensa o preço.'),
]


def preco():
    secoes = []
    cartoes = []
    for faixa, rotulo, itens, texto in FAIXAS:
        cartoes.append(
            '      <article class="cartao faixa-preco"><span class="data">%s</span><h3>%s</h3>'
            '<ul>%s</ul><p>%s</p></article>'
            % (L.esc(faixa), L.esc(rotulo),
               ''.join('<li>%s</li>' % L.esc(x) for x in itens), L.esc(texto)))
    secoes.append(('Quanto dá para esperar em cada faixa', '<div class="faixas">\n%s\n</div>' % '\n'.join(cartoes)))
    secoes.append((
        'Confira em qualquer preço',
        '      <div class="cartao"><ul>'
        '<li><b>Atualização do sistema:</b> pergunte quantos anos o aparelho recebe. Sem isso, ele fica sem correção de segurança.</li>'
        '<li><b>Memória:</b> em 2026, 4 GB é o mínimo para Android. Com 6 GB ou 8 GB, o celular dura mais.</li>'
        '<li><b>Armazenamento:</b> 128 GB é o mínimo. Foto e vídeo ocupam muito, e app não pode ir para o cartão.</li>'
        '<li><b>Bateria:</b> 5.000 mAh é o comum. Bateria menor pede carregador no meio do dia.</li>'
        '<li><b>Nota fiscal e garantia:</b> 12 meses é o mínimo legal no Brasil. Guarde a nota.</li>'
        '</ul></div>'))
    secoes.append((
        'Antes de pagar',
        '      <p>Veja o aparelho ligado, com o seu chip, e faça uma chamada. Teste a câmera, o som e o carregador. '
        'Na loja online, confira se o vendedor é oficial e leia a política de troca.</p>'
        '      <div class="guia-fim">'
        '<a class="botao" href="comprar-usado.html">Comprar celular usado</a>'
        '<a class="botao-sec" href="celular-novo.html">O que fazer no aparelho novo</a>'
        '<a class="botao-sec" href="guias.html">Ver todos os guias</a>'
        '</div>'))
    L.montar_pagina(
        'comprar-celular-por-preco.html',
        'Celular por faixa de preço: o que esperar',
        'O que muda em cada faixa de preço, do celular de entrada ao topo de linha, e o que conferir antes de pagar.',
        secoes)


# ---------- página de privacidade ----------
def privacidade():
    secoes = [
        ('Quem cuida do site',
         '      <p>O IdeiasLab é um site pessoal de Lincoln Bryan. O endereço é ideiaslab.github.io e o contato está no fim desta página.</p>'),
        ('O que o site guarda',
         '      <div class="cartao"><ul>'
         '<li><b>Tema claro ou escuro:</b> fica no seu aparelho, no armazenamento local do navegador.</li>'
         '<li><b>Dicas salvas e progresso da trilha:</b> também ficam no seu aparelho. Não vão para nenhum servidor.</li>'
         '<li><b>Mensagem de feedback:</b> se você enviar pelo formulário, o nome (opcional) e o texto vão para o banco de dados do site e aparecem na página de feedbacks.</li>'
         '</ul></div>'),
        ('Cookies e anúncios',
         '      <p>O site não usa cookie próprio de rastreamento. O aviso de cookies guarda só uma marca de “já vi este aviso” no seu aparelho.</p>'
         '      <p>Se o site passar a mostrar anúncios do Google, o Google e os parceiros dele podem usar cookies para escolher o anúncio. '
         'Você pode desligar a personalização em <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">adssettings.google.com</a>.</p>'),
        ('Links para outros sites',
         '      <p>Alguns links levam para WhatsApp, Instagram ou sites de terceiros. Cada site tem a sua própria política. O IdeiasLab não controla esses sites.</p>'),
        ('Seus direitos',
         '      <p>A lei brasileira de proteção de dados (LGPD) garante que você peça para ver, corrigir ou apagar os seus dados. '
         'Para apagar uma mensagem de feedback, peça pelo contato abaixo com o texto que enviou.</p>'),
        ('Contato',
         '      <p>WhatsApp: <a href="https://wa.me/5588992764464" target="_blank" rel="noopener noreferrer">+55 88 99276-4464</a>. '
         'Instagram: <a href="https://www.instagram.com/1_bryan_14/" target="_blank" rel="noopener noreferrer">@1_bryan_14</a>.</p>'
         '      <p class="aviso">Última atualização: dezembro de 2026.</p>'),
    ]
    L.montar_pagina(
        'privacidade.html',
        'Privacidade e cookies',
        'Como o IdeiasLab trata seus dados: feedback, armazenamento no seu aparelho, cookies, anúncios e seus direitos.',
        secoes)


# ---------- ligações nas páginas de compra ----------
def links_compra():
    bloco = ('    <section>\n'
             '      <h2>Quanto gastar</h2>\n'
             '      <p>Veja o que dá para esperar em cada faixa de preço antes de escolher o modelo.</p>\n'
             '      <a class="cartao resultado guia-lista" href="comprar-celular-por-preco.html"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h18l-2 7H5z"/><path d="M7 14v6a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1v-6"/><path d="M8 3l1 4M16 3l-1 4"/></svg></span><span class="data">Antes de comprar</span><h3>Celular por faixa de preço</h3><p>Do celular de entrada ao topo de linha: o que muda e o que conferir.</p><span class="ler">Ver as faixas →</span></a>\n'
             '    </section>\n')
    for nome in ('celular-novo.html', 'comprar-usado.html'):
        arq = RAIZ / nome
        t = arq.read_text(encoding='utf-8')
        if 'comprar-celular-por-preco.html' in t.split('<main')[1].split('</main>')[0]:
            print(nome, ': link ja existe')
            continue
        t = t.replace('    <a class="voltar" href="index.html">← Voltar ao início</a>',
                      bloco + '    <a class="voltar" href="index.html">← Voltar ao início</a>', 1)
        arq.write_text(t, encoding='utf-8')
        print(nome, ': secao Quanto gastar')


# ---------- aviso de cookies ----------
COOKIES_JS = r"""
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
"""

LEMBRETE_JS = r"""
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
"""

COOKIES_CSS = """
/* ====== aviso de cookies e lembrete semanal ====== */
.aviso-cookies { position: fixed; left: 12px; right: 12px; bottom: 78px; z-index: 40; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; padding: 14px 16px; border-radius: 18px; border: 1px solid var(--linha); background: var(--cartao); box-shadow: var(--sombra-cartao); }
.aviso-cookies p { flex: 1 1 220px; margin: 0; font-size: .86rem; color: var(--suave); }
.aviso-cookies .botao { padding: 8px 18px; font-size: .86rem; }
.lembrete-semana { display: grid; gap: 8px; justify-items: start; margin: 0 0 18px; padding: 16px 18px; border-radius: 18px; border: 1px solid var(--linha); background: var(--cartao); box-shadow: var(--sombra-cartao); }
.lembrete-semana p { margin: 0; color: var(--suave); font-size: .9rem; }
.lembrete-semana small { color: var(--suave); }
.faixas { display: grid; gap: 12px; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); }
.faixa-preco { display: grid; gap: 8px; align-content: start; }
.faixa-preco h3 { margin: 0; }
.faixa-preco ul { margin: 0; padding-left: 18px; display: grid; gap: 4px; font-size: .92rem; }
.faixa-preco p { margin: 0; color: var(--suave); font-size: .88rem; }
@media (max-width: 420px) { .aviso-cookies { bottom: 96px; } }
"""


def lembrete_html():
    arq = RAIZ / 'dica-da-semana.html'
    t = arq.read_text(encoding='utf-8')
    if 'id="lembrete-btn"' in t:
        print('lembrete ja existe')
        return
    bloco = ('      <div class="lembrete-semana">\n'
             '        <b>Receba o lembrete no navegador</b>\n'
             '        <p>Um aviso por semana, quando a dica nova entrar. Nada de mensagem todo dia.</p>\n'
             '        <button type="button" class="botao" id="lembrete-btn">Ativar lembrete</button>\n'
             '        <small id="lembrete-estado">Funciona no celular e no computador. Você pode desligar quando quiser.</small>\n'
             '      </div>\n')
    t = t.replace('      <p class="aviso">Uma dica por semana, sempre curta. A mais nova fica no topo.</p>',
                  '      <p class="aviso">Uma dica por semana, sempre curta. A mais nova fica no topo.</p>\n' + bloco, 1)
    arq.write_text(t, encoding='utf-8')
    print('dica-da-semana: card do lembrete')


def js_css():
    arq = RAIZ / 'site.js'
    t = arq.read_text(encoding='utf-8')
    if 'aviso de cookies' not in t:
        t = t.rstrip('\n') + '\n' + COOKIES_JS + LEMBRETE_JS
        arq.write_text(t, encoding='utf-8')
        print('site.js: cookies e lembrete')
    arq = RAIZ / 'estilo.css'
    t = arq.read_text(encoding='utf-8')
    if 'aviso-cookies' not in t:
        arq.write_text(t.rstrip('\n') + '\n' + COOKIES_CSS, encoding='utf-8')
        print('estilo.css: cookies e faixas')


# ---------- velocidade ----------
def velocidade():
    busca = "var b = document.getElementById('busca'), c = document.querySelectorAll('#lista .cartao'), v = document.getElementById('vazio');"
    trilha = re.compile(r"\n?<script>\n\(function \(\) \{\n  var CH = 'ideiaslab-trilha'.*?\n\}\)\(\);\n</script>", re.S)
    n_pre = n_busca = n_trilha = 0
    for p in sorted(RAIZ.glob('*.html')):
        t = p.read_text(encoding='utf-8')
        novo = t
        if '<link rel="preload" href="estilo.min.css"' not in novo:
            novo = novo.replace('<link rel="stylesheet" href="estilo.min.css">',
                                '<link rel="preload" href="estilo.min.css" as="style">\n<link rel="stylesheet" href="estilo.min.css">', 1)
            n_pre += 1
        if busca in novo and 'if (!b) return;' not in novo:
            novo = novo.replace(busca, busca + '\n    if (!b) return;', 1)
            n_busca += 1
        if 'class="passo-trilha' not in novo:
            antes = len(novo)
            novo = trilha.sub('', novo)
            if len(novo) != antes:
                n_trilha += 1
        if novo != t:
            p.write_text(novo, encoding='utf-8')
    print('preload css:', n_pre, '| guarda da busca:', n_busca, '| scripts de trilha removidos:', n_trilha)


if __name__ == '__main__':
    preco()
    privacidade()
    links_compra()
    lembrete_html()
    js_css()
    velocidade()
