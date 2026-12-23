#!/usr/bin/env python3
"""Cria as 12 paginas novas do IdeiasLab (7 guias, 4 paginas de decisao e a FAQ).

Rode uma vez:  python3 scripts/novos_conteudos.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib_pagina as L  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent

META_LD = ('{\n'
           ' "@context": "https://schema.org",\n'
           ' "@type": "HowTo",\n'
           ' "name": %s,\n'
           ' "description": %s,\n'
           ' "inLanguage": "pt-BR",\n'
           ' "totalTime": "PT%sM",\n'
           ' "author": {"@type": "Person", "name": "Lincoln Bryan", "url": "https://ideiaslab.github.io/sobre.html"},\n'
           ' "step": [\n%s\n ]\n}\n')

NIVEL = {'simples': 'Simples', 'medio': 'Médio', 'avancado': 'Avançado'}
RISCO = {'seguro': 'baixo', 'medio': 'médio', 'alto': 'alto'}


def aspas(t):
    return json.dumps(t, ensure_ascii=False)


def nome_passo(t):
    nome = t.split('. ')[0].split('? ')[0].split('! ')[0].strip()
    if len(nome) > 60:
        nome = nome[:57].rsplit(' ', 1)[0] + '...'
    return nome


def ld_guia(titulo, resumo, minutos, passos):
    itens = ',\n'.join(
        '  {\n   "@type": "HowToStep",\n   "position": %d,\n   "name": %s,\n   "text": %s\n  }'
        % (i + 1, aspas(nome_passo(p)), aspas(p)) for i, p in enumerate(passos))
    return '<script type="application/ld+json">\n' + META_LD % (
        aspas(titulo), aspas(resumo), minutos, itens) + '</script>'


def guia(slug, titulo, resumo, rapida, nivel, minutos, risco, ambiente,
         ferramentas, pare, passos, aviso, nao_resolveu, proximo=None):
    corpo = ['    <div class="hero">',
             '      <h1>%s</h1>' % L.esc(titulo),
             '      <p>%s</p>' % L.esc(resumo),
             '      <div class="guia-meta"><span>Nível: <b class="nivel nivel-%s">%s</b></span>'
             '<span>Tempo: %s min</span><span class="risco-%s">Risco: %s</span>'
             '<span>Funciona em: %s</span><span>Revisado em dez/2026</span></div>'
             % (nivel, NIVEL[nivel], minutos, risco, RISCO[risco], L.esc(ambiente)),
             '    </div>',
             '    <div class="resposta-rapida"><b>Resposta rápida</b><p>%s</p></div>' % L.esc(rapida),
             '    <article class="cartao guia">',
             '      <h2 class="oculto">Passo a passo</h2>',
             '      <div class="guia-pre">',
             '        <div class="ferramentas"><b><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94z"/></svg>Ferramentas</b><ul>%s</ul></div>'
             % ''.join('<li><span>%s</span></li>' % L.esc(x) for x in ferramentas),
             '        <div class="pare-se"><b><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l9.5 17H2.5z"/><path d="M12 9v5M12 17h.01"/></svg>Pare se…</b><ul>%s</ul></div>'
             % ''.join('<li><span>%s</span></li>' % L.esc(x) for x in pare),
             '      </div>',
             '      <ol>']
    corpo += ['        <li><span>%s</span></li>' % L.esc(p) for p in passos]
    corpo += ['      </ol>',
              '      <div class="guia-ajudou"><b>Resolveu?</b><span>Manda para quem está com o mesmo problema.</span></div>',
              '    </article>',
              '    <p class="aviso">%s</p>' % L.esc(aviso)]
    if nao_resolveu:
        corpo.append('    <div class="nao-resolveu"><b>Não resolveu?</b><p>Veja também:</p><ul>%s</ul></div>'
                     % ''.join('<li><a href="%s">%s</a></li>' % (u, L.esc(t)) for u, t in nao_resolveu))
    corpo.append('    <div class="guia-fim"><a class="botao-sec" href="guias.html">Ver todos os guias</a></div>')
    if proximo:
        corpo.append('    <a class="guia-proximo" href="%s"><small>Próximo guia</small><b>%s</b></a>'
                     % (proximo[0], L.esc(proximo[1])))
    corpo.append('    <a class="voltar" href="guias.html">← Ver todos os guias</a>')
    return L.montar(slug, titulo, resumo, '\n'.join(corpo) + '\n',
                    ld_guia(titulo, resumo, minutos, passos))


def pagina(slug, titulo, resumo, secoes, extra_head=''):
    return L.montar_pagina(slug, titulo, resumo, secoes)


# ---------------------------------------------------------------- guias
G1 = guia(
    'guia-gps-nao-localiza.html',
    'GPS não localiza: o que testar',
    'O mapa fica parado ou mostra outro lugar? Teste ajuste, permissão, calibrar e sinal aberto, nesta ordem.',
    'Quase sempre é ajuste: localização em modo econômico, permissão do app ou bússola descalibrada. Só depois de tudo isso pense em antena.',
    'simples', 10, 'seguro', 'Android e iPhone',
    ['Celular com bateria.', 'App de mapas atualizado.', 'Um lugar com céu aberto para o teste final.'],
    ['O mapa mostrar o lugar certo e só demorar: isso é sinal fraco, não defeito.'],
    ['Ligue a localização e escolha a precisão alta. Em Android: Configurações, Localização, Serviços de localização. No iPhone: Ajustes, Privacidade, Serviços de Localização.',
     'Confira se o modo de economia de bateria está ligado. Ele reduz o uso do GPS e deixa o mapa parado.',
     'Abra o app de mapas e veja a permissão: escolha “Permitir o tempo todo” ou “Sempre”. Com “Só ao usar”, o app pode parar de seguir você.',
     'Calibre a bússola. No Google Maps, toque no ponto azul e depois em “Calibrar bússola”; gire o celular em forma de 8 no ar.',
     'Ative data, hora e fuso automáticos. Hora errada quebra a localização de vários apps.',
     'Vá a um lugar aberto, longe de prédios, e espere um minuto parado. O primeiro sinal pode demorar.',
     'Teste um segundo app de mapas. Se um funciona e o outro não, o problema é o app, não o GPS.',
     'Reinicie o celular e repita o teste no lugar aberto.',
     'Se nem no céu aberto o ponto aparece, pode ser a antena. Procure a assistência e mostre o teste que você fez.'],
    'Dentro de casa o GPS sempre falha um pouco. Paredes e telhado atrapalham o sinal. Teste na rua antes de falar em defeito.',
    [('guia-dados-moveis-sem-internet.html', 'Dados móveis não funcionam'),
     ('guia-data-e-hora-erradas.html', 'Data e hora erradas')],
    ('guia-data-e-hora-erradas.html', 'Data e hora erradas'))

G2 = guia(
    'guia-tela-apaga-na-chamada.html',
    'A tela apaga na chamada',
    'A tela fica preta quando você encosta o celular no ouvido e não volta? Veja o sensor de proximidade.',
    'O sensor de proximidade apaga a tela de propósito, para o rosto não tocar em nada. O problema é quando ele não acende de novo ou apaga sem motivo.',
    'simples', 6, 'seguro', 'Android e iPhone',
    ['Celular.', 'Um pano seco.', 'Ferramentas do site (teste de sensores).'],
    ['A tela ficar preta e o celular esquentar ou não responder a nada: reinicie segurando o botão de ligar.'],
    ['Olhe a parte de cima da tela: película, capa ou suporte podem cobrir o sensor.',
     'Limpe a região do alto-falante com pano seco. Gordura e poeira enganam o sensor.',
     'Faça uma chamada para o seu próprio número de outra linha e afaste o celular do ouvido. A tela deve acender.',
     'Abra o teste de sensores das Ferramentas do site e veja se o valor muda quando você tapa a parte de cima.',
     'Desligue a proteção contra toque acidental, se o seu aparelho tiver essa opção. Ela usa o mesmo sensor.',
     'Reinicie o celular e repita a chamada.',
     'Se o sensor não muda no teste, é peça ou encaixe da tela. Procure a assistência e mostre o resultado do teste.'],
    'Não cubra a parte de cima da tela com fita, adesivo ou suporte de carro. O sensor precisa dessa janela livre.',
    [('guia-touch-nao-funciona.html', 'Touch não funciona'),
     ('guia-tela-preta.html', 'Celular com tela preta')],
    ('guia-touch-nao-funciona.html', 'Touch não funciona'))

G3 = guia(
    'guia-fone-de-ouvido-nao-funciona.html',
    'Fone de ouvido não funciona',
    'O som sai pelo alto-falante, só um lado toca ou o fone não é reconhecido? Teste do mais simples ao mais fundo.',
    'Separe três testes: o fone em outro aparelho, outro fone no seu celular e a saída de áudio escolhida. Eles mostram onde está o defeito.',
    'simples', 8, 'seguro', 'Android e iPhone',
    ['O fone com defeito.', 'Outro fone que você saiba que funciona.', 'Escova seca de cerdas macias.'],
    ['O conector estiver molhado, com ferrugem ou torto: não force nada e procure assistência.'],
    ['Teste o fone em outro celular ou no computador. Se falhar lá também, o defeito é do fone.',
     'Teste outro fone no seu celular. Se funcionar, o problema era o primeiro fone.',
     'Olhe dentro do conector com uma lanterna. Poeira e fiapo de bolso atrapalham o encaixe.',
     'Limpe com escova seca, sem metal e sem álcool. Nunca use agulha ou palito dentro do conector.',
     'No Bluetooth, esqueça o aparelho na lista e pareie de novo. Fone pareado duas vezes costuma falhar.',
     'Com o fone ligado, veja o ícone de saída de áudio e escolha o fone. O som pode estar indo para a caixa Bluetooth.',
     'Desligue o modo mono e efeitos de áudio nos ajustes de som. Eles mudam o som e parecem defeito.',
     'Reinicie o celular. Se o fone só falha em um app, o problema é o app: teste em outro.'],
    'Fone com microfone tem quatro divisões no plugue. Fone de três divisões pode não funcionar em alguns aparelhos, e isso não é defeito do celular.',
    [('guia-som-baixo.html', 'Som baixo no celular'),
     ('guia-bluetooth-nao-conecta.html', 'Bluetooth não conecta')],
    ('guia-som-baixo.html', 'Som baixo no celular'))

G4 = guia(
    'guia-celular-nao-conecta-ao-computador.html',
    'Celular não conecta ao computador',
    'O computador não vê o celular, ou só carrega? Teste cabo, porta, modo USB e driver antes de desistir.',
    'Na maioria dos casos é o cabo: muitos cabos só carregam e não passam dados. Teste com um cabo de dados antes de qualquer coisa.',
    'medio', 12, 'seguro', 'Android e Windows, macOS e Linux',
    ['Cabo USB de dados.', 'Computador com porta USB que funciona.', 'Celular desbloqueado.'],
    ['A porta do celular estiver solta, torta ou com cheiro de queimado: pare e procure assistência.'],
    ['Use um cabo de dados. Cabo fino, de brinde, muitas vezes só carrega.',
     'Troque a porta do computador e evite hub ou extensão. Ligue direto.',
     'Desbloqueie a tela do celular. Sem desbloquear, muitos aparelhos não mostram os arquivos.',
     'Abra o aviso de USB na tela e escolha “Transferir arquivos” ou “MTP”. Em “Só carregar”, o computador não vê nada.',
     'Teste outro celular no mesmo cabo e na mesma porta. Isso separa cabo, porta e celular.',
     'No Windows, abra o Gerenciador de dispositivos e veja se aparece um item com aviso amarelo.',
     'Instale ou atualize o driver do fabricante. Samsung, Motorola e Xiaomi têm programa próprio para o computador.',
     'Se o computador ainda não vê, ative a depuração USB nas opções do desenvolvedor e teste de novo.',
     'Por último, teste em outro computador. Se funcionar lá, o problema é o primeiro computador.'],
    'Não use aplicativo desconhecido que pede para instalar driver. Driver vem do site do fabricante do celular ou do sistema.',
    [('guia-adb.html', 'Conectar com ADB'),
     ('guia-carregador-carrega-devagar.html', 'Carregador carrega devagar')],
    ('guia-adb.html', 'Conectar com ADB'))

G5 = guia(
    'guia-chip-pin-e-puk.html',
    'Chip bloqueado: PIN e PUK',
    'O chip pediu PUK e o celular ficou sem sinal? Veja como usar o código certo e o que fazer se o chip bloquear.',
    'O PIN tem 3 tentativas. Depois disso o aparelho pede o PUK, que tem 10 tentativas. Use o PUK da embalagem do chip ou peça à operadora.',
    'simples', 7, 'seguro', 'Qualquer celular com chip',
    ['Embalagem do chip ou app da operadora.', 'Documento do titular da linha.', 'Um telefone para ligar para a operadora.'],
    ['Você não achar o PUK: não tente números. Cada erro aproxima o bloqueio definitivo.'],
    ['Pare de digitar o PIN. Depois de três erros, o chip pede PUK.',
     'Procure o PUK na embalagem do chip, na nota ou no app da operadora. Ele tem 8 números.',
     'Se não achar, ligue para a operadora com o CPF do titular. O atendimento informa o PUK.',
     'Digite o PUK quando o celular pedir. Ele não é o PIN novo.',
     'O aparelho vai pedir para criar um PIN novo. Anote em lugar seguro.',
     'Confira se o sinal voltou e faça uma chamada de teste.',
     'Se você errou o PUK dez vezes, o chip bloqueia de vez. Peça um chip novo na loja da operadora.'],
    'Ninguém da operadora pede o PUK por mensagem ou ligação. Isso é golpe. Só digite o código na tela do celular.',
    [('guia-chip-sem-sinal.html', 'Celular sem sinal'),
     ('guia-esqueci-senha-celular.html', 'Esqueci a senha do celular')],
    ('guia-chip-sem-sinal.html', 'Celular sem sinal'))

G6 = guia(
    'guia-data-e-hora-erradas.html',
    'Data e hora erradas no celular',
    'Relógio atrasado, adiantado ou voltando sozinho? Isso quebra banco, Wi-Fi e atualização. Veja como corrigir.',
    'Ligue a data e a hora automáticas e escolha o fuso certo. Se voltar a errar, o problema é a rede ou a bateria interna.',
    'simples', 6, 'seguro', 'Android e iPhone',
    ['Celular.', 'Conexão com a internet.'],
    ['A data voltar ao ano de fábrica toda vez que desliga: pode ser a bateria interna do relógio.'],
    ['Abra Configurações, Sistema, Data e hora. No iPhone: Ajustes, Geral, Data e Hora.',
     'Ligue “Data e hora automáticas” e “Fuso horário automático”.',
     'Confira se o fuso escolhido é o do seu estado. Fuso errado muda a hora em uma hora.',
     'Reinicie o celular e veja se a hora se mantém.',
     'Se a hora volta a errar, conecte-se a outra rede Wi-Fi. A hora vem da operadora ou da internet.',
     'Sem rede, acerte a hora à mão. Só assim o banco e os sites vão abrir.',
     'Se mesmo assim a hora se perde ao desligar, procure assistência e fale da bateria interna do relógio.'],
    'Site de banco e de compra pode recusar a conexão com hora errada. Acertar o relógio resolve mais casos do que parece.',
    [('guia-gps-nao-localiza.html', 'GPS não localiza'),
     ('guia-play-store-nao-baixa.html', 'Play Store não baixa apps')],
    ('guia-gps-nao-localiza.html', 'GPS não localiza'))

G7 = guia(
    'guia-celular-caiu.html',
    'Celular caiu: o que conferir',
    'Caiu no chão e você não sabe se quebrou? Faça estes testes na ordem e salve o backup antes de tudo.',
    'Primeiro faça backup. Depois teste tela, som, câmera, chip, Wi-Fi e carregamento. Assim você descobre o que quebrou e não perde os dados.',
    'simples', 10, 'seguro', 'Android e iPhone',
    ['Celular que caiu.', 'Carregador.', 'Fone para testar o som.', 'Outro aparelho para ligar no chip.'],
    ['O aparelho esquentar, cheirar a queimado ou a traseira estiver estufada: desligue e não carregue.'],
    ['Não ligue o celular se a tela quebrou e há cheiro de queimado. Leve à assistência.',
     'Faça backup das fotos e dos contatos agora, enquanto ele liga.',
     'Teste o touch em toda a tela, inclusive nos cantos. Um ponto morto é defeito na tela.',
     'Teste o som: toque uma música e faça uma chamada. Alto-falante e microfone são peças diferentes.',
     'Abra a câmera e tire uma foto com cada lente, se o aparelho tiver mais de uma.',
     'Ligue o carregador e veja se a carga sobe. Balance o cabo para testar a porta.',
     'Teste o chip em outro celular. Se o sinal falhar, pode ser a bandeja ou a antena.',
     'Teste Wi-Fi, Bluetooth e o sensor de proximidade com o teste das Ferramentas.',
     'Anote o que falhou e peça um orçamento. Compare com o preço de um aparelho novo antes de decidir.'],
    'Não abra o aparelho para ver o estrago. Um risco na bateria pode causar incêndio.',
    [('quanto-custa-conserto.html', 'Quanto custa o conserto'),
     ('consertar-ou-trocar-de-celular.html', 'Consertar ou trocar de celular'),
     ('guia-trocar-tela.html', 'Trocar a tela')],
    ('quanto-custa-conserto.html', 'Quanto custa o conserto'))


# ---------------------------------------------------------------- paginas
SECOES_CONSERTAR = [
    ('A conta que resolve a dúvida', '''
<div class="cartao"><p>Some o conserto e compare com o preço de um aparelho novo da mesma faixa:</p><ul>
<li><b>Conserto até 40% do preço de um novo:</b> conserte. Ainda vale a pena.</li>
<li><b>Conserto entre 40% e 60%:</b> depende. Só conserte se o aparelho estiver bom no resto.</li>
<li><b>Conserto acima de 60%:</b> troque. Você paga quase um aparelho novo e fica com um velho.</li>
</ul><p>Some também o tempo sem celular e o risco de o conserto não ficar bom.</p></div>'''),
    ('O que pesa na decisão', '''
<div class="cartao"><ul>
<li><b>Anos de atualização:</b> se o aparelho já não recebe atualização, o conserto dura menos.</li>
<li><b>Bateria:</b> trocar a bateria é barato e devolve um ou dois anos de uso.</li>
<li><b>Tela:</b> é a peça mais cara. Em aparelho de entrada, a tela pode custar metade do preço do celular.</li>
<li><b>Água:</b> aparelho que caiu na água costuma voltar a falhar. Prefira trocar.</li>
<li><b>Dados:</b> faça backup antes de qualquer decisão. Conserto pode apagar tudo.</li>
</ul></div>'''),
    ('Caminhos', '''
<div class="cartao"><ul>
<li><a href="quanto-custa-conserto.html">Quanto custa o conserto</a></li>
<li><a href="guia-trocar-tela.html">Trocar a tela</a></li>
<li><a href="comprar-celular-por-preco.html">Celular por faixa de preço</a></li>
<li><a href="comprar-usado.html">Comprar celular usado</a></li>
</ul></div>'''),
]

SECOES_MARCAS = [
    ('O que muda entre as três', '''
<div class="cartao"><ul>
<li><b>Samsung:</b> One UI tem mais recursos e mais apps próprios. Atualização longa nos modelos mais caros. Assistência espalhada pelo país.</li>
<li><b>Xiaomi, Redmi e POCO:</b> HyperOS e MIUI têm bom preço por peça. O sistema fecha apps para poupar bateria, e isso atrapalha notificação.</li>
<li><b>Motorola:</b> sistema perto do Android puro, leve em aparelho de entrada. Menos recursos próprios e atualização mais curta nos modelos baratos.</li>
</ul></div>'''),
    ('Compare por uso', '''
<div class="cartao"><ul>
<li><b>Quer atualização por muitos anos:</b> Samsung da faixa média para cima.</li>
<li><b>Quer o menor preço com tela boa:</b> Xiaomi e POCO.</li>
<li><b>Quer sistema simples e leve:</b> Motorola.</li>
<li><b>Quer assistência perto de casa:</b> veja a marca que tem loja na sua cidade antes de escolher.</li>
</ul></div>'''),
    ('Páginas de cada marca', '''
<div class="cartao"><ul>
<li><a href="marca-samsung.html">Samsung: One UI e bateria</a></li>
<li><a href="marca-xiaomi.html">Xiaomi, Redmi e POCO</a></li>
<li><a href="marca-motorola.html">Motorola e os gestos Moto</a></li>
<li><a href="comprar-celular-por-preco.html">O que esperar em cada faixa de preço</a></li>
</ul></div>'''),
]

SECOES_CUSTO = [
    ('Faixas de preço no Brasil', '''
<p class="aviso">Valores aproximados de dezembro de 2026, para peça comum com mão de obra. O preço muda por cidade, modelo e marca. Peça sempre dois orçamentos.</p>
<div class="tabela-rolagem"><table class="tabela">
<thead><tr><th>Conserto</th><th>Faixa comum</th><th>Vale a pena quando</th></tr></thead>
<tbody>
<tr><td>Tela simples (aparelho de entrada)</td><td>R$ 150 a R$ 350</td><td>O resto do aparelho está bom.</td></tr>
<tr><td>Tela OLED (faixa média)</td><td>R$ 350 a R$ 800</td><td>O aparelho ainda recebe atualização.</td></tr>
<tr><td>Tela de topo de linha</td><td>R$ 800 a R$ 2.000</td><td>Só se o aparelho for recente.</td></tr>
<tr><td>Bateria</td><td>R$ 80 a R$ 250</td><td>Quase sempre. É o conserto que mais compensa.</td></tr>
<tr><td>Conector de carga</td><td>R$ 80 a R$ 200</td><td>Quando o cabo já foi testado.</td></tr>
<tr><td>Câmera traseira</td><td>R$ 120 a R$ 500</td><td>Se a foto é importante para você.</td></tr>
<tr><td>Alto-falante ou microfone</td><td>R$ 80 a R$ 200</td><td>Quando o teste mostra a peça com defeito.</td></tr>
<tr><td>Tampa traseira</td><td>R$ 100 a R$ 300</td><td>Só por estética ou se a tampa soltou.</td></tr>
</tbody></table></div>'''),
    ('Antes de pagar', '''
<div class="cartao"><ul>
<li>Peça o orçamento por escrito, com o nome da peça.</li>
<li>Pergunte se a peça é original, compatível ou recondicionada.</li>
<li>Confirme a garantia do serviço. Três meses é o mínimo comum.</li>
<li>Faça backup. Conserto pode apagar os dados.</li>
<li>Teste tudo na frente do técnico antes de pagar.</li>
</ul></div>'''),
]

SECOES_ACESSORIOS = [
    ('Vale a pena', '''
<div class="cartao"><ul>
<li><b>Carregador do fabricante ou de marca conhecida:</b> entrega a carga prometida e não esquenta demais.</li>
<li><b>Cabo de dados de boa qualidade:</b> serve para carga rápida e para passar arquivos.</li>
<li><b>Capa com borda alta:</b> protege a tela em queda de lado, que é a mais comum.</li>
<li><b>Película de vidro:</b> barata e troca um risco na tela por um risco no vidro.</li>
<li><b>Suporte de carro com trava:</b> evita queda e multa por celular na mão.</li>
</ul></div>'''),
    ('Não vale a pena', '''
<div class="cartao"><ul>
<li><b>Carregador sem marca e muito barato:</b> pode queimar a placa do celular.</li>
<li><b>Cabo de R$ 5:</b> costuma só carregar devagar e solta o encaixe.</li>
<li><b>Película que promete “blindagem”:</b> nenhuma película impede a tela de quebrar em queda forte.</li>
<li><b>Capa que tampa o sensor de proximidade:</b> faz a tela apagar na chamada.</li>
<li><b>Limpa-contato e álcool no alto-falante:</b> empurram sujeira para dentro.</li>
</ul></div>'''),
    ('Como escolher', '''
<div class="cartao"><ul>
<li>Veja a potência do carregador e se o celular aceita aquela carga.</li>
<li>Prefira cabo com reforço no encaixe. Ele dura mais.</li>
<li>Confira se a capa deixa livre a câmera, o sensor e a entrada de carga.</li>
<li>Guarde a nota. Acessório também tem garantia.</li>
</ul></div>'''),
]

PERGUNTAS = [
    ('Meu celular está lento. O que faço primeiro?',
     'Reinicie o aparelho e veja o espaço livre. Com menos de 10% de espaço, o Android fica lento de verdade. Depois veja os apps que rodam sozinhos. O guia de celular lento mostra a ordem certa.'),
    ('Celular molhado pode carregar?',
     'Não. Desligue e não coloque no carregador. Água e energia juntas queimam a placa. Espere secar e procure assistência. Arroz não resolve.'),
    ('Preciso carregar a bateria até 100%?',
     'Não. Bateria de lítio vive melhor entre 20% e 85%. Carregar a noite toda não quebra, mas manter em 100% o tempo todo gasta a bateria mais rápido.'),
    ('Como sei se o problema é o celular ou a operadora?',
     'Coloque o seu chip em outro celular. Se o problema continuar, é a linha ou a operadora. Se sumir, é o seu aparelho.'),
    ('Apagar o cache resolve?',
     'Às vezes. Cache grande atrapalha, mas apagar cache não libera muito espaço e não conserta app quebrado. Para isso, limpe os dados do app ou reinstale.'),
    ('Vale a pena instalar app de limpeza?',
     'Não. O próprio Android já limpa cache e memória. App de limpeza costuma mostrar anúncio e gastar bateria.'),
    ('Meu celular esquenta. É defeito?',
     'Esquentar ao jogar ou carregar é normal. Esquentar parado, sem uso, é sinal de app preso ou bateria com problema.'),
    ('Posso usar qualquer carregador?',
     'Pode usar carregador de marca conhecida com a mesma voltagem. Carregador sem marca, muito barato, pode danificar a placa.'),
    ('Quanto tempo dura um celular?',
     'De três a cinco anos, se a bateria for trocada e o aparelho receber atualização. Sem atualização, dois a três anos com segurança.'),
    ('Preciso de antivírus no celular?',
     'Não para uso comum. Instale app só da Play Store e revise as permissões. Isso protege mais que qualquer antivírus.'),
]


def faq_ld():
    itens = ',\n'.join(
        '  {\n   "@type": "Question",\n   "name": %s,\n   "acceptedAnswer": {"@type": "Answer", "text": %s}\n  }'
        % (aspas(p), aspas(r)) for p, r in PERGUNTAS)
    return ('<script type="application/ld+json">\n{\n " "@context": "https://schema.org",\n'
            ' "@type": "FAQPage",\n "mainEntity": [\n' + itens + '\n ]\n}\n</script>').replace('" "@context"', '"@context"')


def main():
    # os guias G1..G7 sao gravados quando este arquivo e carregado
    faltando = []
    for slug in ['guia-gps-nao-localiza.html', 'guia-tela-apaga-na-chamada.html',
                 'guia-fone-de-ouvido-nao-funciona.html', 'guia-celular-nao-conecta-ao-computador.html',
                 'guia-chip-pin-e-puk.html', 'guia-data-e-hora-erradas.html', 'guia-celular-caiu.html']:
        if not (RAIZ / slug).exists():
            faltando.append(slug)

    # G1..G7 sao avaliados na importacao; aqui so conferimos
    if faltando:
        print('faltando:', faltando)
        sys.exit(1)

    pagina('consertar-ou-trocar-de-celular.html',
           'Consertar ou trocar de celular?',
           'Uma conta simples mostra se o conserto vale a pena ou se é hora de trocar de aparelho.',
           SECOES_CONSERTAR)

    pagina('samsung-xiaomi-motorola.html',
           'Samsung, Xiaomi ou Motorola: qual escolher',
           'O que muda de verdade entre as três marcas mais vendidas no Brasil, por uso e por bolso.',
           SECOES_MARCAS)

    pagina('quanto-custa-conserto.html',
           'Quanto custa consertar o celular',
           'Faixas de preço de tela, bateria, conector, câmera e alto-falante, e quando o conserto compensa.',
           SECOES_CUSTO)

    pagina('acessorios-que-valem-a-pena.html',
           'Acessórios que valem a pena',
           'Carregador, cabo, capa e película: o que protege de verdade e o que é dinheiro jogado fora.',
           SECOES_ACESSORIOS)

    corpo = ['    <div class="hero">', '      <h1>Perguntas rápidas sobre o celular</h1>',
             '      <p>Respostas curtas para as dúvidas que mais aparecem no dia a dia.</p>', '    </div>',
             '    <section>', '      <h2 class="oculto">Perguntas e respostas</h2>']
    for p, r in PERGUNTAS:
        corpo.append('      <details class="cartao faq"><summary>%s</summary><p>%s</p></details>'
                     % (L.esc(p), L.esc(r)))
    corpo.append('      <p class="aviso">Não achou a sua dúvida? Use a <a href="buscar.html">busca</a> ou veja os <a href="guias.html">guias</a>.</p>')
    corpo.append('    </section>')
    corpo.append('    <a class="voltar" href="index.html">← Voltar ao início</a>')
    L.montar('perguntas-frequentes.html', 'Perguntas rápidas sobre o celular',
             'Respostas curtas sobre lentidão, bateria, água, carregador, chip e segurança no celular.',
             '\n'.join(corpo) + '\n', faq_ld())

    print('12 paginas novas gravadas.')


if __name__ == '__main__':
    main()
