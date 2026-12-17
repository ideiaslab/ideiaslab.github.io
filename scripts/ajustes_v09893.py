"""Ajustes da versao V_0.9.8.9-Alpha-3: menus de vidro fosco estilo iOS, pilula que
desliza no menu de baixo e nome da versao nas paginas.

O CSS e o JavaScript ficam em estilo.css e site.js; este script so troca o nome da
versao no menu das paginas, no site.js e nas novidades, e acrescenta a nota nova.
"""
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent
ANTES = 'V_0.9.8.9-Alpha-2'
DEPOIS = 'V_0.9.8.9-Alpha-3'

# ---------------------------------------------------------------- 1) nome da versao
for f in list(SITE.glob('*.html')) + [SITE / 'site.js']:
    t = f.read_text(encoding='utf-8')
    novo = t.replace(ANTES, DEPOIS)
    if f.name == 'novidades.html':
        # a nota antiga continua com o nome da versao dela
        novo = novo.replace('id="v0989">' + DEPOIS, 'id="v0989">' + ANTES)
    if novo != t:
        f.write_text(novo, encoding='utf-8')
        print('versao', f.name)

# ---------------------------------------------------------------- 2) nota nova nas novidades
nov = SITE / 'novidades.html'
t = nov.read_text(encoding='utf-8')
if 'id="v09893"' not in t:
    alvo = '      <article class="cartao dica-dia"><span class="data" id="v0989">'
    nota = ('      <article class="cartao dica-dia"><span class="data" id="v09893">' + DEPOIS + '</span>'
            '<p>Os menus voltaram a ter efeito de vidro fosco, agora no estilo do iPhone: fundo translúcido no '
            'mesmo tom escuro de antes, desfoque forte, brilho suave na borda e sombra mais macia. No menu de baixo, '
            'o destaque do item atual virou uma pílula que desliza de um item para o outro e continua de uma '
            'página para outra. O toque nos botões agora afunda de leve, como no iOS.</p></article>\n')
    if alvo in t:
        t = t.replace(alvo, nota + alvo, 1)
        nov.write_text(t, encoding='utf-8')
        print('novidades ok')

# ---------------------------------------------------------------- 3) item novo no feed
feed = SITE / 'feed.xml'
t = feed.read_text(encoding='utf-8')
if '#v09893' not in t:
    item = ('  <item>\n'
            '    <title>' + DEPOIS + ': menus de vidro fosco estilo iOS e pilula no menu de baixo</title>\n'
            '    <link>https://ideiaslab.github.io/novidades.html#v09893</link>\n'
            '    <guid>https://ideiaslab.github.io/novidades.html#v09893</guid>\n'
            '    <pubDate>Thu, 17 Dec 2026 18:00:00 -0300</pubDate>\n'
            '    <description>Os menus voltaram a ter vidro fosco, agora no estilo iOS, e o item atual do menu de baixo virou uma pilula que desliza entre as paginas.</description>\n'
            '  </item>\n')
    t = t.replace('  <item>\n', item + '  <item>\n', 1)
    t = t.replace('<lastBuildDate>Wed, 16 Dec 2026 21:30:00 -0300</lastBuildDate>',
                  '<lastBuildDate>Thu, 17 Dec 2026 18:00:00 -0300</lastBuildDate>')
    feed.write_text(t, encoding='utf-8')
    print('feed ok')
