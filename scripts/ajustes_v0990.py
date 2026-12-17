"""Ajustes da versao V_0.9.9.0-Alpha-1: transicoes leves entre paginas, animacoes
so com transform, bolhas pausadas fora da tela, transicoes de toque, hover so com
mouse, abertura suave dos details e troca do vidro sem pulo.

O CSS e o JavaScript ficam em estilo.css e site.js; este script so troca o nome da
versao no menu das paginas, no site.js e nas novidades, e acrescenta a nota nova.
"""
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent
ANTES = 'V_0.9.8.9-Alpha-3'
DEPOIS = 'V_0.9.9.0-Alpha-1'

# ---------------------------------------------------------------- 1) nome da versao
for f in list(SITE.glob('*.html')) + [SITE / 'site.js']:
    t = f.read_text(encoding='utf-8')
    novo = t.replace(ANTES, DEPOIS)
    if f.name == 'novidades.html':
        # a nota antiga continua com o nome da versao dela
        novo = novo.replace('id="v09893">' + DEPOIS, 'id="v09893">' + ANTES)
    if novo != t:
        f.write_text(novo, encoding='utf-8')
        print('versao', f.name)

# ---------------------------------------------------------------- 2) nota nova nas novidades
nov = SITE / 'novidades.html'
t = nov.read_text(encoding='utf-8')
if 'id="v0990"' not in t:
    alvo = '      <article class="cartao dica-dia"><span class="data" id="v09893">'
    nota = ('      <article class="cartao dica-dia"><span class="data" id="v0990">' + DEPOIS + '</span>'
            '<p>A troca de uma página para outra agora tem uma entrada suave, e o menu de baixo, a barra de cima '
            'e o logo continuam no lugar enquanto a página muda. A barra de progresso dos guias e a pílula do menu '
            'passaram a animar só com transform, o que deixa a rolagem mais leve. As bolhas do topo pausam quando '
            'saem da tela. Botões, chips e cartões clicáveis ganharam transições curtas, e a elevação ao passar o '
            'mouse só aparece em aparelhos com mouse. As respostas abertas em “+” agora abrem e fecham com altura '
            'suave, e as cores do vidro dos menus acompanham a troca de tema sem pulo.</p></article>\n')
    if alvo in t:
        t = t.replace(alvo, nota + alvo, 1)
        nov.write_text(t, encoding='utf-8')
        print('novidades ok')

# ---------------------------------------------------------------- 3) item novo no feed
feed = SITE / 'feed.xml'
t = feed.read_text(encoding='utf-8')
if '#v0990' not in t:
    item = ('  <item>\n'
            '    <title>' + DEPOIS + ': transicoes leves entre paginas e animacoes mais suaves</title>\n'
            '    <link>https://ideiaslab.github.io/novidades.html#v0990</link>\n'
            '    <guid>https://ideiaslab.github.io/novidades.html#v0990</guid>\n'
            '    <pubDate>Thu, 17 Dec 2026 20:00:00 -0300</pubDate>\n'
            '    <description>Troca suave entre paginas, menu e logo continuos, animacoes so com transform, bolhas pausadas fora da tela, transitions nos botoes, hover so com mouse, details com altura suave e vidro que acompanha o tema.</description>\n'
            '  </item>\n')
    t = t.replace('  <item>\n', item + '  <item>\n', 1)
    t = t.replace('<lastBuildDate>Thu, 17 Dec 2026 18:00:00 -0300</lastBuildDate>',
                  '<lastBuildDate>Thu, 17 Dec 2026 20:00:00 -0300</lastBuildDate>')
    feed.write_text(t, encoding='utf-8')
    print('feed ok')
