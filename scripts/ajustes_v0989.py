"""Ajustes da versao V_0.9.8.9-Alpha: paginas por tema, busca no texto dos guias,
rodape com mapa do site, indice fixo nos guias e teste automatico do site."""
import pathlib
import re
import sys

SITE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib_pagina  # noqa: E402

DEPOIS = 'V_0.9.8.9-Alpha'

NOTA = ('O site agora tem páginas por tema (bateria, espaço, segurança, sistema e câmera e tela) '
        'para achar os guias mais rápido. A busca lê o texto dos passos dos guias, o rodapé tem um '
        'mapa do site, os guias têm um índice fixo no computador e um teste automático confere se '
        'falta descrição, endereço ou imagem em alguma página.')


def ler(p):
    return p.read_text(encoding='utf-8')


def gravar(p, t):
    p.write_text(t, encoding='utf-8')


# ---------------------------------------------------------------- icones
SVG = {
    'bateria': '<rect x="2" y="7" width="16" height="10" rx="2"/><path d="M22 11v2M6 11v2M10 11v2"/>',
    'pasta': '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    'escudo': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
    'codigo': '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    'camera': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
    'nuvem': '<path d="M12 16V8M9 11l3-3 3 3"/><path d="M20 16.6A4 4 0 0 0 18 9h-1.3A6 6 0 0 0 5 10.5 4 4 0 0 0 4 18h16"/>',
    'celular': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M12 17h.01M2 9l2-2 2 2"/>',
    'lixo': '<path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/>',
    'wifi': '<path d="M5 12.5a11 11 0 0 1 14 0M8.5 16a6 6 0 0 1 7 0M2 8.8a15 15 0 0 1 20 0"/><path d="M12 20h.01"/>',
    'webcam': '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3"/>',
    'raio': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    'adb': '<path d="M8 9l-3 3 3 3M16 9l3 3-3 3M14 6l-4 12"/>',
    'check': '<path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9"/>',
    'chat': '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M9 10h6"/>',
    'tela': '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M5 8h14M9 14l3 3 3-3"/>',
    'ferramenta': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94z"/>',
    'estrela': '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
}

TEMAS = [
    {
        'slug': 'tema-bateria.html',
        'titulo': 'Bateria e energia',
        'resumo': 'O que estica a bateria, o que atrapalha o carregamento e o que fazer quando o celular não liga.',
        'ico': 'bateria',
        'itens': [
            ('guia-bateria-durando-mais.html', 'Deixar a bateria durando mais', 'Ajustes simples que esticam o dia sem precisar de app milagroso.', 'Guia simples', 'bateria'),
            ('guia-bateria-nao-carrega.html', 'Celular que não carrega', 'Testes simples para achar a causa antes de pensar em assistência.', 'Guia médio', 'raio'),
            ('guia-celular-nao-liga.html', 'Celular não liga', 'Testes na ordem certa, antes de pensar em assistência.', 'Guia médio', 'celular'),
        ],
    },
    {
        'slug': 'tema-espaco.html',
        'titulo': 'Espaço e velocidade',
        'resumo': 'Como recuperar espaço, deixar o celular mais leve e resolver a internet devagar.',
        'ico': 'pasta',
        'itens': [
            ('guia-liberar-espaco.html', 'Liberar espaço no celular', 'Veja o que ocupa mais e recupere espaço sem apagar o que importa.', 'Guia simples', 'pasta'),
            ('guia-whatsapp-sem-espaco.html', 'WhatsApp sem espaço', 'Recupere espaço sem perder as conversas que importam.', 'Guia simples', 'chat'),
            ('guia-limpar-contas-antigas.html', 'Limpar apps e contas antigas', 'Menos apps e contas esquecidas, menos risco e mais espaço.', 'Guia simples', 'lixo'),
            ('guia-wifi-lento.html', 'Resolver Wi-Fi lento', 'Descubra se o problema é o roteador, a distância ou o celular.', 'Guia simples', 'wifi'),
        ],
    },
    {
        'slug': 'tema-seguranca.html',
        'titulo': 'Segurança e backup',
        'resumo': 'Como guardar seus dados, trocar de aparelho sem perder nada e proteger suas contas.',
        'ico': 'escudo',
        'itens': [
            ('guia-backup-fotos-contatos.html', 'Fazer backup de fotos e contatos', 'Salve seus dados na nuvem antes que algo dê errado.', 'Guia simples', 'nuvem'),
            ('guia-trocar-de-celular.html', 'Trocar de celular sem perder nada', 'Leve fotos, contatos, conversas e contas para o aparelho novo.', 'Guia simples', 'celular'),
            ('checklist-seguranca.html', 'Checklist de segurança', 'Uma lista para conferir o básico antes de instalar apps ou mexer em contas.', 'Página', 'escudo'),
            ('ferramentas.html', 'Ferramentas', 'Diagnóstico, bateria, senhas e calculadora em um lugar só.', 'Página', 'ferramenta'),
        ],
    },
    {
        'slug': 'tema-sistema.html',
        'titulo': 'Sistema e manutenção',
        'resumo': 'Para quem quer entender melhor o Android: opções escondidas, ADB, checklist e root.',
        'ico': 'codigo',
        'itens': [
            ('guia-opcoes-desenvolvedor.html', 'Ativar as opções do desenvolvedor', 'O menu escondido que abre ajustes de teste, animação e depuração.', 'Guia médio', 'codigo'),
            ('guia-adb.html', 'Conectar o celular ao computador com ADB', 'Ponha o computador para conversar com o celular por cabo USB.', 'Guia médio', 'adb'),
            ('guia-checklist-antes-de-mexer.html', 'Checklist antes de mexer no sistema', 'O que fazer antes de root, ROM ou qualquer alteração de risco.', 'Guia avançado', 'check'),
            ('guia-root.html', 'O caminho até o root, em visão geral', 'O resumo das etapas do root e os riscos de cada uma.', 'Guia avançado', 'escudo'),
        ],
    },
    {
        'slug': 'tema-camera-tela.html',
        'titulo': 'Câmera, tela e acessórios',
        'resumo': 'Problemas comuns de câmera e de tela, e como usar o celular como webcam.',
        'ico': 'camera',
        'itens': [
            ('guia-camera-embacada.html', 'Câmera embaçada', 'Sujeira, película ou defeito: como descobrir o que é.', 'Guia simples', 'camera'),
            ('guia-celular-como-webcam.html', 'Usar o celular como webcam', 'Câmera boa em reuniões e aulas, com o aparelho que você já tem.', 'Guia simples', 'webcam'),
            ('guia-trocar-tela.html', 'Trocar a tela do celular', 'Como escolher a assistência e o que conferir ao receber.', 'Guia médio', 'tela'),
        ],
    },
]


