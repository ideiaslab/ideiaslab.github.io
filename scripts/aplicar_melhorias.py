#!/usr/bin/env python3
"""Aplica as correcoes e as melhorias de layout em todas as paginas.

Rode uma vez depois de mudar paginas:  python3 scripts/aplicar_melhorias.py
O script pode ser rodado de novo: ele nao duplica o que ja fez.
"""
import json
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://ideiaslab.github.io/'

TITULOS = {
    'App não instala: espaço insuficiente e outros erros': 'App não instala: erros e o que fazer',
    'Bluetooth não conecta: como resolver o pareamento': 'Bluetooth não conecta: como parear',
    'Celular não liga: o que fazer antes da assistência': 'Celular não liga: o que testar antes',
    'Celular sem sinal: teste isto antes de trocar o chip': 'Sem sinal: teste antes de trocar o chip',
    'Celular cheio? Como liberar espaço sem apagar fotos': 'Celular cheio: liberar espaço sem apagar fotos',
    'Tela preta: o que fazer antes de ir à assistência': 'Tela preta: o que fazer antes da assistência',
    'Trocando de celular? Como passar tudo para o novo': 'Trocar de celular sem perder nada',
    'Trocar a tela do celular: como escolher e conferir': 'Trocar a tela: como escolher e conferir',
    'WhatsApp sem espaço: liberar sem perder conversas': 'WhatsApp sem espaço sem perder conversas',
}

def marca_do_guia(nome):
    """Marca so quando a pagina fala dela varias vezes; senao e geral."""
    t = (SITE / nome).read_text(encoding='utf-8').lower()
    contas = {m: t.count(m) for m in ('samsung', 'motorola', 'xiaomi')}
    melhor = max(contas, key=contas.get)
    return melhor if contas[melhor] >= 4 else 'geral'

ARTE = ('    <figure class="guia-arte" aria-hidden="true"><svg viewBox="0 0 340 96">'
        '<rect x="6" y="18" width="52" height="64" rx="10" fill="none" stroke="var(--linha)" stroke-width="2"/>'
        '<rect x="18" y="30" width="28" height="6" rx="3" fill="var(--marca)"/>'
        '<rect x="18" y="44" width="20" height="4" rx="2" fill="var(--linha)"/>'
        '<rect x="18" y="54" width="24" height="4" rx="2" fill="var(--linha)"/>'
        '<path d="M70 50h28" stroke="var(--linha)" stroke-width="2" stroke-dasharray="4 4"/>'
        '<circle cx="130" cy="50" r="20" fill="var(--cartao)" stroke="var(--marca)" stroke-width="2"/>'
        '<text x="130" y="57" text-anchor="middle" font-size="16" font-weight="700" fill="var(--texto)" font-family="Anton, sans-serif">1</text>'
        '<path d="M158 50h18" stroke="var(--linha)" stroke-width="2" stroke-dasharray="4 4"/>'
        '<circle cx="204" cy="50" r="20" fill="var(--cartao)" stroke="var(--linha)" stroke-width="2"/>'
        '<text x="204" y="57" text-anchor="middle" font-size="16" font-weight="700" fill="var(--texto)" font-family="Anton, sans-serif">2</text>'
        '<path d="M232 50h18" stroke="var(--linha)" stroke-width="2" stroke-dasharray="4 4"/>'
        '<circle cx="278" cy="50" r="20" fill="var(--cartao)" stroke="var(--linha)" stroke-width="2"/>'
        '<text x="278" y="57" text-anchor="middle" font-size="16" font-weight="700" fill="var(--texto)" font-family="Anton, sans-serif">3</text>'
        '</svg><figcaption>Teste na ordem. Um passo de cada vez.</figcaption></figure>\n')


def paginas():
    return [p for p in sorted(SITE.glob('*.html')) if not p.name.startswith('google')]


def secao(nome):
    if nome.startswith('guia-') or nome.startswith('marca-') or 'conserto' in nome or nome.startswith('quanto-'):
        return 'Guias', 'guias.html'
    if nome.startswith('tema'):
        return 'Temas', 'temas.html'
    if nome in ('index.html', '404.html'):
        return '', ''
    return 'Site', 'index.html'


def dados_guia(nome):
    """Le tempo e nivel da pagina do guia."""
    t = (SITE / nome).read_text(encoding='utf-8')
    m = re.search(r'Tempo: (\d+) min', t)
    v = re.search(r'nivel nivel-(\w+)', t)
    return (int(m.group(1)) if m else 0, v.group(1) if v else 'simples')


