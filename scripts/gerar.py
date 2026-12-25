#!/usr/bin/env python3
"""Gera as partes repetidas do site IdeiasLab.

Rode depois de mudar páginas, dicas ou guias:

    python3 scripts/gerar.py

O que ele faz:
  * refaz o sitemap.xml com todas as páginas;
  * refaz a lista de arquivos e a versão do sw.js (site offline);
  * cria as imagens de compartilhamento og/*.jpg que faltam;
  * grava estilo.min.css e site.min.js e aponta as páginas para eles.

Os arquivos para editar à mão continuam sendo site/estilo.css e site/site.js.
Depois de editar, rode este script de novo.
"""
import datetime
import glob
import os
import pathlib
import re
import sys
import urllib.request

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITE = RAIZ
BASE = 'https://ideiaslab.github.io/'
HOJE = datetime.date.today().isoformat()
FONTES = {'Anton': 'https://raw.githubusercontent.com/google/fonts/main/ofl/anton/Anton-Regular.ttf',
          'SpaceGrotesk': 'https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/SpaceGrotesk%5Bwght%5D.ttf'}


def paginas():
    # os ficheiros google*.html sao de verificacao do Google, nao sao paginas do site
    return sorted(p.name for p in SITE.glob('*.html') if not p.name.startswith('google'))


def titulo(nome):
    m = re.search(r'<title>(.*?)(?: \| IdeiasLab)?</title>', (SITE / nome).read_text(encoding='utf-8'), re.S)
    return m.group(1).strip() if m else 'IdeiasLab'


# ---------- sitemap ----------
def ler_prioridades():
    arq = SITE / 'sitemap.xml'
    if not arq.exists():
        return {}
    t = arq.read_text(encoding='utf-8')
    achados = re.findall(r'<loc>%s(.*?)</loc>\s*<lastmod>(.*?)</lastmod>\s*<priority>(.*?)</priority>' % re.escape(BASE), t)
    return {link: (quando, prio) for link, quando, prio in achados}


def prioridade(link):
    if link == '':
        return '1'
    if link.startswith('guia-'):
        return '.8'
    if link.startswith('modelo-'):
        return '.7'
    if link in ('guias.html', 'comecar.html', 'mitos.html', 'comprar-usado.html', 'celular-novo.html', 'dica-da-semana.html'):
        return '.7'
    return '.6'


def sitemap():
    antigas = ler_prioridades()
    urls = ['']
    urls += [p for p in paginas() if p != '404.html']
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for link in sorted(set(urls)):
        dados = antigas.get(link)
        quando = dados[0] if dados else HOJE
        prio = dados[1] if dados else prioridade(link)
        linhas += ['  <url>', '    <loc>%s%s</loc>' % (BASE, link),
                   '    <lastmod>%s</lastmod>' % quando, '    <priority>%s</priority>' % prio, '  </url>']
    linhas.append('</urlset>')
    (SITE / 'sitemap.xml').write_text('\n'.join(linhas) + '\n', encoding='utf-8')
    print('sitemap.xml:', len(set(urls)), 'URLs')


# ---------- service worker ----------
def sw():
    versao = 'ideiaslab-' + datetime.datetime.now().strftime('%Y%m%d%H%M')
    arq = SITE / 'sw.js'
    t = arq.read_text(encoding='utf-8')
    t = re.sub(r"const VERSAO = '[^']*';", "const VERSAO = '%s';" % versao, t, count=1)
    arq.write_text(t, encoding='utf-8')
    print('sw.js:', versao)


# ---------- imagens de compartilhamento ----------
def fontes():
    pasta = pathlib.Path('/tmp/ideiaslab-fontes')
    pasta.mkdir(exist_ok=True)
    saida = {}
    for nome, url in FONTES.items():
        alvo = pasta / (nome + '.ttf')
        if not alvo.exists():
            try:
                urllib.request.urlretrieve(url, alvo)
            except Exception as erro:
                print('sem fonte', nome, erro)
                return None
        saida[nome] = str(alvo)
    return saida