def svg(nome):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % SVG[nome]


# ---------------------------------------------------------------- 1) versao no menu
for f in sorted(SITE.glob('*.html')):
    t = ler(f)
    novo = re.sub(r'(<a class="versao"[^>]*>)V_[^<]*(</a>)', r'\g<1>%s\g<2>' % DEPOIS, t)
    if novo != t:
        gravar(f, novo)

# ---------------------------------------------------------------- 2) item "Temas" no painel do menu
ITEM_TEMAS = ('  <a href="temas.html" style="--i:13"><span class="ico">%s</span>'
              '<span><b>Temas</b><small>Guias por assunto</small></span></a>\n' % svg('estrela'))
for f in sorted(SITE.glob('*.html')):
    t = ler(f)
    if 'href="temas.html" style="--i:13"' in t or '<nav class="menu-baixo"' not in t:
        continue
    novo = re.sub(r'(  <a href="guias\.html" style="--i:3">.*?</a>\n)', r'\g<1>' + ITEM_TEMAS.replace('\\', '\\\\'), t, count=1, flags=re.S)
    if novo != t:
        gravar(f, novo)
        print('menu temas', f.name)

# ---------------------------------------------------------------- 3) rodape com mapa do site
COLUNAS = [
    ('Aprender', [
        ('comecar.html', 'Comece por aqui'), ('index.html#dicas', 'Dicas'),
        ('mitos.html', 'Mitos e verdades'), ('quiz.html', 'Quiz'), ('dica-da-semana.html', 'Dica da semana'),
    ]),
    ('Guias', [
        ('guias.html', 'Todos os guias'), ('guia-liberar-espaco.html', 'Liberar espaço'),
        ('guia-bateria-durando-mais.html', 'Bateria durando mais'), ('guia-backup-fotos-contatos.html', 'Backup de fotos'),
        ('guia-wifi-lento.html', 'Wi-Fi lento'), ('guia-root.html', 'Root: visão geral'),
    ]),
    ('Temas', [
        ('temas.html', 'Todos os temas'), ('tema-bateria.html', 'Bateria e energia'),
        ('tema-espaco.html', 'Espaço e velocidade'), ('tema-seguranca.html', 'Segurança e backup'),
        ('tema-sistema.html', 'Sistema e manutenção'), ('tema-camera-tela.html', 'Câmera e tela'),
    ]),
    ('Site', [
        ('sobre.html', 'Sobre'), ('novidades.html', 'Novidades'), ('projetos.html', 'Projetos'),
        ('buscar.html', 'Buscar'), ('glossario.html', 'Glossário'), ('ferramentas.html', 'Ferramentas'),
        ('linha-do-tempo.html', 'Linha do tempo'), ('salvos.html', 'Minhas dicas'),
        ('feed.xml', 'Novidades por RSS'),
    ]),
]
cols = []
for titulo_col, links in COLUNAS:
    a = ''.join('<a href="%s">%s</a>' % (h, r) for h, r in links)
    cols.append('      <div><b>%s</b>%s</div>' % (titulo_col, a))
