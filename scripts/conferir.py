#!/usr/bin/env python3
"""Confere se as paginas do site tem os campos basicos.

Rode antes de publicar:

    python3 scripts/conferir.py

Ele avisa se alguma pagina estiver sem titulo, descricao, endereco (canonical),
imagem de compartilhamento (og:image), twitter:card, idioma pt-BR, um h1,
ou sem apontar para estilo.min.css e site.min.js.
Devolve codigo 1 quando acha algum problema.
"""
import pathlib
import re
import sys

SITE = pathlib.Path(__file__).resolve().parent.parent

OBRIGATORIOS = [
    ('<title>', r'<title>\s*\S.*?</title>', 'titulo'),
    ('description', r'<meta\s+name="description"\s+content="[^"]+"', 'descricao'),
    ('canonical', r'<link\s+rel="canonical"\s+href="https://ideiaslab\.github\.io/[^"]*"', 'canonical'),
    ('og:image', r'<meta\s+property="og:image"\s+content="https://ideiaslab\.github\.io/og/[^"]+\.jpg"', 'og:image'),
    ('og:title', r'<meta\s+property="og:title"\s+content="[^"]+"', 'og:title'),
    ('twitter:card', r'<meta\s+name="twitter:card"\s+content="[^"]+"', 'twitter:card'),
    ('lang', r'<html\s+lang="pt-BR">', 'lang pt-BR'),
    ('h1', r'<h1[\s>]', 'h1'),
    ('estilo.min.css', r'href="/?estilo\.min\.css"', 'estilo.min.css'),
    ('site.min.js', r'src="/?site\.min\.js"', 'site.min.js'),
]


def main():
    problemas = []
    # ficheiro de verificacao do Google nao e uma pagina do site
    paginas = [p for p in sorted(SITE.glob('*.html')) if not p.name.startswith('google')]
    for p in paginas:
        t = p.read_text(encoding='utf-8')
        for _, padrao, nome in OBRIGATORIOS:
            if p.name == '404.html' and nome == 'site.min.js':
                continue
            if not re.search(padrao, t, re.S | re.I):
                problemas.append(f'{p.name}: falta {nome}')
        m = re.search(r'<meta\s+property="og:image"\s+content="https://ideiaslab\.github\.io/(og/[^"]+)"', t)
        if m and not (SITE / m.group(1)).exists():
            problemas.append(f'{p.name}: falta o arquivo {m.group(1)}')
        m = re.search(r'<link\s+rel="canonical"\s+href="https://ideiaslab\.github\.io/([^"]*)"', t)
        if m and p.name != '404.html':
            esperado = '' if p.name == 'index.html' else p.name
            if m.group(1) != esperado:
                problemas.append(f'{p.name}: canonical aponta para {m.group(1) or "a pagina inicial"}')
        # links internos quebrados (ignora links absolutos e os que comecam com /)
        for alvo in re.findall(r'href="([^"#?:]+)\.html(?:#[^"]*)?"', t):
            if alvo.startswith(('http', '/')):
                continue
            if not (SITE / (alvo + '.html')).exists():
                problemas.append(f'{p.name}: link quebrado para {alvo}.html')
    if problemas:
        print('Problemas encontrados (%d):' % len(problemas))
        for x in problemas:
            print('  -', x)
        sys.exit(1)
    print('Tudo certo: %d paginas conferidas.' % len(paginas))


if __name__ == '__main__':
    main()