ROT = {'index.html': 'DICAS E PROJETOS', '404.html': 'PÁGINA NÃO ENCONTRADA',
       'guias.html': 'GUIAS', 'glossario.html': 'GLOSSÁRIO', 'ferramentas.html': 'FERRAMENTAS',
       'quiz.html': 'QUIZ', 'novidades.html': 'NOVIDADES', 'sobre.html': 'SOBRE', 'projetos.html': 'PROJETOS',
       'buscar.html': 'BUSCAR', 'celular.html': 'MEU CELULAR', 'diagnostico.html': 'DIAGNÓSTICO',
       'linha-do-tempo.html': 'LINHA DO TEMPO', 'feedback.html': 'FEEDBACK', 'feedbacks.html': 'FEEDBACKS',
       'comecar.html': 'COMECE POR AQUI', 'salvos.html': 'MINHAS DICAS',
       'checklist-seguranca.html': 'SEGURANÇA', 'mitos.html': 'MITOS E VERDADES',
       'comprar-usado.html': 'ANTES DE COMPRAR', 'dica-da-semana.html': 'DICA DA SEMANA',
       'temas.html': 'TEMAS', 'tema-bateria.html': 'BATERIA E ENERGIA',
       'tema-espaco.html': 'ESPAÇO E VELOCIDADE', 'tema-seguranca.html': 'SEGURANÇA E BACKUP',
       'tema-sistema.html': 'SISTEMA E MANUTENÇÃO', 'tema-camera-tela.html': 'CÂMERA, TELA E ACESSÓRIOS',
       'guia-celular-esquentando.html': 'CELULAR ESQUENTANDO', 'guia-celular-lento.html': 'CELULAR LENTO',
       'guia-wifi-nao-conecta.html': 'WI-FI NÃO CONECTA', 'guia-som-baixo.html': 'SOM BAIXO',
       'guia-notificacoes-nao-chegam.html': 'NOTIFICAÇÕES NÃO CHEGAM'}


def og():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print('PIL não instalada: imagens og não foram geradas')
        return
    f = fontes()
    if not f:
        return
    W, H = 1200, 630

    def fonte(caminho, t, eixo=None):
        ft = ImageFont.truetype(caminho, t)
        if eixo:
            try:
                ft.set_variation_by_axes([eixo])
            except Exception:
                pass
        return ft

    def quebrar(d, txt, ft, larg):
        linhas, at = [], ''
        for p in txt.split():
            s = (at + ' ' + p).strip()
            if d.textlength(s, font=ft) > larg and at:
                linhas.append(at)
                at = p
            else:
                at = s
        if at:
            linhas.append(at)
        return linhas

    faltando = [p for p in paginas() if not (SITE / 'og' / p.replace('.html', '.jpg')).exists()]
    for nome in faltando:
        t = titulo(nome)
        img = Image.new('RGB', (W, H), '#13141b')
        d = ImageDraw.Draw(img, 'RGBA')
        for x in range(0, W, 90):
            d.line([(x, 0), (x, H)], fill=(255, 255, 255, 12))
        for y in range(0, H, 90):
            d.line([(0, y), (W, y)], fill=(255, 255, 255, 12))
        grad = Image.new('L', (W, H), 0)
        gd = ImageDraw.Draw(grad)
        for i in range(H):
            gd.line([(0, i), (W, i)], fill=int(60 * (1 - i / H)))
        img.paste(Image.new('RGB', (W, H), '#1b2147'), (0, 0), grad)
        d = ImageDraw.Draw(img, 'RGBA')
        logo = fonte(f['SpaceGrotesk'], 54, 700)
        d.text((80, 60), 'Ideias', font=logo, fill='#f5f7fb')
        w = d.textlength('Ideias', font=logo)
        d.rounded_rectangle([80 + w + 6, 54, 80 + w + 124, 54 + 68], radius=11, fill='#ffd84a')
        d.text((80 + w + 26, 60), 'Lab', font=logo, fill='#16202e')
        rotulo = ROT.get(nome) or ('CELULAR' if nome.startswith('modelo-') else 'GUIA')
        d.text((80, 210), rotulo, font=fonte(f['SpaceGrotesk'], 30, 700), fill='#ffd84a')
        ft = fonte(f['Anton'], 104)
        linhas = quebrar(d, t.upper(), ft, W - 160)
        if len(linhas) > 3:
            ft = fonte(f['Anton'], 84)
            linhas = quebrar(d, t.upper(), ft, W - 160)
        y = 268
        for l in linhas[:3]:
            d.text((80, y), l, font=ft, fill='#ffffff')
            y += int(ft.size * 1.1)
        d.rectangle([80, H - 150, 250, H - 140], fill='#ffd84a')
        d.text((80, H - 120), 'ideiaslab.github.io', font=fonte(f['SpaceGrotesk'], 30, 500), fill='#c5c9da')
        img.save(SITE / 'og' / nome.replace('.html', '.jpg'), 'JPEG', quality=78, optimize=True)
        print('og:', nome)


