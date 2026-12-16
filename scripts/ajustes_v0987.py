"""Ajustes da versao V_0.9.8.7-Alpha: cartoes de Projetos e numero da versao no menu."""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent
ANTES = 'V_0.9.8.6-Alpha'
DEPOIS = 'V_0.9.8.7-Alpha'

NOTA = ('Os cartoes da pagina Projetos passaram a usar o mesmo formato do diagnostico guiado, com o icone '
        'em um quadrado colorido e uma cor por card: azul, amarelo e verde. O numero da versao no menu agora '
        'vem de um arquivo pequeno (versao.json), entao ele se atualiza sozinho quando o site muda, mesmo que '
        'o navegador ainda guarde uma copia antiga da pagina.')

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
marca = '<article class="cartao dica-dia"><span class="data" id="v0986">'
if 'id="v0987"' not in t:
    item = ('<article class="cartao dica-dia"><span class="data" id="v0987">%s</span><p>%s</p></article>\n      '
            % (DEPOIS, NOTA))
    t = t.replace('      ' + marca, '      ' + item + marca, 1)
    nov.write_text(t, encoding='utf-8')
    print('novidades ok')

# 3) novo marco em sobre.html
sob = SITE / 'sobre.html'
t = sob.read_text(encoding='utf-8')
if 'V_0.9.8.7-Alpha</span>' not in t:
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
if '#v0987' not in t:
    item = ('  <item>\n'
            '    <title>%s: cartoes de Projetos coloridos e versao sempre certa</title>\n'
            '    <link>https://ideiaslab.github.io/novidades.html#v0987</link>\n'
            '    <guid>https://ideiaslab.github.io/novidades.html#v0987</guid>\n'
            '    <pubDate>Wed, 16 Dec 2026 19:30:00 -0300</pubDate>\n'
            '    <description>Os cartoes da pagina Projetos ganharam o formato do diagnostico guiado, com cores '
            'azul, amarelo e verde, e o numero da versao no menu se atualiza sozinho.</description>\n'
            '  </item>\n' % DEPOIS)
    t = t.replace('  <item>\n    <title>%s' % ANTES, item + '  <item>\n    <title>%s' % ANTES, 1)
    t = re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>',
               '<lastBuildDate>Wed, 16 Dec 2026 19:30:00 -0300</lastBuildDate>', t, count=1)
    feed.write_text(t, encoding='utf-8')
    print('feed ok')