def limpa_inline(t):
    # as animacoes agora usam :nth-child no CSS, sem atributo em cada link
    t = re.sub(r'\sstyle="--i:\d+"', '', t)
    return t


def titulos(t):
    for velho, novo in TITULOS.items():
        t = t.replace(velho, novo)
    return t


def autor_howto(t):
    if '"@type": "HowTo"' not in t or '"author"' in t:
        return t
    return t.replace(' "inLanguage": "pt-BR",',
                     ' "inLanguage": "pt-BR",\n'
                     ' "author": {"@type": "Person", "name": "Lincoln Bryan", "url": "https://ideiaslab.github.io/sobre.html"},', 1)


def breadcrumb(t, nome):
    if 'BreadcrumbList' in t or nome in ('index.html', '404.html'):
        return t
    m = re.search(r'<title>(.*?)(?: \| IdeiasLab)?</title>', t, re.S)
    titulo = (m.group(1).strip() if m else 'IdeiasLab')
    rot, link = secao(nome)
    itens = [('Início', BASE)]
    if rot:
        itens.append((rot, BASE + link))
    itens.append((titulo, BASE + nome))
    lista = ',\n'.join(
        '  {"@type": "ListItem", "position": %d, "name": %s, "item": %s}'
        % (i + 1, json.dumps(r, ensure_ascii=False), json.dumps(u, ensure_ascii=False))
        for i, (r, u) in enumerate(itens))
    bloco = ('<script type="application/ld+json">\n{\n "@context": "https://schema.org",\n'
             ' "@type": "BreadcrumbList",\n "itemListElement": [\n' + lista + '\n ]\n}\n</script>\n')
    return t.replace('</head>', bloco + '</head>', 1)


def arte(t, nome):
    if not nome.startswith('guia-') or 'class="guia-arte"' in t:
        return t
    if '<div class="resposta-rapida">' in t:
        return t.replace('    <div class="resposta-rapida">', ARTE + '    <div class="resposta-rapida">', 1)
    return t.replace('    <article class="cartao guia">', ARTE + '    <article class="cartao guia">', 1)


