"""Ajustes da versao V_0.9.8.8-Alpha: menu do computador para baixo, em duas colunas."""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent
DEPOIS = 'V_0.9.8.8-Alpha'

NOTA = ('No computador, o menu agora abre para baixo da barra de cima, em duas colunas, e mostra '
        'todos os atalhos de uma vez, sem rolar. Também arrumei os detalhes de busca e de '
        'compartilhamento: a página de erro não entra mais no Google, o feed de novidades aparece '
        'em todas as páginas e o número da versão ficou igual em todo o site.')

# 1) numero da versao no menu de todas as paginas
for f in sorted(SITE.glob('*.html')):
    t = f.read_text(encoding='utf-8')
    novo = re.sub(r'(<a class="versao"[^>]*>)V_[^<]*(</a>)', r'\g<1>%s\g<2>' % DEPOIS, t)
    if novo != t:
        f.write_text(novo, encoding='utf-8')
        print('versao', f.name)

# 2) nova nota em novidades.html
nov = SITE / 'novidades.html'
t = nov.read_text(encoding='utf-8')
if 'id="v0988"' not in t:
    marca = '<article class="cartao dica-dia"><span class="data" id="v0987">'
    item = ('<article class="cartao dica-dia"><span class="data" id="v0988">%s</span><p>%s</p></article>\n      '
            % (DEPOIS, NOTA))
    t = t.replace('      ' + marca, '      ' + item + marca, 1)
    nov.write_text(t, encoding='utf-8')
    print('novidades ok')

# 3) novo marco em sobre.html
sob = SITE / 'sobre.html'
t = sob.read_text(encoding='utf-8')
if 'V_0.9.8.8-Alpha</span>' not in t:
    marco = ('<article class="marco"><span class="ano ver">%s</span>'
             '<p style="margin-top:10px">%s</p></article>' % (DEPOIS, NOTA))
    t = t.replace('<div class="trilho"><article class="marco">',
                  '<div class="trilho">' + marco + '<article class="marco">', 1)
    sob.write_text(t, encoding='utf-8')
    print('sobre ok')

# 4) site.js
js = SITE / 'site.js'
t = js.read_text(encoding='utf-8')
novo = re.sub(r"IDEIASLAB_VERSAO = 'V_[^']*'", "IDEIASLAB_VERSAO = '%s'" % DEPOIS, t)
if novo != t:
    js.write_text(novo, encoding='utf-8')
    print('site.js ok')

# 5) feed.xml
feed = SITE / 'feed.xml'
t = feed.read_text(encoding='utf-8')
if '#v0988' not in t:
    item = ('  <item>\n'
            '    <title>%s: menu do computador para baixo, em duas colunas</title>\n'
            '    <link>https://ideiaslab.github.io/novidades.html#v0988</link>\n'
            '    <guid>https://ideiaslab.github.io/novidades.html#v0988</guid>\n'
            '    <pubDate>Wed, 16 Dec 2026 21:00:00 -0300</pubDate>\n'
            '    <description>O menu do computador abre para baixo da barra de cima, em duas colunas, '
            'e a pagina de erro saiu da busca.</description>\n'
            '  </item>\n' % DEPOIS)
    t = t.replace('  <item>\n    <title>V_0.9.8.7', item + '  <item>\n    <title>V_0.9.8.7', 1)
    t = re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>',
               '<lastBuildDate>Wed, 16 Dec 2026 21:00:00 -0300</lastBuildDate>', t, count=1)
    feed.write_text(t, encoding='utf-8')
    print('feed ok')