RODAPE = ('  <footer>\n    <div class="rodape-mapa">\n' + '\n'.join(cols) + '\n    </div>\n'
          '    <div class="rodape-base">\n'
          '      <span>© 2026 Lincoln Bryan. Todos os direitos reservados.</span>\n'
          '      <span><a href="https://wa.me/5588992764464" target="_blank" rel="noopener noreferrer">WhatsApp</a>'
          ' · <a href="feed.xml">Novidades por RSS</a></span>\n'
          '    </div>\n  </footer>')

for f in sorted(SITE.glob('*.html')):
    t = ler(f)
    if '<footer>' not in t:
        continue
    novo = re.sub(r'  <footer>.*?</footer>', lambda m: RODAPE, t, count=1, flags=re.S)
    if novo != t:
        gravar(f, novo)

# ---------------------------------------------------------------- 4) novidades, sobre e feed
nov = SITE / 'novidades.html'
t = ler(nov)
if 'id="v0989"' not in t:
    marca = '<article class="cartao dica-dia"><span class="data" id="v0988">'
    item = ('<article class="cartao dica-dia"><span class="data" id="v0989">%s</span><p>%s</p></article>\n      '
            % (DEPOIS, NOTA))
    t = t.replace('      ' + marca, '      ' + item + marca, 1)
    gravar(nov, t)
    print('novidades ok')

sob = SITE / 'sobre.html'
t = ler(sob)
if 'V_0.9.8.9-Alpha</span>' not in t:
    marco = ('<article class="marco"><span class="ano ver">%s</span>'
             '<p style="margin-top:10px">%s</p></article>' % (DEPOIS, NOTA))
    t = t.replace('<div class="trilho"><article class="marco">',
                  '<div class="trilho">' + marco + '<article class="marco">', 1)
    gravar(sob, t)
    print('sobre ok')

feed = SITE / 'feed.xml'
t = ler(feed)
if '#v0989' not in t:
    item = ('  <item>\n'
            '    <title>%s: páginas por tema, busca no texto dos guias e rodapé com mapa do site</title>\n'
            '    <link>https://ideiaslab.github.io/novidades.html#v0989</link>\n'
            '    <guid>https://ideiaslab.github.io/novidades.html#v0989</guid>\n'
            '    <pubDate>Wed, 16 Dec 2026 21:30:00 -0300</pubDate>\n'
            '    <description>O site ganhou paginas por tema, a busca le o texto dos passos dos guias, '
            'o rodape tem um mapa do site, os guias tem indice fixo no computador e um teste automatico '
            'confere as paginas.</description>\n'
            '  </item>\n' % DEPOIS)
    t = t.replace('  <item>\n    <title>V_0.9.8.8', item + '  <item>\n    <title>V_0.9.8.8', 1)
    t = re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>',
               '<lastBuildDate>Wed, 16 Dec 2026 21:30:00 -0300</lastBuildDate>', t, count=1)
    gravar(feed, t)
    print('feed ok')

# ---------------------------------------------------------------- 5) versao no site.js
js = SITE / 'site.js'
t = ler(js)
novo = re.sub(r"IDEIASLAB_VERSAO = 'V_[^']*'", "IDEIASLAB_VERSAO = '%s'" % DEPOIS, t)
if novo != t:
    gravar(js, novo)
    print('site.js ok')

# ---------------------------------------------------------------- 6) paginas de tema
for tema in TEMAS:
    cards = []
    for href, titulo, resumo, rotulo, ico in tema['itens']:
        cards.append(
            '      <a class="cartao resultado guia-lista" href="%s"><span class="ico">%s</span>'
            '<span class="data">%s</span><h3>%s</h3><p>%s</p><span class="ler">Abrir →</span></a>'
            % (href, svg(ico), rotulo, titulo, resumo))
    interno = ('      <div class="tema-card-lista">\n' + '\n'.join(cards) + '\n      </div>\n'
               '      <div class="guia-fim"><a class="botao-sec" href="temas.html">Ver todos os temas</a>'
               '<a class="botao-sec" href="guias.html">Ver todos os guias</a></div>')
    lib_pagina.montar_pagina(tema['slug'], tema['titulo'], tema['resumo'], [('', interno)])
    print('tema', tema['slug'])

    # cartao no menu do rodape das paginas de tema ja sai do modelo atualizado
# pagina com a lista de temas
if not (SITE / 'temas.html').exists():
    cards = []
    for tema in TEMAS:
        n = len(tema['itens'])
        cards.append(
            '      <a href="%s"><span class="ico">%s</span><h3>%s</h3><p>%s</p>'
            '<small>%d %s</small></a>'
            % (tema['slug'], svg(tema['ico']), tema['titulo'], tema['resumo'], n,
               'guia' if n == 1 else 'guias e páginas'))
    interno = ('      <div class="tema-card-lista">\n' + '\n'.join(cards) + '\n      </div>\n'
               '      <p class="aviso">Também dá para filtrar por nível em <a href="guias.html">todos os guias</a> '
               'ou buscar uma palavra em <a href="buscar.html">Buscar</a>.</p>')
    lib_pagina.montar_pagina('temas.html', 'Temas',
                             'Escolha um assunto e veja os guias e páginas relacionados.', [('', interno)])
    print('temas.html')
