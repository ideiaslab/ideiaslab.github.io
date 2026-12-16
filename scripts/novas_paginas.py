"""Cria as páginas novas do IdeiasLab.

Rode com: python3 scripts/novas_paginas.py
As páginas antigas não são tocadas; só estas são reescritas.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib_pagina as L  # noqa: E402

GUIAS = [
    dict(
        slug='guia-camera-embacada.html',
        titulo='Câmera embaçada',
        resumo='Como descobrir se o problema é sujeira, película ou defeito na lente.',
        nivel='simples', minutos=15, risco='seguro', ambiente='Android e iPhone',
        passos=[
            'Limpe a lente com um pano de microfibra. Camiseta e papel deixam marcas e podem arranhar o vidro.',
            'Olhe a lente contra a luz. Se tiver trinco ou mancha por dentro, o problema é físico.',
            'Tire a capa e a película que cobrem a câmera. Muita película de câmera tem plástico barato na frente.',
            'Abra o app Câmera e toque na tela onde quer o foco. Espere o quadradinho ficar verde ou amarelo.',
            'Desligue o modo de beleza, os filtros e o “foco automático” dos retratos. Eles borram o rosto de propósito.',
            'Limpe o cache do app Câmera: Configurações > Apps > Câmera > Armazenamento > Limpar cache.',
            'Reinicie o celular e tire uma foto de teste do mesmo lugar, para comparar com a foto antiga.',
            'Se só uma lente dá problema, teste as outras no app. Isso mostra se o defeito é de um módulo só.',
            'Se nada resolver, procure uma assistência. Antes, veja o guia de backup para não perder as fotos.',
        ],
        aviso='Não use álcool, vidrex nem pasta de dente na lente. Esses produtos tiram a camada antirreflexo.',
        proximo=('guia-trocar-tela.html', 'Trocar a tela do celular'),
    ),
    dict(
        slug='guia-celular-nao-liga.html',
        titulo='Celular não liga',
        resumo='Testes na ordem certa, antes de pensar em assistência ou em perder os dados.',
        nivel='medio', minutos=25, risco='medio', ambiente='Android e iPhone',
        passos=[
            'Coloque no carregador por 30 minutos. Use um cabo e um carregador que você sabe que funcionam.',
            'Veja se a tela dá algum sinal. No escuro, aponte a lanterna para a tela: se aparecer sombra, a tela quebrou e o aparelho pode estar ligado.',
            'Faça o reset forçado. Segure o botão de ligar por 20 a 30 segundos. Em alguns modelos é ligar + volume para baixo.',
            'Teste outra tomada, outro cabo e outro carregador. Troque um item por vez para saber qual era o problema.',
            'Olhe o conector de carga com uma lanterna. Se tiver fiapo ou sujeira, limpe com palito de dente, sem metal.',
            'Ligue o celular no computador com o cabo. Se o computador fizer um som ou mostrar algo, o aparelho está vivo e o problema pode ser só a tela.',
            'Se ele ligar e travar na logo, anote a mensagem e procure o modelo. Pode ser atualização que falhou.',
            'Se ele ligar, mesmo que mal, faça o backup das fotos e dos contatos antes de qualquer outra coisa.',
            'Se não ligar de jeito nenhum, leve a uma assistência. Diga o que você já testou e não deixe apagarem os dados sem a sua autorização.',
        ],
        aviso='Não abra o aparelho nem aperte a bateria com objeto de metal. Bateria estufada pode pegar fogo.',
        proximo=('guia-bateria-nao-carrega.html', 'Celular que não carrega'),
    ),
    dict(
        slug='guia-whatsapp-sem-espaco.html',
        titulo='WhatsApp sem espaço',
        resumo='Recupere espaço no celular sem perder as conversas que importam.',
        nivel='simples', minutos=20, risco='medio', ambiente='Android e iPhone',
        passos=[
            'Veja quanto o WhatsApp ocupa: Configurações > Armazenamento > Apps > WhatsApp.',
            'Faça o backup das conversas antes: WhatsApp > Configurações > Conversas > Backup. Espere terminar.',
            'No WhatsApp, abra Configurações > Armazenamento e dados > Gerenciar armazenamento. Ordene por tamanho.',
            'Apague os vídeos e áudios grandes que não precisa guardar. Toque no item e escolha apagar.',
            'Limpe o cache do app: Configurações > Apps > WhatsApp > Armazenamento > Limpar cache. Isso não apaga conversas.',
            'Desligue o download automático de fotos e vídeos: Configurações > Armazenamento e dados > Download automático.',
            'Apague conversas antigas inteiras, de grupos que você não lê mais. Segure a conversa e escolha apagar.',
            'No Android, veja a pasta Android/media/com.whatsapp/WhatsApp/Media e apague o que sobrou de conversas já apagadas.',
            'Se ainda faltar espaço, use o guia Liberar espaço no celular para achar os campeões de espaço.',
        ],
        aviso='Apagar mídia dentro da conversa apaga para você. Faça o backup antes se o conteúdo for importante.',
        proximo=('guia-liberar-espaco.html', 'Liberar espaço no celular'),
    ),
    dict(
        slug='guia-trocar-tela.html',
        titulo='Trocar a tela do celular',
        resumo='Como escolher a assistência, o que perguntar e o que conferir na hora de receber o aparelho.',
        nivel='medio', minutos=20, risco='alto', ambiente='Android e iPhone',
        passos=[
            'Confirme o defeito: mancha, listra, touch que falha ou vidro trincado. Anote o que acontece e desde quando.',
            'Faça o backup de fotos, contatos e conversas. A assistência pode apagar tudo sem avisar.',
            'Anote o modelo exato e o código: Configurações > Sobre o telefone. Modelo errado é a causa número um de tela ruim.',
            'Peça orçamento em dois ou três lugares. Pergunte se a peça é original, paralela ou recondicionada.',
            'Pergunte o prazo e a garantia do serviço. O mínimo razoável é 90 dias.',
            'Se você mesmo for trocar, compre as ferramentas certas e assista a um vídeo do seu modelo exato antes.',
            'Não force a tela com faca nem chave de fenda. Você pode furar a bateria, e ela pode pegar fogo.',
            'Se o aparelho é à prova de água, peça a troca da fita de vedação. Sem ela, ele perde a proteção.',
            'Na hora de receber, confira: touch em toda a tela, brilho, cores, sensor de proximidade, câmera frontal e digital na tela.',
            'Guarde a nota e a garantia por escrito. Tire uma foto do recibo.',
        ],
        aviso='Tela trocada em casa costuma sair mais caro no fim. Se o aparelho é novo, prefira a assistência autorizada.',
        proximo=('guia-celular-nao-liga.html', 'Celular não liga'),
    ),
]

MITOS = [
    ('Mito', 'Fechar todos os apps economiza bateria',
     'Fechar e abrir apps gasta mais. O Android e o iPhone já pausam o que está em segundo plano. Só feche o app que travou.'),
    ('Quase mito', 'Carregar a noite toda estraga a bateria',
     'O celular moderno corta a carga ao chegar em 100%. O que desgasta é o calor: não carregue embaixo do travesseiro.'),
    ('Mito', 'Colocar a bateria no congelador recupera carga',
     'Isso não recupera nada e pode estragar a bateria e a tela. Nunca faça isso.'),
    ('Mito', 'Deixar a bateria em 0% faz bem',
     'Bateria de lítio sofre nos extremos. O ideal é ficar perto de 20% a 80%.'),
    ('Mito', 'Mais megapixels quer dizer foto melhor',
     'A lente, o sensor e o processamento mandam mais que o número de megapixels.'),
    ('Mito', 'Wi-Fi gasta mais bateria que os dados móveis',
     'O Wi-Fi costuma gastar menos. Com sinal ruim e o celular buscando rede, os dois gastam mais.'),
    ('Depende', 'Limpar o cache deixa o celular mais rápido',
     'Limpar o cache de um app que trava ajuda. Limpar todo dia não deixa nada mais rápido.'),
    ('Verdade', 'Modo avião carrega mais rápido',
     'Com as redes desligadas, o celular gasta menos e sobra mais carga para a bateria.'),
    ('Mito', 'Vírus só entra por APK',
     'Link de golpe, extensão de navegador e app falso na loja também infectam. Desconfie de tudo que pede pressa.'),
    ('Depende', 'Desligar o celular toda noite faz bem',
     'Reiniciar de vez em quando ajuda. Desligar toda noite não é necessário e faz você perder o despertador.'),
    ('Verdade', 'Capa e película protegem a tela',
     'Elas seguram a maioria das quedas. Nenhuma delas protege de queda na quina ou de pedra na tela.'),
    ('Mito', 'Tela maior é sempre melhor',
     'Tela grande cansa a mão e gasta mais. O tamanho bom é o que você usa confortavelmente com uma mão.'),
]


def pagina_mitos():
    cards = '\n'.join(
        '      <article class="cartao %s"><span class="data">%s</span><h3>%s</h3><p>%s</p></article>'
        % ('mito' if r == 'Mito' else 'verdade' if r == 'Verdade' else 'depende', r, t, p)
        for r, t, p in MITOS)
    interno = '      <p class="aviso">Se ouviu algo sobre celular e ficou na dúvida, veja aqui antes de acreditar.</p>\n' + cards
    return L.montar_pagina('mitos.html', 'Mitos e verdades',
                           'Doze histórias sobre celular que muita gente repete. Veja o que é verdade.',
                           [('', interno)])


def pagina_comprar():
    itens = [
        'Combine o encontro em um lugar movimentado e com Wi-Fi. Nunca pague antes de ver o aparelho.',
        'Confira o IMEI na caixa, na nota e no aparelho: disque *#06# e compare. IMEI diferente é sinal de problema.',
        'Pergunte se o aparelho já foi consertado. Tela trocada é comum, e a qualidade muda muito.',
        'Peça para entrar nas Configurações e ver o modelo, a memória e a versão do Android.',
        'No Android, procure “saúde da bateria”. Se aparecer menos de 80%, a bateria já está no fim.',
        'Teste a tela inteira: arraste o dedo pelas bordas, veja manchas e listras no fundo branco e no preto.',
        'Teste as câmeras da frente e de trás, o flash, o alto-falante, o microfone e a vibração.',
        'Ligue o Wi-Fi, o Bluetooth e o GPS. Se algum não ligar, o conserto pode ser caro.',
        'Coloque o seu chip e faça uma ligação. Confira se o aparelho não está bloqueado por operadora.',
        'Peça para a pessoa sair da conta Google ou iCloud na sua frente, com o aparelho na mão.',
        'Pergunte pela nota fiscal e pelo tempo de garantia que ainda resta.',
        'Pesquise o preço do aparelho novo antes. Usado acima de 60% do preço de um novo raramente vale.',
    ]
    linhas = '\n'.join('          <li>%s</li>' % i for i in itens)
    card = ('      <article class="cartao guia"><h2 class="oculto">O que conferir</h2>\n'
            '        <ol>\n%s\n        </ol>\n      </article>' % linhas)
    aviso = '      <p class="aviso">Se a pessoa não deixar você testar, desconfie. Pressa é o truque mais comum.</p>'
    dica = ('      <article class="cartao"><h3>Como testar a bateria</h3><p>Carregue até 100% e use por uma hora no mesmo tipo de uso. '
            'Se cair mais de 25%, a bateria está fraca.</p></article>\n'
            '      <div class="guia-fim"><a class="botao" href="guia-trocar-de-celular.html">Trocar de celular sem perder nada</a>'
            '<a class="botao-sec" href="mitos.html">Ver mitos e verdades</a></div>')
    return L.montar_pagina('comprar-usado.html', 'Antes de comprar um celular usado',
                           'Doze conferências para não levar um problema para casa.',
                           [('O que conferir', card + '\n' + aviso), ('Depois da compra', dica)])


SEMANA = [
    ('Semana de 14 a 20 de dezembro', 'Guarde a nota do carregador',
     'Carregador barato sem marca pode queimar o celular. Guarde a nota e use o original quando puder.'),
    ('Semana de 7 a 13 de dezembro', 'Confira quem vê a sua localização',
     'Em Configurações > Privacidade > Localização, tire o acesso dos apps que não precisam saber onde você está.'),
    ('Semana de 30 de novembro a 6 de dezembro', 'Fotos em dois lugares',
     'Ter as fotos só no celular é ter zero cópias. Ative o backup automático e confira uma vez por mês.'),
    ('Semana de 23 a 29 de novembro', 'Apague o que você não abre',
     'Vinte apps que você não usa ocupam espaço e pedem permissão. Apague um por dia.'),
    ('Semana de 16 a 22 de novembro', 'A senha do Wi-Fi de casa',
     'Troque a senha do roteador e desligue o WPS. Essas duas mudanças resolvem boa parte das invasões.'),
    ('Semana de 9 a 15 de novembro', 'Reinicie de vez em quando',
     'Reiniciar uma vez por semana libera memória e resolve boa parte das travadinhas.'),
]


def pagina_semana():
    cards = []
    for i, (quando, titulo, texto) in enumerate(SEMANA):
        cards.append('      <article class="cartao%s"><span class="data">%s</span><h3>%s</h3><p>%s</p></article>'
                     % (' dica-dia' if i == 0 else '', quando, titulo, texto))
    topo = ('      <p class="aviso">Uma dica por semana, sempre curta. A mais nova fica no topo.</p>\n'
            + '\n'.join(cards) +
            '\n      <div class="guia-fim"><a class="botao" href="index.html#dicas">Ver as 51 dicas</a>'
            '<a class="botao-sec" href="feed.xml">Assinar o feed</a></div>')
    return L.montar_pagina('dica-da-semana.html', 'Dica da semana',
                           'Uma dica curta por semana, para aplicar no mesmo dia.',
                           [('', topo)])


def main():
    for g in GUIAS:
        p = L.montar_guia(**g)
        print('ok', p.name)
    for f in (pagina_mitos, pagina_comprar, pagina_semana):
        p = f()
        print('ok', p.name)


if __name__ == '__main__':
    main()
