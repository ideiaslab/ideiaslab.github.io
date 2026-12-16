"""Ajustes da versao V_0.9.8.9-Alpha-2: ordem dos itens do menu, cor igual a do painel
no menu de baixo e no menu de cima (com o suspenso) e nome da versao."""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent
DEPOIS = 'V_0.9.8.9-Alpha-2'

# ---------------------------------------------------------------- 1) ordem dos itens do menu
NAV = re.compile(r'(<nav class="menu-baixo" id="menu-baixo-painel".*?</nav>)', re.S)
for f in sorted(SITE.glob('*.html')):
    t = f.read_text(encoding='utf-8')
    m = NAV.search(t)
    if not m:
        continue
    bloco = m.group(1)
    n = [0]

    def troca(mo):
        i = n[0]
        n[0] += 1
        return 'style="--i:%d"' % i
    novo_bloco = re.sub(r'style="--i:\d+"', troca, bloco)
    novo = t[:m.start()] + novo_bloco + t[m.end():]
    if novo != t:
        f.write_text(novo, encoding='utf-8')
        print('menu', f.name)

# ---------------------------------------------------------------- 2) cor dos menus
css = SITE / 'estilo.css'
t = css.read_text(encoding='utf-8')
marca = '/* ====== v0.9.8.9-2: menus com a mesma cor do painel da lista ====== */'
if marca not in t:
    t = t.rstrip() + '\n\n' + marca + '\n' + (
        '.flutuante, .flutuante-topo, .menu-caixa { background: color-mix(in srgb, var(--fundo) 90%, transparent); }\n')
    css.write_text(t, encoding='utf-8')
    print('css ok')

# ---------------------------------------------------------------- 3) nome da versao
padrao = re.compile(r'V_0\.9\.8\.9-Alpha(?!-2)')
for f in list(SITE.glob('*.html')) + list(SITE.glob('*.xml')) + [SITE / 'site.js']:
    t = f.read_text(encoding='utf-8')
    novo = padrao.sub(DEPOIS, t)
    if novo != t:
        f.write_text(novo, encoding='utf-8')
        print('versao', f.name)