# ---------- versões comprimidas ----------
def tira_comentarios_css(t):
    saida, i, n = [], 0, len(t)
    while i < n:
        c = t[i]
        if c == '/' and t[i:i + 2] == '/*':
            j = t.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        saida.append(c)
        i += 1
    return ''.join(saida)


def aperta_css(t):
    t = tira_comentarios_css(t)
    saida, i, n, aspas = [], 0, len(t), None
    ultimo_espaco = False
    while i < n:
        c = t[i]
        if aspas:
            saida.append(c)
            if c == aspas and t[i - 1] != '\\':
                aspas = None
            i += 1
            continue
        if c in '"\'':
            aspas = c
            saida.append(c)
            ultimo_espaco = False
        elif c in ' \t\r\n':
            if not ultimo_espaco:
                saida.append(' ')
                ultimo_espaco = True
        else:
            if ultimo_espaco and saida and saida[-1] in '{};,':
                saida.pop()
            saida.append(c)
            ultimo_espaco = False
            if c in '{};,':
                pass
        i += 1
    t = ''.join(saida)
    t = re.sub(r'\s*([{};,])\s*', r'\1', t)
    t = re.sub(r':\s+', ':', t)
    return t.strip()


def aperta_js(t):
    if '`' in t:
        return t
    saida, dentro = [], False
    for linha in t.split('\n'):
        s = linha.strip()
        if dentro:
            if s.endswith('*/') or '*/' in s:
                dentro = False
            continue
        if s.startswith('/*'):
            if '*/' not in s:
                dentro = True
            continue
        if s.startswith('//'):
            continue
        if not s:
            continue
        saida.append(s)
    return '\n'.join(saida) + '\n'


def minificar():
    css = (SITE / 'estilo.css').read_text(encoding='utf-8')
    novo_css = aperta_css(css)
    (SITE / 'estilo.min.css').write_text(novo_css, encoding='utf-8')
    js = (SITE / 'site.js').read_text(encoding='utf-8')
    novo_js = aperta_js(js)
    (SITE / 'site.min.js').write_text(novo_js, encoding='utf-8')
    for p in SITE.glob('*.html'):
        t = p.read_text(encoding='utf-8')
        novo = t.replace('href="estilo.css"', 'href="estilo.min.css"').replace('src="site.js"', 'src="site.min.js"')
        if novo != t:
            p.write_text(novo, encoding='utf-8')
    print('estilo.css %d -> %d bytes' % (len(css.encode()), len(novo_css.encode())))
    print('site.js %d -> %d bytes' % (len(js.encode()), len(novo_js.encode())))


