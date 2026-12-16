import pathlib
import re

SITE = pathlib.Path('/workspace/chats/4f361bed59b7aba7ff15dd52/site')
NOVOS = (
    '  <a href="mitos.html" style="--i:8"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M12 21a9 9 0 1 0-9-9"/><path d="M12 8v5M12 16h.01"/><path d="M3 21v-6h6"/></svg></span>'
    '<span><b>Mitos e verdades</b><small>O que é bobagem</small></span></a>\n'
    '  <a href="comprar-usado.html" style="--i:9"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<path d="M3 7h18l-2 7H5z"/><path d="M7 14v6a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1v-6"/>'
    '<path d="M8 3l1 4M16 3l-1 4"/></svg></span>'
    '<span><b>Antes de comprar</b><small>Celular usado</small></span></a>\n'
    '  <a href="dica-da-semana.html" style="--i:10"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">'
    '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 11h18"/></svg></span>'
    '<span><b>Dica da semana</b><small>Uma por semana</small></span></a>\n')

for f in sorted(SITE.glob('*.html')):
    t = f.read_text(encoding='utf-8')
    if 'href="buscar.html"' in t and 'href="mitos.html"' not in t:
        linhas = t.split('\n')
        saida = []
        for li in linhas:
            saida.append(li)
            if 'href="buscar.html"' in li and 'menu-baixo' not in li:
                saida.append(NOVOS.rstrip('\n'))
        t = '\n'.join(saida)
        t = t.replace('id="compartilhar-site" role="button" style="--i:8"',
                      'id="compartilhar-site" role="button" style="--i:11"')
        t = t.replace('id="instalar" role="button" style="--i:9"',
                      'id="instalar" role="button" style="--i:12"')
        if f.name != 'novidades.html':
            t = t.replace('V_0.9.0-Alpha', 'V_0.9.8.5-Alpha')
        f.write_text(t, encoding='utf-8')
        print('menu+versao', f.name)
    elif f.name != 'novidades.html' and 'V_0.9.0-Alpha' in t:
        f.write_text(t.replace('V_0.9.0-Alpha', 'V_0.9.8.5-Alpha'), encoding='utf-8')
        print('versao', f.name)

js = SITE / 'site.js'
t = js.read_text(encoding='utf-8').replace("IDEIASLAB_VERSAO = 'V_0.9.0-Alpha'", "IDEIASLAB_VERSAO = 'V_0.9.8.5-Alpha'")
js.write_text(t, encoding='utf-8')
print('site.js ok')