def main():
    mudados = 0
    for p in paginas():
        t = p.read_text(encoding='utf-8')
        antes = t
        t = limpa_inline(t)
        t = titulos(t)
        t = autor_howto(t)
        t = arte(t, p.name)
        t = breadcrumb(t, p.name)
        if t != antes:
            p.write_text(t, encoding='utf-8')
            mudados += 1

    # ---- guias.html: cartoes com marca e tempo, filtros e contagem
    g = SITE / 'guias.html'
    t = g.read_text(encoding='utf-8')
    sem_dados = 0
    def troca(m):
        nonlocal sem_dados
        bloco = m.group(0)
        alvo = re.search(r'href="(guia-[^"]+)"', bloco)
        if not alvo:
            return bloco
        nome = alvo.group(1)
        if not (SITE / nome).exists():
            return bloco
        minuto, nivel = dados_guia(nome)
        marca = marca_do_guia(nome)
        if 'data-marca=' in bloco:
            bloco = re.sub(r'data-marca="[^"]*"', 'data-marca="%s"' % marca, bloco, count=1)
        else:
            bloco = re.sub(r'(data-nivel="[^"]*")', r'\1 data-marca="%s"' % marca, bloco, count=1)
        if 'data-min=' in bloco:
            bloco = re.sub(r'data-min="[^"]*"', 'data-min="%d"' % minuto, bloco, count=1)
        else:
            bloco = re.sub(r'(data-nivel="[^"]*")', r'\1 data-min="%d"' % minuto, bloco, count=1)
        if 'data-nivel=' not in bloco:
            bloco = bloco.replace('class="cartao resultado guia-lista"',
                                  'class="cartao resultado guia-lista" data-nivel="%s" data-marca="%s" data-min="%d"' % (nivel, marca, minuto), 1)
        return bloco
    t = re.sub(r'<a class="cartao resultado guia-lista"[^>]*>.*?</a>', troca, t, flags=re.S)

    if False:
        filtros = ('      <div class="filtros" id="filtros-marca" role="group" aria-label="Filtrar guias por marca">'
                   '<button type="button" class="chip" type="button" data-marca="todas" aria-pressed="true">Todas as marcas</button>'
                   '<button type="button" class="chip" type="button" data-marca="geral" aria-pressed="false">Geral</button>'
                   '<button type="button" class="chip" type="button" data-marca="samsung" aria-pressed="false">Samsung</button>'
                   '<button type="button" class="chip" type="button" data-marca="motorola" aria-pressed="false">Motorola</button>'
                   '<button type="button" class="chip" type="button" data-marca="xiaomi" aria-pressed="false">Xiaomi</button></div>\n'
                   '      <div class="filtros" id="filtros-tempo" role="group" aria-label="Filtrar guias por tempo">'
                   '<button type="button" class="chip" type="button" data-tempo="todos" aria-pressed="true">Qualquer tempo</button>'
                   '<button type="button" class="chip" type="button" data-tempo="5" aria-pressed="false">Até 5 min</button>'
                   '<button type="button" class="chip" type="button" data-tempo="10" aria-pressed="false">Até 10 min</button>'
                   '<button type="button" class="chip" type="button" data-tempo="99" aria-pressed="false">Mais de 10 min</button></div>\n')
        marcador = '      <a class="cartao resultado guia-lista"'
        t = t.replace(marcador, filtros + marcador, 1)

    if 'id="filtros-marca"' in t:
        t = re.sub(r'\s*<div class="filtros" id="filtros-marca".*?</div>', '', t, count=1, flags=re.S)

    if 'filtros-tempo' in t and 'let nivel' not in t:
        t = re.sub(r'<script>\n\(function \(\) \{\n  var b = document\.querySelectorAll\(\'#filtros-guia \.chip\'\).*?\}\)\(\);\n</script>',
                   '''<script>
(function () {
  var nivel = 'todos', marca = 'todas', tempo = 'todos';
  var cards = document.querySelectorAll('.guia-lista'), vazio = document.getElementById('guia-vazio');
  function pintar() {
    var n = 0;
    cards.forEach(function (c) {
      var ok = (nivel === 'todos' || c.dataset.nivel === nivel)
        && (marca === 'todas' || c.dataset.marca === marca)
        && (tempo === 'todos' || Number(c.dataset.min || 0) <= Number(tempo));
      c.hidden = !ok;
      if (ok) n++;
    });
    if (vazio) vazio.hidden = n > 0;
  }
  function grupo(id, chave) {
    var b = document.querySelectorAll(id + ' .chip');
    b.forEach(function (x) {
      x.addEventListener('click', function () {
        b.forEach(function (o) { o.setAttribute('aria-pressed', o === x ? 'true' : 'false'); });
        if (chave === 'nivel') nivel = x.dataset.valor;
        if (chave === 'marca') marca = x.dataset.marca;
        if (chave === 'tempo') tempo = x.dataset.tempo;
        pintar();
      });
    });
  }
  grupo('#filtros-guia', 'nivel');
  grupo('#filtros-marca', 'marca');
  grupo('#filtros-tempo', 'tempo');
})();
</script>''', t, count=1, flags=re.S)
    g.write_text(t, encoding='utf-8')

    # ---- 404: links absolutos (a pagina pode ser servida em qualquer caminho)
    nf = SITE / '404.html'
    t = nf.read_text(encoding='utf-8')
    t = t.replace('href="guias.html"', 'href="/guias.html"').replace('href="comecar.html"', 'href="/comecar.html"')
    t = t.replace('href="index.html"', 'href="/index.html"').replace('href="glossario.html"', 'href="/glossario.html"')
    t = t.replace('href="ferramentas.html"', 'href="/ferramentas.html"').replace('href="buscar.html"', 'href="/buscar.html"')
    t = t.replace('href="estilo.css"', 'href="/estilo.css"')
    nf.write_text(t, encoding='utf-8')

    # ---- contagem de guias e link para as paginas novas
    for p in paginas():
        t = p.read_text(encoding='utf-8')
        antes = t
        t = t.replace('42 guias', '49 guias').replace('os 42 guias', 'os 49 guias')
        t = t.replace('32 passo a passo', '49 passo a passo')
        t = t.replace('<a href="comprar-celular-por-preco.html">Celular por preço</a></div>',
                      '<a href="comprar-celular-por-preco.html">Celular por preço</a>'
                      '<a href="quanto-custa-conserto.html">Conserto: preços</a>'
                      '<a href="perguntas-frequentes.html">Perguntas rápidas</a></div>')
        if t != antes:
            p.write_text(t, encoding='utf-8')

    print('paginas atualizadas:', mudados)


if __name__ == '__main__':
    main()