def versao_json():
    js = (SITE / 'site.js').read_text(encoding='utf-8')
    m = re.search(r"IDEIASLAB_VERSAO = '([^']+)'", js)
    if not m:
        print('versao.json: versao nao encontrada em site.js')
        return
    (SITE / 'versao.json').write_text('{\n "versao": "%s"\n}\n' % m.group(1), encoding='utf-8')
    print('versao.json:', m.group(1))


# ---------- indice de busca no texto dos guias ----------
def indice_busca():
    """Grava busca.json com o texto dos passos de cada guia (usado por buscar.html)."""
    import html
    import json
    itens = {}
    for p in sorted(SITE.glob('guia-*.html')):
        t = p.read_text(encoding='utf-8')
        m = re.search(r'<article class="cartao guia">(.*?)</article>', t, re.S)
        if not m:
            continue
        texto = re.sub(r'<[^>]+>', ' ', m.group(1))
        texto = ' '.join(html.unescape(texto).split())
        itens[p.name] = texto
    (SITE / 'busca.json').write_text(json.dumps(itens, ensure_ascii=False, indent=' '), encoding='utf-8')
    print('busca.json:', len(itens), 'guias')


def dados_json():
    """Refaz dados.json com o titulo e a descricao de cada pagina (usado por buscar.html)."""
    import json
    import html
    fora = {'404.html', 'index.html', 'guias.html', 'glossario.html'}
    paginas_lista = []
    for p in paginas():
        if p in fora or p.startswith('guia-'):
            continue
        t = (SITE / p).read_text(encoding='utf-8')
        m = re.search(r'<meta name="description" content="([^"]*)"', t)
        texto = html.unescape(m.group(1)).strip() if m else ''
        if not texto:
            continue
        if p.startswith('tema'):
            tipo = 'Tema'
        elif p.startswith('marca'):
            tipo = 'Marca'
        elif p.startswith('modelo'):
            tipo = 'Modelo'
        else:
            tipo = 'Página'
        paginas_lista.append({'tipo': tipo, 'titulo': titulo(p), 'texto': texto, 'link': p})
    dados = {'sobre': 'Índice de páginas do site para a busca.', 'paginas': paginas_lista}
    (SITE / 'dados.json').write_text(json.dumps(dados, ensure_ascii=False, indent=' '), encoding='utf-8')
    print('dados.json:', len(paginas_lista), 'paginas')


def arquivos_json():
    """Grava arquivos.json: a lista dos ficheiros do site que o app guarda dentro de si.

    O app Android usa este ficheiro para duas coisas: copiar as paginas para dentro do
    APK e saber, quando tem internet, se o site tem conteudo mais novo.
    """
    import json
    lista = []
    for p in sorted(SITE.glob('*.html')):
        if p.name.startswith('google'):
            continue
        lista.append(p.name)
    for nome in ('estilo.min.css', 'site.min.js', 'feedback-config.js',
                 'dados.json', 'busca.json', 'versao.json', 'manifest.webmanifest',
                 'feed.xml', 'og-image.jpg'):
        if (SITE / nome).exists():
            lista.append(nome)
    lista += sorted(p.name for p in SITE.glob('icon-*.png'))
    for pasta in ('img',):
        d = SITE / pasta
        if d.is_dir():
            lista += [pasta + '/' + p.name for p in sorted(d.iterdir()) if p.is_file()]
    js = (SITE / 'site.js').read_text(encoding='utf-8')
    m = re.search(r"IDEIASLAB_VERSAO = '([^']+)'", js)
    dados = {'versao': m.group(1) if m else '',
             'atualizado': datetime.datetime.now().strftime('%Y%m%d%H%M%S'),
             'arquivos': lista}
    (SITE / 'arquivos.json').write_text(json.dumps(dados, ensure_ascii=False, indent=' '), encoding='utf-8')
    print('arquivos.json:', len(lista), 'ficheiros')


def main():
    sitemap()
    og()
    versao_json()
    minificar()
    indice_busca()
    dados_json()
    sw()
    arquivos_json()


if __name__ == '__main__':
    main()
