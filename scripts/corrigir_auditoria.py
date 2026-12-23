#!/usr/bin/env python3
"""Corrige os erros da auditoria de 23/12/2026.

1) feed.xml: âncoras certas, versão Beta no topo e lastBuildDate novo
2) novidades: "32 guias" -> 36
3) novidades: acentos nas versões Alpha antigas
4) sobre: sem copia do historico, com link para novidades
5) sobre: contagem de guias e paginas
6) link "Compartilhar" com ancora que existe
7) 7 titulos com mais de 65 caracteres
8) 16 descricoes com menos de 60 caracteres
9) botoes de filtro com type="button"
10) HowTo com "name" em cada passo

Rode de site/: python3 scripts/corrigir_auditoria.py
"""
import datetime, email.utils, html, json, pathlib, re

SITE = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://ideiaslab.github.io/'

def ler(nome):
    return (SITE / nome).read_text(encoding='utf-8')

def gravar(nome, texto):
    (SITE / nome).write_text(texto, encoding='utf-8')

def esc(t):
    return html.escape(t, quote=False)

# ---------------------------------------------------------------- 1) feed.xml
def consertar_feed():
    nov = ler('novidades.html')
    antigo = ler('feed.xml')
    datas = {}
    for m in re.finditer(r'<title>(V_[\d.]+(?:-[A-Za-z]+-\d+)?):.*?</title>\s*<link>[^<]*</link>\s*<guid>[^<]*</guid>\s*<pubDate>([^<]+)</pubDate>', antigo, re.S):
        datas[m.group(1)] = m.group(2).strip()

    itens = []
    # versão atual (Beta)
    d = re.search(r'<span class="nl-ver">(V_[^<]+)</span>\s*</div>\s*<h2>(.*?)</h2>\s*<p>(.*?)</p>', nov, re.S)
    if d:
        ver, titulo, texto = d.group(1), d.group(2), d.group(3)
        itens.append((ver, titulo, texto, BASE + 'novidades.html',
                      email.utils.format_datetime(
                          datetime.datetime(2026, 12, 23, 12, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=-3))))))
    for m in re.finditer(r'<li class="nl-item" id="([^"]+)">\s*<span class="nl-marca-ver">(V_[^<]+)</span>\s*<p>(.*?)</p>', nov, re.S):
        ident, ver, texto = m.group(1), m.group(2), m.group(3)
        titulo = re.split(r'(?<=[.!?])\s', texto.strip())[0]
        itens.append((ver, titulo, texto, BASE + 'novidades.html#' + ident, datas.get(ver, '')))
    itens = itens[:10]

    partes = []
    for ver, titulo, texto, link, data in itens:
        linhas = [f'    <title>{esc(ver)}: {esc(" ".join(titulo.split())[:88])}</title>',
                  f'    <link>{passar(link)}</link>',
                  f'    <guid>{passar(link)}</guid>']
        if data:
            linhas.append(f'    <pubDate>{passar(data)}</pubDate>')
        linhas.append(f'    <description>{esc(" ".join(texto.split())[:320])}</description>')
        partes.append('  <item>\n' + '\n'.join(linhas) + '\n  </item>')

    agora = email.utils.format_datetime(datetime.datetime(2026, 12, 23, 12, 0,
            tzinfo=datetime.timezone(datetime.timedelta(hours=-3))))
    novo = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>IdeiasLab — novidades</title>
  <link>{BASE}novidades.html</link>
  <description>As notas de cada versão do site IdeiasLab.</description>
  <language>pt-BR</language>
  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>
  <lastBuildDate>{agora}</lastBuildDate>
{chr(10).join(partes)}
</channel>
</rss>
'''
    gravar('feed.xml', novo)

def passar(t):
    return t.replace('&', '&amp;')

# ------------------------------------------------------- 2) e 3) novidades
def consertar_novidades():
    t = ler('novidades.html')
    antes = t
    t = t.replace('O Beta começa com 32 guias', 'O Beta começa com 36 guias')
    trocas = [('cartoes', 'cartões'), ('pagina', 'página'), ('diagnostico', 'diagnóstico'),
              ('icone', 'ícone'), ('numero', 'número'), ('versao', 'versão'),
              ('entao', 'então'), ('botoes', 'botões'), ('titulos', 'títulos'),
              ('botao', 'botão'), ('visivel', 'visível'), ('tambem', 'também')]
    for velho, novo in trocas:
        t = re.sub(rf'\b{velho}\b', novo, t)
    t = t.replace('e a pagina Sobre está tambem foi atualizada', 'e a página Sobre também foi atualizada')
    t = t.replace('a pagina Sobre também foi atualizada', 'a página Sobre também foi atualizada')
    if t != antes:
        gravar('novidades.html', t)

# ------------------------------------------------------------- 4) e 5) sobre
def consertar_sobre():
    t = ler('sobre.html')
    novo = '''<section id="historia">
      <h2>A história do site</h2>
      <p class="aviso">Cada versão tem o seu texto na página de novidades, dividida em Beta (o site de hoje) e Alpha (o começo).</p>
      <a class="cartao resultado" href="novidades.html"><span class="data">Novidades</span><h3>Ver todas as versões</h3><p>Do V_0.1.0-Alpha ao V_1.1.8-Beta-1, com o que mudou em cada uma.</p></a>
    </section>'''
    t2 = re.sub(r'<section id="historia">.*?</section>', novo, t, count=1, flags=re.S)
    if t2 == t:
        print('AVISO: secao historia nao encontrada em sobre.html')
    t = t2
    if 'data-alvo="16"' in t:
        t = t.replace('data-alvo="16"', 'data-alvo="36"')
    if 'data-alvo="36">0</b><span>páginas' in t:
        t = t.replace('data-alvo="36">0</b><span>páginas', 'data-alvo="67">0</b><span>páginas')
    gravar('sobre.html', t)

# ------------------------------------------- 6) ancora do botao Compartilhar
def consertar_compartilhar():
    n = 0
    for p in sorted(SITE.glob('*.html')):
        t = p.read_text(encoding='utf-8')
        if 'href="#compartilhar" id="compartilhar-site"' in t:
            t = t.replace('href="#compartilhar" id="compartilhar-site"',
                          'href="#compartilhar-site" id="compartilhar-site"')
            p.write_text(t, encoding='utf-8')
            n += 1
    print('paginas com link de compartilhar corrigido:', n)

# ----------------------------------------------------------- 7) titulos
TITULOS = {
    'guia-celular-nao-liga.html': 'Celular não liga: o que fazer antes da assistência | IdeiasLab',
    'guia-chip-sem-sinal.html': 'Celular sem sinal: teste isto antes de trocar o chip | IdeiasLab',
    'guia-tela-preta.html': 'Tela preta: o que fazer antes de ir à assistência | IdeiasLab',
    'guia-trocar-tela.html': 'Trocar a tela do celular: como escolher e conferir | IdeiasLab',
    'guia-trocar-de-celular.html': 'Trocando de celular? Como passar tudo para o novo | IdeiasLab',
    'guia-whatsapp-sem-espaco.html': 'WhatsApp sem espaço: liberar sem perder conversas | IdeiasLab',
}

def consertar_titulos():
    for nome, novo in TITULOS.items():
        assert len(novo) <= 65, (nome, len(novo))
        t = ler(nome)
        m = re.search(r'<title>(.*?)</title>', t, re.S)
        velho = m.group(1)
        t = t.replace(f'<title>{velho}</title>', f'<title>{novo}</title>')
        t = re.sub(r'(<meta property="og:title" content=")' + re.escape(velho) + r'(")',
                   lambda x: x.group(1) + novo + x.group(2), t)
        gravar(nome, t)
        print('titulo:', nome, len(novo))

# ----------------------------------------------------------- 8) descricoes
DESCRICOES = {
    'buscar.html': 'Busca em dicas, curiosidades, glossário e guias: digite uma palavra e veja o resultado na hora.',
    'celular.html': 'Informações e testes do seu aparelho: marca, modelo, bateria e espaço, com o que conferir em cada parte.',
    'comprar-usado.html': 'Doze conferências para fazer antes de comprar um celular usado e não levar um problema para casa.',
    'diagnostico.html': 'Descubra o que fazer quando o celular está com problema: duas perguntas e as dicas certas para o seu caso.',
    'dica-da-semana.html': 'Uma dica curta por semana, com passo a passo simples, para aplicar no mesmo dia no seu celular Android.',
    'feedback.html': 'Envie sua sugestão, dúvida ou opinião sobre o IdeiasLab. Sua mensagem ajuda a melhorar os guias do site.',
    'feedbacks.html': 'Veja o que as pessoas disseram sobre o IdeiasLab e deixe também a sua opinião sobre os guias e as dicas.',
    'ferramentas.html': 'Diagnóstico, calculadora de bateria, gerador de senhas e testes do aparelho, tudo em uma página só.',
    'glossario.html': 'Termos de Android explicados de forma simples, com exemplos do dia a dia, para entender o que o celular diz.',
    'guias.html': 'Guias simples, médios e avançados sobre celular e Android, com passos, tempo, risco e o que fazer se der errado.',
    'novidades.html': 'O que mudou no IdeiasLab a cada versão, do Alpha ao Beta, com as melhorias de cada atualização do site.',
    'projetos.html': 'Projetos e estudos de tecnologia do IdeiasLab: root, custom ROM, kernel, APK e o que estou aprendendo.',
    'quiz.html': 'Quiz de celulares e tecnologia: dez perguntas por dia, iguais para todos, com sequência de dias.',
    'salvos.html': 'As dicas e os guias que você salvou neste aparelho, para abrir de novo mesmo sem internet.',
    'sobre.html': 'Sobre o IdeiasLab: quem faz o site, como os testes são feitos e o que você encontra em cada seção.',
    'temas.html': 'Escolha um assunto, como bateria, espaço ou segurança, e veja os guias e as páginas relacionados a ele.',
}

def consertar_descricoes():
    for nome, novo in DESCRICOES.items():
        assert 60 <= len(novo) <= 160, (nome, len(novo))
        t = ler(nome)
        t2 = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")',
                    lambda x: x.group(1) + novo + x.group(2), t, count=1)
        t2 = re.sub(r'(<meta\s+property="og:description"\s+content=")[^"]*(")',
                    lambda x: x.group(1) + novo + x.group(2), t2, count=1)
        t2 = re.sub(r'(<meta\s+name="twitter:description"\s+content=")[^"]*(")',
                    lambda x: x.group(1) + novo + x.group(2), t2, count=1)
        gravar(nome, t2)
        print('descricao:', nome, len(novo))

# ------------------------------------------------- 9) botoes de filtro
def consertar_botoes():
    n = 0
    for p in sorted(SITE.glob('*.html')):
        t = p.read_text(encoding='utf-8')
        t2 = t.replace('<button class="chip"', '<button type="button" class="chip"')
        if t2 != t:
            p.write_text(t2, encoding='utf-8')
            n += t2.count('<button type="button" class="chip"')
    print('botoes de filtro corrigidos:', n)

# ------------------------------------------------- 10) HowTo com name
def consertar_howto():
    n = 0
    for p in sorted(SITE.glob('guia-*.html')):
        t = p.read_text(encoding='utf-8')
        def troca(m):
            posicao, texto = m.group('pos'), m.group('text')
            curto = json.loads(texto).split('. ')[0].strip().strip('"')
            if len(curto) > 70:
                curto = curto[:67].rsplit(' ', 1)[0] + '…'
            return ('"@type": "HowToStep",\n   "position": %s,\n   "name": %s,\n   "text": %s'
                    % (posicao, json.dumps(curto, ensure_ascii=False), texto))
        t2 = re.sub(r'"@type": "HowToStep",\n\s*"position": (?P<pos>\d+),\n\s*"text": (?P<text>"(?:[^"\\]|\\.)*")',
                    troca, t)
        if t2 != t:
            p.write_text(t2, encoding='utf-8')
            n += 1
    print('guias com HowTo corrigido:', n)

if __name__ == '__main__':
    consertar_feed()
    consertar_novidades()
    consertar_sobre()
    consertar_compartilhar()
    consertar_titulos()
    consertar_descricoes()
    consertar_botoes()
    consertar_howto()
    print('feito')
