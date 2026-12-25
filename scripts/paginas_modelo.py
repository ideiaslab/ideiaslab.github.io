"""Cria as paginas por modelo de celular do IdeiasLab.

Rode com: python3 scripts/paginas_modelo.py

Cada pagina responde a buscas como "Galaxy A15 nao carrega" e leva aos guias
que resolvem. As paginas antigas nao sao tocadas; so estas sao reescritas.
O script tambem coloca a lista de modelos dentro da pagina da marca.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib_pagina as L  # noqa: E402

MODELOS = [
    dict(
        slug='modelo-galaxy-a15.html',
        nome='Galaxy A15',
        titulo='Galaxy A15 com problema: testes e ajustes',
        resumo='O que testar primeiro no Galaxy A15 e onde fica cada ajuste da One UI.',
        marca=('Samsung', 'marca-samsung.html'),
        ficha=[
            ('Tela', '6,5 polegadas Super AMOLED, 90 Hz, 1080 x 2340'),
            ('Processador', 'MediaTek Helio G99 (versão 4G) ou Dimensity 6100+ (versão 5G)'),
            ('Bateria', '5.000 mAh, carga de 25 W'),
            ('Sistema', 'Android 14 com One UI 6 na saída, com 4 versões de Android previstas'),
            ('Lançamento', 'Dezembro de 2023'),
        ],
        so_dele=[
            'Esta tela é Super AMOLED. Aqui o modo escuro economiza bateria de verdade, ao contrário do que acontece nas telas LCD.',
            'O carregador de 25 W não vem na caixa em muitas lojas. Sem ele, o aparelho carrega devagar e mostra só “Carregando”, sem “Carregamento super rápido”.',
            'A versão 4G usa Helio G99 e a 5G usa outro chip. Os menus são iguais, mas o consumo de bateria e o aquecimento mudam bastante entre as duas.',
            'Nas versões com 4 GB de RAM, muitos apps abertos ao mesmo tempo deixam o aparelho lento. Feche os que não usa antes de culpar o sistema.',
            'Este modelo tem leitor de digital na lateral, junto do botão de ligar. Se a digital falha, limpe o botão primeiro: ele junta gordura da mão.',
        ],
        passos=[
            'Reinicie de verdade: segure o botão de ligar e escolha Reiniciar. Espere o aparelho voltar sozinho, sem tocar na tela.',
            'Digite *#0*# no teclado do telefone. Esse menu de teste da Samsung abre a tela, o som, os sensores e as câmeras, sem instalar nada.',
            'Toque em cada quadrado do menu de teste. Se um deles não responder, o problema é de peça e não de sistema.',
            'Entre no Modo de segurança: desligue o aparelho e, ao ligar, segure o volume para baixo até aparecer o aviso. Se o problema sumir ali, é um app instalado.',
            'Veja a bateria em Configurações > Bateria e cuidados do dispositivo > Bateria. Ali aparecem os apps que mais gastam e o tempo de tela.',
            'Teste a rede: Configurações > Gerenciamento geral > Redefinir > Redefinir configurações de rede. Isso apaga as senhas de Wi-Fi salvas.',
            'Confira o espaço em Configurações > Bateria e cuidados do dispositivo > Armazenamento. Abaixo de 2 GB livres o aparelho começa a travar.',
            'Procure atualização em Configurações > Atualização de software > Baixar e instalar. Faça com bateria acima de 50%.',
        ],
        ajustes=[
            ('Economia de bateria', 'Configurações > Bateria e cuidados do dispositivo > Bateria > Economia de energia.'),
            ('Modo escuro', 'Configurações > Tela > Modo escuro. Gasta menos em tela OLED.'),
            ('Notificações que não chegam', 'Configurações > Notificações > Notificações dos apps. Veja se o app está bloqueado e se a bateria está em “Sem restrições”.'),
            ('Apps que fecham sozinhos', 'Configurações > Bateria e cuidados do dispositivo > Bateria > Limites de uso em segundo plano.'),
            ('Espaço', 'Configurações > Bateria e cuidados do dispositivo > Armazenamento. Toque em cada categoria para ver o que ocupa mais.'),
        ],
        guias=[
            ('guia-bateria-nao-carrega.html', 'Celular não carrega: 9 testes'),
            ('guia-celular-lento.html', 'Celular lento: como descobrir a causa'),
            ('guia-tela-preta.html', 'Tela preta'),
            ('guia-wifi-nao-conecta.html', 'Wi-Fi não conecta'),
            ('guia-notificacoes-nao-chegam.html', 'Notificações não chegam'),
            ('guia-celular-esquentando.html', 'Celular esquentando'),
        ],
        cuidado='Se o aparelho molhou, não coloque no arroz e não ligue no carregador. Veja o guia de celular molhado antes de qualquer coisa.',
    ),
    dict(
        slug='modelo-galaxy-a05s.html',
        nome='Galaxy A05s',
        titulo='Galaxy A05s com problema: testes e ajustes',
        resumo='Testes rápidos no Galaxy A05s e o caminho certo de cada ajuste da One UI.',
        marca=('Samsung', 'marca-samsung.html'),
        ficha=[
            ('Tela', '6,7 polegadas LCD, 90 Hz, 1080 x 2400'),
            ('Processador', 'Qualcomm Snapdragon 680 (6 nm)'),
            ('Bateria', '5.000 mAh, carga de 25 W'),
            ('Sistema', 'Android 13 com One UI 5.1 na saída, com 2 versões de Android previstas'),
            ('Lançamento', 'Outubro de 2023'),
        ],
        so_dele=[
            'Esta tela é LCD, não AMOLED. O modo escuro aqui não economiza bateria: ele só deixa a tela mais confortável de noite.',
            'A tela de 6,7 polegadas é a maior da linha A0. Em mão pequena, segurar com uma mão só costuma encostar no touch sem você notar.',
            'O Snapdragon 680 é um chip de entrada. Jogos pesados vão esquentar o aparelho e derrubar os quadros, mesmo com o sistema limpo.',
            'A versão mais vendida tem 4 GB de RAM. Com o Chrome e o WhatsApp abertos, o sistema pode fechar o app de música ou a câmera.',
            'O carregamento é de 25 W, mas o carregador é vendido à parte. Cabo comprado em banca costuma entregar menos e a carga fica lenta.',
        ],
        passos=[
            'Reinicie e espere dois minutos antes de abrir qualquer app. Muita travada é só memória cheia no começo do dia.',
            'Digite *#0*# para abrir o menu de teste da Samsung. Teste tela, som, vibração e câmeras.',
            'Se a tela não responde em um canto, gire o aparelho e teste de novo. Isso separa defeito de touch de app travado.',
            'Entre no Modo de segurança segurando o volume para baixo ao ligar. Se tudo funcionar bem ali, o culpado é um app.',
            'Veja quais apps você instalou na última semana. Desinstale um por vez e teste depois de cada um.',
            'Limpe o cache das Configurações > Apps > (escolha o app) > Armazenamento > Limpar cache. Isso não apaga seus dados.',
            'Confira o espaço livre. Com menos de 2 GB, o sistema não consegue trabalhar direito.',
            'Se o aparelho esquenta e trava junto, tire a capa e pare de carregar enquanto usa.',
        ],
        ajustes=[
            ('Bateria', 'Configurações > Bateria e cuidados do dispositivo > Bateria.'),
            ('Armazenamento', 'Configurações > Bateria e cuidados do dispositivo > Armazenamento.'),
            ('Redefinir rede', 'Configurações > Gerenciamento geral > Redefinir > Redefinir configurações de rede.'),
            ('Atualização', 'Configurações > Atualização de software > Baixar e instalar.'),
            ('Conta Google', 'Configurações > Contas e backup > Gerenciar contas.'),
        ],
        guias=[
            ('guia-celular-lento.html', 'Celular lento: como descobrir a causa'),
            ('guia-bateria-durando-mais.html', 'Deixar a bateria durando mais'),
            ('guia-liberar-espaco.html', 'Liberar espaço sem apagar fotos'),
            ('guia-app-fecha-sozinho.html', 'App que fecha sozinho'),
            ('guia-som-baixo.html', 'Som baixo'),
        ],
        cuidado='Não use app de “limpeza” nem de “acelerar”. Na maioria das vezes eles gastam bateria e mostram anúncios.',
    ),
    dict(
        slug='modelo-moto-g54.html',
        nome='Moto G54',
        titulo='Moto G54 com problema: testes e ajustes',
        resumo='O que testar primeiro no Moto G54 5G e onde ficam os ajustes do My UX.',
        marca=('Motorola', 'marca-motorola.html'),
        ficha=[
            ('Tela', '6,5 polegadas LCD, 120 Hz, 1080 x 2400'),
            ('Processador', 'MediaTek Dimensity 7020 (5G)'),
            ('Bateria', '5.000 mAh, carga de 15 W'),
            ('Sistema', 'Android 13 com My UX na saída, com 2 versões de Android previstas'),
            ('Lançamento', 'Setembro de 2023'),
        ],
        so_dele=[
            'A tela vai até 120 Hz. Se a bateria cai rápido, baixe para 60 Hz em Configurações > Tela > Taxa de atualização: o ganho no dia costuma passar de uma hora de uso.',
            'O carregamento é de 15 W, o mais lento dos três Motorola desta geração. Carregador de 30 W ou mais não acelera: o limite é do aparelho.',
            'Este é o modelo 5G. Em lugar com sinal fraco, o rádio 5G gasta mais bateria que o 4G. Trocar para 4G ajuda quando o sinal oscila.',
            'O My UX tem o gesto de “dois cortes” para a lanterna e de “torcer” para a câmera. Se a lanterna liga sozinha no bolso, desligue o gesto antes de achar que é defeito.',
            'A tela de 6,5 polegadas é LCD: o modo escuro não economiza bateria aqui, só descansa a vista.',
        ],
        passos=[
            'Reinicie segurando o botão de ligar. Se a tela travou, segure por 20 segundos para forçar o desligamento.',
            'Entre no Modo de segurança: desligue e, ao ligar, segure o volume para baixo até aparecer o aviso na tela.',
            'Desinstale apps que você não usa há mais de um mês. Isso libera espaço e memória de uma vez.',
            'Veja a bateria em Configurações > Bateria. Ali aparecem o consumo por app e a economia de bateria.',
            'Teste o Wi-Fi: Configurações > Sistema > Opções de redefinição > Redefinir configurações de Wi-Fi, celular e Bluetooth.',
            'Confira o espaço em Configurações > Armazenamento. Toque em “Liberar espaço” para ver o que pode sair.',
            'Teste a tela inteira com o dedo, inclusive as bordas. Se falhar só de um lado, é a película ou o touch.',
            'Veja se há atualização em Configurações > Sistema > Atualização do sistema.',
        ],
        ajustes=[
            ('Economia de bateria', 'Configurações > Bateria > Economia de bateria.'),
            ('Gestos', 'Configurações > Gestos. O gesto de “dois cortes” liga a lanterna.'),
            ('Notificações', 'Configurações > Notificações > Notificações dos apps.'),
            ('Armazenamento', 'Configurações > Armazenamento > Liberar espaço.'),
            ('Redefinir rede', 'Configurações > Sistema > Opções de redefinição.'),
        ],
        guias=[
            ('guia-bateria-nao-carrega.html', 'Celular não carrega: 9 testes'),
            ('guia-wifi-lento.html', 'Resolver Wi-Fi lento'),
            ('guia-celular-esquentando.html', 'Celular esquentando'),
            ('guia-touch-nao-funciona.html', 'Touch que não funciona'),
            ('guia-dados-moveis-sem-internet.html', 'Dados móveis sem internet'),
        ],
        cuidado='Cuidado com o conector USB-C: cabo torto e poeira no conector são a causa mais comum de “não carrega”.',
    ),
    dict(
        slug='modelo-moto-g34.html',
        nome='Moto G34',
        titulo='Moto G34 com problema: testes e ajustes',
        resumo='Testes no Moto G34 5G, ajustes do My UX e o que fazer antes da assistência.',
        marca=('Motorola', 'marca-motorola.html'),
        ficha=[
            ('Tela', '6,5 polegadas LCD, 120 Hz, 720 x 1600 (HD+)'),
            ('Processador', 'Qualcomm Snapdragon 695 (5G)'),
            ('Bateria', '5.000 mAh, carga de 18 W'),
            ('Sistema', 'Android 14 com My UX na saída'),
            ('Lançamento', 'Dezembro de 2023'),
        ],
        so_dele=[
            'A tela é HD+ (720p), não Full HD. Vídeo e foto parecem menos nítidos que no Moto G54, e isso não é defeito do aparelho.',
            'Como a tela tem menos pixels, o Snapdragon 695 roda jogos melhor do que o esperado, mas a imagem fica mais serrilhada.',
            'A carga é de 18 W, mais rápida que a do Moto G54. Mesmo assim, a bateria cheia leva cerca de 2 horas.',
            'A tela é de 120 Hz e o chip esquenta em jogo longo. Se travar só depois de 20 minutos de jogo, é o calor e não um app com defeito.',
            'O My UX esconde a economia de bateria em Configurações > Bateria > Economia de bateria. Ligada, ela corta a sincronização em segundo plano.',
        ],
        passos=[
            'Reinicie o aparelho e espere ele terminar de abrir todos os apps antes de usar.',
            'Se a tela ficou preta, segure o botão de ligar por 20 segundos. Isso força a reinicialização.',
            'Entre no Modo de segurança segurando o volume para baixo ao ligar. Teste o problema ali.',
            'Veja a bateria em Configurações > Bateria e qual app está no topo da lista.',
            'Confira o espaço em Configurações > Armazenamento. Abaixo de 2 GB livres, o celular fica lento.',
            'Redefina só as redes: Configurações > Sistema > Opções de redefinição > Redefinir configurações de Wi-Fi, celular e Bluetooth.',
            'Teste o som com o app de teste do próprio aparelho ou toque uma música no volume máximo, sem fone.',
            'Procure atualização em Configurações > Sistema > Atualização do sistema. Bateria acima de 50%.',
        ],
        ajustes=[
            ('Bateria', 'Configurações > Bateria > Economia de bateria.'),
            ('Tela e brilho', 'Configurações > Tela > Brilho adaptável.'),
            ('Apps', 'Configurações > Apps > Ver todos os apps.'),
            ('Armazenamento', 'Configurações > Armazenamento.'),
            ('Atualização', 'Configurações > Sistema > Atualização do sistema.'),
        ],
        guias=[
            ('guia-tela-preta.html', 'Tela preta'),
            ('guia-celular-lento.html', 'Celular lento: como descobrir a causa'),
            ('guia-som-baixo.html', 'Som baixo'),
            ('guia-app-nao-instala.html', 'App que não instala'),
            ('guia-liberar-espaco.html', 'Liberar espaço sem apagar fotos'),
        ],
        cuidado='Antes de qualquer redefinição de fábrica, faça o backup. A redefinição apaga tudo, inclusive as fotos.',
    ),
    dict(
        slug='modelo-redmi-note-13.html',
        nome='Redmi Note 13',
        titulo='Redmi Note 13: problemas e ajustes certos',
        resumo='O que testar no Redmi Note 13 e onde ficam os ajustes do HyperOS e do MIUI.',
        marca=('Xiaomi, Redmi e POCO', 'marca-xiaomi.html'),
        ficha=[
            ('Tela', '6,67 polegadas AMOLED, 120 Hz, 1080 x 2400, Gorilla Glass 3'),
            ('Processador', 'Qualcomm Snapdragon 685 (versão 4G)'),
            ('Bateria', '5.000 mAh, carga de 33 W'),
            ('Sistema', 'Android 13 com MIUI 14 na saída; recebe HyperOS'),
            ('Lançamento', 'Janeiro de 2024'),
        ],
        so_dele=[
            'O carregador de 33 W vem na caixa. Se a carga está lenta, teste com esse carregador e não com um de outra marca.',
            'O HyperOS e o MIUI mostram anúncios dentro dos apps do sistema. Desligue em Configurações > Senhas e segurança > Autorização e revogação > Serviço de recomendação.',
            'O slot do cartão de memória usa o mesmo espaço do segundo chip. Você escolhe: dois chips ou um chip e o cartão.',
            'A tela é AMOLED de 120 Hz. O modo escuro economiza bateria aqui, e limitar a tela a 60 Hz aumenta bem a autonomia.',
            'A tela tem Gorilla Glass 3, proteção antiga. Risco no bolso com chave acontece. Película ainda vale a pena.',
        ],
        passos=[
            'Reinicie o aparelho e espere a tela inicial carregar por completo.',
            'Digite *#*#6484#*#* no teclado para abrir o menu de teste da Xiaomi. Teste tela, som, sensores e câmeras.',
            'Entre no Modo de segurança: desligue e, ao ligar, segure o volume para baixo até aparecer o aviso.',
            'Veja a bateria em Configurações > Bateria. Confira o consumo por app e a economia de bateria.',
            'Confira o espaço em Configurações > Armazenamento. Toque em “Limpar” para ver o que pode sair.',
            'Redefina as redes: Configurações > Conexão e compartilhamento > Redefinir Wi-Fi, redes móveis e Bluetooth.',
            'Desative os anúncios do sistema em Configurações > Senhas e segurança > Autorização e revogação > Serviço de recomendação.',
            'Procure atualização em Configurações > Sobre o telefone > Atualização do sistema.',
        ],
        ajustes=[
            ('Bateria', 'Configurações > Bateria > Economia de bateria.'),
            ('Apps', 'Configurações > Apps > Gerenciar apps.'),
            ('Anúncios do sistema', 'Configurações > Senhas e segurança > Autorização e revogação > Serviço de recomendação.'),
            ('Armazenamento', 'Configurações > Armazenamento.'),
            ('Atualização', 'Configurações > Sobre o telefone > Atualização do sistema.'),
        ],
        guias=[
            ('guia-celular-com-anuncios.html', 'Celular com anúncios'),
            ('guia-celular-lento.html', 'Celular lento: como descobrir a causa'),
            ('guia-bateria-durando-mais.html', 'Deixar a bateria durando mais'),
            ('guia-notificacoes-nao-chegam.html', 'Notificações não chegam'),
            ('guia-liberar-espaco.html', 'Liberar espaço sem apagar fotos'),
        ],
        cuidado='Não instale “limpador” nem “acelerador” da loja. No HyperOS eles costumam piorar o consumo de bateria.',
    ),
]


def _cartao(itens):
    """Lista dentro de um cartão, no formato das outras páginas do site."""
    linhas = '\n'.join('        <li>%s</li>' % i for i in itens)
    return '      <div class="cartao">\n      <ul>\n%s\n      </ul>\n      </div>' % linhas


def montar_modelo(m):
    """Monta a pagina de um modelo, no mesmo formato das paginas antigas."""
    marca_nome, marca_link = m['marca']

    passos = '\n'.join('        <li>%s</li>' % L.esc(p) for p in m['passos'])
    card_passos = ('      <article class="cartao guia">\n'
                   '      <h2 class="oculto">Passo a passo</h2>\n'
                   '      <ol>\n%s\n      </ol>\n'
                   '      </article>' % passos)

    ficha = _cartao('<b>%s:</b> %s' % (L.esc(n), L.esc(v)) for n, v in m['ficha'])
    so_dele = _cartao(L.esc(t) for t in m['so_dele'])

    aj = '\n'.join('        <li><b>%s</b>: %s</li>' % (L.esc(n), L.esc(c)) for n, c in m['ajustes'])
    card_ajustes = ('      <ul class="lista-guias">\n%s\n      </ul>\n'
                    '      <p class="aviso">O nome dos menus pode mudar um pouco conforme a versão do sistema. '
                    'Se não achar, use a busca dentro das Configurações.</p>' % aj)

    guias = '\n'.join('        <li><a href="%s">%s</a></li>' % (l, L.esc(t)) for l, t in m['guias'])
    card_guias = '      <ul class="lista-guias">\n%s\n      </ul>' % guias

    fim = ('      <p class="aviso">%s</p>\n'
           '      <div class="guia-fim"><a class="botao" href="%s">Todos os guias %s</a>'
           '<a class="botao-sec" href="guias.html">Ver todos os guias</a></div>'
           % (L.esc(m['cuidado']), marca_link, L.esc(marca_nome)))

    secoes = [
        ('Testes na ordem certa', card_passos),
        ('Ficha do aparelho', ficha),
        ('O que só vale para o %s' % m['nome'], so_dele),
        ('Onde ficam os ajustes', card_ajustes),
        ('Os guias que resolvem', card_guias),
        ('Antes de levar à assistência', fim),
    ]
    cabeca = L.migalha(m['slug'], m['nome'], (marca_nome.split(',')[0], marca_link))
    return L.montar_pagina(m['slug'], m['titulo'], m['resumo'], secoes, cabeca)


INICIO = '<!-- modelos-da-marca -->'
FIM = '<!-- fim modelos-da-marca -->'
VOLTAR = '    <a class="voltar" href="index.html">← Voltar ao início</a>\n'


def _bloco_marca(modelos, marca_link):
    """Secção com as páginas de modelo, para colocar na página da marca."""
    cards = '\n'.join(
        '        <a href="%s"><b>%s</b><small>Testes e ajustes do %s</small></a>'
        % (m['slug'], L.esc(m['nome']), L.esc(m['sistema_curto'])) for m in modelos)
    return (INICIO + '\n'
            '    <section>\n'
            '      <h2>Problemas por modelo</h2>\n'
            '      <p>Escolha o seu aparelho para ver o que testar primeiro e onde fica cada ajuste.</p>\n'
            '      <div class="marcas">\n%s\n      </div>\n'
            '    </section>\n'
            % cards + FIM + '\n')


def ligar_marcas():
    """Coloca ou atualiza a lista de modelos em cada página de marca."""
    por_marca = {}
    for m in MODELOS:
        por_marca.setdefault(m['marca'][1], []).append(m)
    for marca_link, modelos in por_marca.items():
        p = L.SITE / marca_link
        texto = p.read_text(encoding='utf-8')
        while INICIO in texto:
            i = texto.index(INICIO)
            j = texto.index(FIM, i) + len(FIM) + 1
            texto = texto[:i] + texto[j:]
        if VOLTAR not in texto:
            print('aviso: %s sem ponto de inserção' % marca_link)
            continue
        texto = texto.replace(VOLTAR, _bloco_marca(modelos, marca_link) + VOLTAR, 1)
        p.write_text(texto, encoding='utf-8')
        print('ok', marca_link)


def main():
    for m in MODELOS:
        # nome curto do sistema, só para o cartão dentro da página da marca
        m['sistema_curto'] = {'Samsung': 'One UI', 'Motorola': 'My UX'}.get(
            m['marca'][0].split(',')[0], 'HyperOS')
        p = montar_modelo(m)
        print('ok', p.name)
    ligar_marcas()


if __name__ == '__main__':
    main()
