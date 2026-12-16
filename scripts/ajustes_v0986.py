"""Ajustes da versao V_0.9.8.6-Alpha: numero da versao, novidades e historia."""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent
ANTES = 'V_0.9.8.5-Alpha'
DEPOIS = 'V_0.9.8.6-Alpha'

NOTA = ('Entraram o layout para computador, com menu de topo, pagina mais larga e cartoes em grade, '
        'e os botoes e chips de todo o site passaram a ter pelo menos 44 px de altura, para o toque '
        'acertar com mais facilidade. As telas estreitas, de 320 px a 420 px, ganharam menos respiro, '
        'titulos menores e uma barra de baixo mais enxuta. O texto respeita o tamanho de fonte do '
        'aparelho e o zoom do navegador, e o botao de leitura mostra A, A+ e A++ na barra de cima. '
        'O menu de topo do computador fica sempre visivel e a pagina Sobre tambem foi atualizada.')

# 1) numero da versao no menu de todas as paginas
for f in sorted(SITE.glob('*.html')):
    t = f.read_text(encoding='utf-8')
    novo = t.replace('style="--i:3">%s</a>' % ANTES, 'style="--i:3">%s</a>' % DEPOIS)
    if novo != t:
        f.write_text(novo, encoding='utf-8')
        print('versao', f.name)

# 2) nova nota em novidades.html
nov = SITE / 'novidades.html'
t = nov.read_text(encoding='utf-8')
marca = '<article class="cartao dica-dia"><span class="data" id="v0985">'
if 'id="v0986"' not in t:
    item = ('<article class="cartao dica-dia"><span class="data" id="v0986">%s</span><p>%s</p></article>\n      '
            % (DEPOIS, NOTA))
    t = t.replace('      ' + marca, '      ' + item + marca, 1)
    nov.write_text(t, encoding='utf-8')
    print('novidades ok')

# 3) novo marco em sobre.html
sob = SITE / 'sobre.html'
t = sob.read_text(encoding='utf-8')
if 'V_0.9.8.6-Alpha</span>' not in t:
    marco = ('<article class="marco"><span class="ano ver">%s</span>'
             '<p style="margin-top:10px">%s</p></article>' % (DEPOIS, NOTA))
    t = t.replace('<div class="trilho"><article class="marco">',
                  '<div class="trilho">' + marco + '<article class="marco">', 1)
    sob.write_text(t, encoding='utf-8')
    print('sobre ok')

# 4) site.js
js = SITE / 'site.js'
t = js.read_text(encoding='utf-8')
novo = t.replace("IDEIASLAB_VERSAO = '%s'" % ANTES, "IDEIASLAB_VERSAO = '%s'" % DEPOIS)
if novo != t:
    js.write_text(novo, encoding='utf-8')
    print('site.js ok')

# 5) feed.xml
feed = SITE / 'feed.xml'
t = feed.read_text(encoding='utf-8')
if '#v0986' not in t:
    item = ('  <item>\n'
            '    <title>%s: layout de computador e toque mais fácil</title>\n'
            '    <link>https://ideiaslab.github.io/novidades.html#v0986</link>\n'
            '    <guid>https://ideiaslab.github.io/novidades.html#v0986</guid>\n'
            '    <pubDate>Wed, 16 Dec 2026 18:00:00 -0300</pubDate>\n'
            '    <description>Layout para computador com grade de cartões e menu de topo, botões de 44 px, '
            'ajustes para telas estreitas e texto que segue a fonte do aparelho.</description>\n'
            '  </item>\n' % DEPOIS)
    t = t.replace('  <item>\n    <title>%s' % ANTES, item + '  <item>\n    <title>%s' % ANTES, 1)
    t = re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>',
               '<lastBuildDate>Wed, 16 Dec 2026 18:00:00 -0300</lastBuildDate>', t, count=1)
    feed.write_text(t, encoding='utf-8')
    print('feed ok')
