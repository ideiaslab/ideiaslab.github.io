"""Monta páginas do IdeiasLab usando a moldura (cabeçalho, menus e rodapé) de site/comecar.html.

Assim as páginas novas já saem com o mesmo menu, a mesma versão e o mesmo rodapé.
"""
import html
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITE = RAIZ
BASE = 'https://ideiaslab.github.io/'


def esc(t):
    return html.escape(t, quote=True)


def _moldura():
    texto = (SITE / 'comecar.html').read_text(encoding='utf-8')
    i = texto.index('  <main id="conteudo" tabindex="-1">')
    j = texto.index('\n  </main>')
    return texto[:i], texto[j:]


def _troca(texto, padrao, novo):
    return re.sub(padrao, lambda m: novo, texto, count=1, flags=re.S)


def montar(slug, titulo, descricao, corpo, extra_head=''):
    """Devolve o HTML completo da página e grava em site/<slug>."""
    head, cauda = _moldura()
    url = BASE + slug
    imagem = BASE + 'og/' + slug.replace('.html', '.jpg')
    rotulo = esc(titulo)

    head = _troca(head, r'<title>.*?</title>', '<title>%s | IdeiasLab</title>' % rotulo)
    head = _troca(head, r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="%s">' % esc(descricao))
    head = _troca(head, r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="%s">' % url)
    head = _troca(head, r'<meta property="og:title" content="[^"]*">',
                  '<meta property="og:title" content="%s">' % rotulo)
    head = _troca(head, r'<meta property="og:description" content="[^"]*">',
                  '<meta property="og:description" content="%s">' % esc(descricao))
    head = _troca(head, r'<meta property="og:url" content="[^"]*">',
                  '<meta property="og:url" content="%s">' % url)
    head = _troca(head, r'<meta property="og:image" content="[^"]*">',
                  '<meta property="og:image" content="%s">' % imagem)
    head = _troca(head, r'<meta property="og:image:alt" content="[^"]*">',
                  '<meta property="og:image:alt" content="%s">' % rotulo)
    if extra_head:
        head = head.replace('</head>', extra_head + '\n</head>')

    saida = head + '  <main id="conteudo" tabindex="-1">\n' + corpo + cauda
    destino = SITE / slug
    destino.write_text(saida, encoding='utf-8')
    return destino


def _json_ld(dados):
    texto = ('{\n'
             ' "@context": "https://schema.org",\n'
             ' "@type": "%s",\n'
             ' "name": %s,\n'
             ' "description": %s,\n'
             ' "inLanguage": "pt-BR",\n'
             ' "totalTime": "PT%sM",\n'
             ' "step": [\n%s\n ]\n}\n')
    passos = ',\n'.join(
        '  {\n   "@type": "HowToStep",\n   "position": %d,\n   "name": %s,\n   "text": %s\n  }'
        % (i + 1, _aspas(_nome_passo(p)), _aspas(p)) for i, p in enumerate(dados['passos']))
    return '<script type="application/ld+json">\n' + texto % (
        'HowTo', _aspas(dados['titulo']), _aspas(dados['resumo']),
        dados['minutos'], passos) + '</script>'


def _nome_passo(texto):
    """Nome curto do passo: a primeira frase, sem passar de 60 caracteres."""
    nome = texto.split('. ')[0].split('? ')[0].split('! ')[0].strip()
    if len(nome) > 60:
        nome = nome[:57].rsplit(' ', 1)[0] + '...'
    return nome


def _aspas(t):
    import json
    return json.dumps(t, ensure_ascii=False)


def montar_guia(slug, titulo, resumo, nivel, minutos, risco, ambiente, passos,
                aviso, proximo=None):
    """nivel: simples | medio | avancado. risco: seguro | medio | alto."""
    nomes_nivel = {'simples': 'Simples', 'medio': 'Médio', 'avancado': 'Avançado'}
    nomes_risco = {'seguro': 'baixo', 'medio': 'médio', 'alto': 'alto'}
    ld = _json_ld({'titulo': titulo, 'resumo': resumo, 'minutos': minutos, 'passos': passos})
    corpo = []
    corpo.append('    <div class="hero">')
    corpo.append('      <h1>%s</h1>' % esc(titulo))
    corpo.append('      <p>%s</p>' % esc(resumo))
    corpo.append('      <div class="guia-meta"><span>Nível: <b class="nivel nivel-%s">%s</b></span>'
                 '<span>Tempo: %s min</span><span class="risco-%s">Risco: %s</span>'
                 '<span>Funciona em: %s</span><span>Revisado em dez/2026</span></div>'
                 % (nivel, nomes_nivel[nivel], minutos, risco, nomes_risco[risco], esc(ambiente)))
    corpo.append('    </div>')
    corpo.append('    <article class="cartao guia">')
    corpo.append('      <h2 class="oculto">Passo a passo</h2>')
    corpo.append('      <ol>')
    for p in passos:
        corpo.append('        <li>%s</li>' % esc(p))
    corpo.append('      </ol>')
    corpo.append('    </article>')
    corpo.append('    <p class="aviso">%s</p>' % esc(aviso))
    corpo.append('    <div class="guia-fim"><a class="botao-sec" href="guias.html">Ver todos os guias</a></div>')
    if proximo:
        corpo.append('    <a class="guia-proximo" href="%s"><small>Próximo guia</small><b>%s</b></a>'
                     % (proximo[0], esc(proximo[1])))
    corpo.append('    <a class="voltar" href="guias.html">← Ver todos os guias</a>')
    return montar(slug, titulo, resumo, '\n'.join(corpo) + '\n', ld)


def montar_pagina(slug, titulo, resumo, secoes, extra_head=''):
    """secoes: lista de tuplas (titulo_da_secao, html_interno) ou ('', html)."""
    corpo = ['    <div class="hero">', '      <h1>%s</h1>' % esc(titulo), '      <p>%s</p>' % esc(resumo), '    </div>']
    for titulo_sec, interno in secoes:
        if titulo_sec:
            corpo.append('    <section>')
            corpo.append('      <h2>%s</h2>' % esc(titulo_sec))
        else:
            corpo.append('    <section>')
            corpo.append('      <h2 class="oculto">Conteúdo</h2>')
        corpo.append(interno)
        corpo.append('    </section>')
    corpo.append('    <a class="voltar" href="index.html">← Voltar ao início</a>')
    return montar(slug, titulo, resumo, '\n'.join(corpo) + '\n', extra_head)


def migalha(slug, titulo, meio=None):
    """Dados estruturados da migalha: Início > Guias > [meio] > esta página."""
    itens = [('Início', ''), ('Guias', 'guias.html')]
    if meio:
        itens.append(meio)
    itens.append((titulo, slug))
    partes = ',\n'.join(
        '  {"@type": "ListItem", "position": %d, "name": %s, "item": %s}'
        % (i + 1, _aspas(nome), _aspas(BASE + link)) for i, (nome, link) in enumerate(itens))
    return ('<script type="application/ld+json">\n{\n "@context": "https://schema.org",\n'
            ' "@type": "BreadcrumbList",\n "itemListElement": [\n' + partes + '\n ]\n}\n</script>')
