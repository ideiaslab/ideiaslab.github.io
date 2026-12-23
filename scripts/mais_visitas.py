#!/usr/bin/env python3
"""Mais visitas: 4 guias novos, icone por guia, lista de mais procurados na pagina inicial.

Rode com: python3 scripts/mais_visitas.py
Depois:   python3 scripts/gerar.py
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lib_pagina as L  # noqa: E402

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://ideiaslab.github.io/'

# ---------- icones (traco, 24x24) ----------
ICONES = {
    'guia-liberar-espaco.html': '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    'guia-bateria-durando-mais.html': '<rect x="2" y="7" width="16" height="10" rx="2"/><path d="M22 11v2M6 11v2M10 11v2"/>',
    'guia-backup-fotos-contatos.html': '<path d="M12 16V8M9 11l3-3 3 3"/><path d="M20 16.6A4 4 0 0 0 18 9h-1.3A6 6 0 0 0 5 10.5 4 4 0 0 0 4 18h16"/>',
    'guia-trocar-de-celular.html': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M12 17h.01M2 9l2-2 2 2"/>',
    'guia-limpar-contas-antigas.html': '<path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/>',
    'guia-wifi-lento.html': '<path d="M5 12.5a11 11 0 0 1 14 0M8.5 16a6 6 0 0 1 7 0M2 8.8a15 15 0 0 1 20 0"/><path d="M12 20h.01"/>',
    'guia-wifi-nao-conecta.html': '<path d="M5 12.5a11 11 0 0 1 14 0M8.5 16a6 6 0 0 1 7 0M2 8.8a15 15 0 0 1 20 0"/><path d="M12 20h.01"/>',
    'guia-celular-como-webcam.html': '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3"/>',
    'guia-bateria-nao-carrega.html': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    'guia-carregador-carrega-devagar.html': '<path d="M9 2v6M15 2v6"/><path d="M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>',
    'guia-opcoes-desenvolvedor.html': '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    'guia-adb.html': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M7 9l2 3-2 3M12 15h5"/>',
    'guia-whatsapp-sem-espaco.html': '<path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.5L3 21l2-5.4A8.5 8.5 0 1 1 21 11.5z"/><path d="M8 11h8M8 14h5"/>',
    'guia-tela-preta.html': '<rect x="3" y="3" width="18" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    'guia-trocar-tela.html': '<rect x="3" y="3" width="18" height="14" rx="2"/><path d="M8 21h8M12 17v4M9 8l6 6M15 8l-6 6"/>',
    'guia-chip-sem-sinal.html': '<path d="M4 20v-4M9 20v-8M14 20V8M19 20V4"/>',
    'guia-celular-reiniciando-sozinho.html': '<path d="M21 12a9 9 0 1 1-3-6.7L21 8"/><path d="M21 3v5h-5"/>',
    'guia-play-store-nao-baixa.html': '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
    'guia-app-nao-instala.html': '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
    'guia-esqueci-senha-celular.html': '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    'guia-root.html': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    'guia-notificacoes-nao-chegam.html': '<path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 0 1-3.4 0"/>',
    'guia-som-baixo.html': '<path d="M11 5L6 9H3v6h3l5 4z"/><path d="M15.5 9.5a4 4 0 0 1 0 5M18.5 7a8 8 0 0 1 0 10"/>',
    'guia-celular-esquentando.html': '<path d="M14 14.8V5a2 2 0 1 0-4 0v9.8a4 4 0 1 0 4 0z"/><path d="M12 9v6"/>',
    'guia-celular-lento.html': '<path d="M12 14l4-4"/><path d="M3.3 17a10 10 0 1 1 17.4 0"/>',
    'guia-celular-molhado.html': '<path d="M12 3s6 6.4 6 10.5a6 6 0 0 1-12 0C6 9.4 12 3 12 3z"/>',
    'guia-app-fecha-sozinho.html': '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>',
    'guia-bluetooth-nao-conecta.html': '<path d="M7 7l10 10-5 5V2l5 5L7 17"/>',
    'guia-camera-embacada.html': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
    'guia-celular-nao-liga.html': '<path d="M12 3v9"/><path d="M7.5 6.5a7 7 0 1 0 9 0"/>',
    'guia-checklist-antes-de-mexer.html': '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10l2 2 4-4M9 17h6"/>',
    'guia-recuperar-fotos-apagadas.html': '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="8.5" cy="9.5" r="1.5"/><path d="M21 15l-5-5L5 20"/>',
    'guia-dados-moveis-sem-internet.html': '<path d="M4 20v-4M9 20v-8M14 20V8M19 20V4"/>',
    'guia-celular-com-anuncios.html': '<path d="M12 3l9.5 17H2.5z"/><path d="M12 9v5M12 17h.01"/>',
    'guia-microfone-nao-funciona.html': '<rect x="9" y="2" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6"/>',
    'guia-celular-nao-atualiza.html': '<path d="M12 21V9M7 14l5-5 5 5M5 3h14"/>',
}
PADRAO = '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0 0 12 3z"/>'

# ---------- guias novos ----------
GUIAS = [
    dict(
        slug='guia-dados-moveis-sem-internet.html',
        titulo='Dados móveis não funcionam: o que testar',
        descricao='Sem internet fora do Wi-Fi? São 10 testes na ordem certa: dados, conta, APN, chip e limites. Veja qual resolve o seu caso.',
        resumo='Faça estes testes na ordem. Um deles costuma devolver a internet sem precisar de assistência.',
        resposta='Na maioria dos casos o 4G está ligado e a internet não passa por causa de limite de dados atingido, conta bloqueada, APN errada ou modo de economia ligado. Teste o chip em outro celular: isso separa problema de aparelho de problema de linha.',
        nivel='simples', minutos=15, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Celular com o chip da sua linha.', 'Outro celular para testar o chip.', 'App ou site da operadora para ver o plano.'],
        pare=['Você receber SMS dizendo que a linha foi bloqueada ou cancelada.', 'O celular mostrar “aparelho não homologado” ou pedir desbloqueio de rede.',
              'Aparecer cobrança de dados que você não contratou.'],
        passos=[
            'Veja se os dados móveis estão ligados. Puxe a barra de atalhos e confira o ícone de dados. O modo de economia de bateria e o modo avião desligam isso.',
            'Olhe o ícone perto do sinal. Se aparecer 4G ou 5G, a rede funciona e o problema é de conta, APN ou limite.',
            'Ligue e desligue o modo avião por 10 segundos. Isso registra o celular na torre de novo.',
            'Reinicie o celular. É o teste que mais resolve, porque renova a conexão com a rede.',
            'Confira o limite de dados em Configurações > Rede e internet > Dados móveis. Limite atingido corta a internet até virar o mês.',
            'Veja o plano no app da operadora: crédito, franquia e bloqueio. Plano pré-pago sem crédito costuma deixar só as chamadas.',
            'Teste o chip em outro celular. Se funcionar lá, o problema é no seu aparelho. Se não funcionar, é chip, conta ou cobertura.',
            'Confira a APN: Configurações > Rede e internet > Operadoras > Pontos de acesso (APN) e toque em Restaurar padrão. APN errada deixa o 4G ligado sem passar dados.',
            'Veja se o app está bloqueado para dados móveis: Configurações > Apps > (app) > Dados móveis. A economia de dados solta ou corta cada app.',
            'Se nada resolver, chame a operadora e peça para conferir o aprovisionamento da linha e o bloqueio de dados. Anote o protocolo.',
        ],
        aviso='Chip cortado à mão e adaptador de chip caseiro dão mau contato e derrubam os dados. Peça um chip novo do tamanho certo do aparelho.',
        relacionados=[('guia-chip-sem-sinal.html', 'Celular sem sinal: o que testar'),
                      ('guia-wifi-nao-conecta.html', 'Wi-Fi não conecta no celular')],
        proximo=('guia-wifi-nao-conecta.html', 'Wi-Fi não conecta'),
    ),
    dict(
        slug='guia-celular-com-anuncios.html',
        titulo='Celular com anúncios e pop-ups: como limpar',
        descricao='Anúncio que abre sozinho, aba estranha e aviso de vírus: veja como achar o app culpado e tirar o que entrou junto.',
        resumo='Ache o app que manda o anúncio e tire as permissões que ele usa para aparecer por cima de tudo.',
        resposta='Na maioria dos casos o anúncio vem de um app instalado que pede permissão para aparecer sobre outros apps ou para mandar notificações. Ache o app, tire essas permissões e desinstale. Nenhum app limpa o celular de graça.',
        nivel='medio', minutos=25, risco='medio', ambiente='Android e iPhone',
        ferramentas=['Celular com o anúncio.', 'Cabo e computador, se precisar salvar backup.'],
        pare=['O app pedir a senha do banco, o código do SMS ou o PIN do cartão.', 'Aparecer cobrança na operadora que você não reconhece.',
              'O celular começar a esquentar e gastar bateria do nada depois do anúncio.'],
        passos=[
            'Feche todas as abas do navegador. Se o anúncio continuar na tela inicial do celular, é app instalado. Se parar, é site.',
            'Segure o aviso do anúncio na barra de notificações e veja o nome do app que mandou. O Android mostra isso.',
            'Vá em Configurações > Apps > Acesso especial > Sobrepor a outros apps e desligue tudo que não seja de app conhecido. É essa permissão que faz o anúncio aparecer por cima.',
            'Olhe a lista de apps e procure nome genérico que você não instalou: “Cleaner”, “Wi-Fi Booster”, “Super Flash”, “Battery Saver”.',
            'Desinstale o app suspeito: segure o ícone e escolha desinstalar. Se o botão estiver cinza, vá em Configurações > Segurança > Administradores do aparelho e desligue.',
            'Limpe o navegador: Chrome > três pontos > Configurações > Privacidade e segurança > Limpar dados de navegação.',
            'No Chrome, veja Configurações > Notificações e bloqueie os sites que você não conhece. Site não manda aviso sem essa permissão.',
            'Rode o Play Protect: Play Store > foto do perfil > Play Protect > Verificar. Ele acha apps já conhecidos por fraude, mas não acha todos.',
            'Reinicie o celular e use por uma hora. Se o anúncio voltar, anote o horário e o app que estava aberto.',
            'Se o anúncio continuar e o app não aparecer, faça backup de fotos e contatos e restaure o celular de fábrica. É o caminho mais rápido e seguro.',
        ],
        aviso='Nunca toque no botão do anúncio que diz que o celular está infectado. É o golpe. Feche a aba, desligue as notificações do site e siga em frente.',
        relacionados=[('guia-app-nao-instala.html', 'App não instala: os erros'),
                      ('guia-backup-fotos-contatos.html', 'Backup de fotos e contatos'),
                      ('guia-liberar-espaco.html', 'Liberar espaço no celular')],
        proximo=('guia-app-fecha-sozinho.html', 'App fecha sozinho'),
    ),
    dict(
        slug='guia-microfone-nao-funciona.html',
        titulo='Microfone não funciona: chamadas e áudio',
        descricao='Ninguém escuta você na chamada? Veja se é sujeira no microfone, permissão do app, fone conectado ou defeito na peça.',
        resumo='Um teste com o gravador separa microfone quebrado de app com problema. Comece por ele.',
        resposta='Grave um áudio no gravador do celular. Se o áudio sair bom, o microfone funciona e o problema é do app, da permissão ou de um fone conectado. Se sair mudo ou chiado em todos os apps, pode ser a peça.',
        nivel='simples', minutos=15, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['App de gravador do próprio celular.', 'Escova de dente seca e macia.', 'Fone para testar as duas pontas.'],
        pare=['O microfone parar depois de o celular cair ou molhar.', 'O áudio sair com estalo alto e o celular esquentar perto da câmera.'],
        passos=[
            'Grave um áudio de 15 segundos no gravador do celular e escute. Se sair bom, o microfone funciona.',
            'Veja se tem fone de ouvido, fone Bluetooth ou o carro conectado. Com fone ligado, a voz vai para ele e não para o celular.',
            'Limpe os furinhos do microfone com a escova seca. Poeira, película mal colocada e capa grossa tapam a entrada de som.',
            'Confira a permissão do app: Configurações > Apps > (app) > Permissões > Microfone. Sem isso, o app não escuta.',
            'Teste em três lugares: áudio no WhatsApp, chamada normal e vídeo gravado. Isso mostra se o problema é de um app só.',
            'Desligue o “silenciar microfone” e a redução de ruído do app de chamada. Em ambiente barulhento, alguns apps cortam a voz inteira.',
            'Reinicie o celular. Microfone preso por outro app costuma voltar depois do reinício.',
            'Tire capa e película e teste de novo. Muita capa tapa o microfone de baixo, ao lado da entrada de carga.',
            'Se o áudio sair baixo e chiado em todos os apps, faça backup e procure a assistência. Antes, confira se o aparelho está na garantia.',
        ],
        aviso='Não fure nem raspe os furinhos do microfone com agulha. Você corta a membrana e a peça para de funcionar de vez.',
        relacionados=[('guia-som-baixo.html', 'Som baixo no celular'),
                      ('guia-bluetooth-nao-conecta.html', 'Bluetooth não conecta'),
                      ('guia-backup-fotos-contatos.html', 'Backup de fotos e contatos')],
        proximo=('guia-som-baixo.html', 'Som baixo no celular'),
    ),
    dict(
        slug='guia-celular-nao-atualiza.html',
        titulo='Celular não atualiza: erros e o que fazer',
        descricao='Atualização travada, erro de download ou “não há atualização”? Veja espaço, Wi-Fi, data e hora, e o que não fazer com ROM.',
        resumo='Atualização que falha quase sempre é espaço, bateria ou ligação. Veja a ordem certa antes de arriscar.',
        resposta='A atualização precisa de 3 GB a 8 GB livres, bateria acima de 50%, Wi-Fi e data e hora certas. Se o aviso for “seu sistema está atualizado”, o aparelho pode ser de outra região, ou a operadora ainda não liberou a versão.',
        nivel='medio', minutos=30, risco='medio', ambiente='Android e iPhone',
        ferramentas=['Wi-Fi estável.', 'Carregador.', '3 GB a 8 GB livres no armazenamento.'],
        pare=['A atualização parar no meio e o celular ficar na tela da logo.', 'O aparelho reiniciar sozinho durante a instalação e não ligar mais.',
              'Aparecer aviso de sistema modificado ou de garantia perdida.'],
        passos=[
            'Veja o espaço livre. Atualização grande pede de 3 GB a 8 GB. Sem espaço, o download para no meio e dá erro.',
            'Ligue o Wi-Fi e deixe o celular na tomada. Muitos sistemas só instalam com bateria acima de 50%.',
            'Coloque data e hora em automático. Data errada faz o servidor recusar o pedido de atualização.',
            'Procure a atualização na mão: Configurações > Atualização de software > Baixar e instalar. Na Motorola e na Xiaomi, o caminho fica em Sistema.',
            'Se aparecer “seu sistema está atualizado”, confira se o aparelho foi comprado no exterior ou se é de operadora. A liberação chega depois nesses casos.',
            'Limpe o cache do app de atualização: Configurações > Apps > Mostrar apps do sistema > Atualização de software > Armazenamento > Limpar cache.',
            'Reinicie o celular e o roteador. Download que trava sempre no mesmo ponto costuma ser a rede.',
            'Não cancele a instalação no meio. Atualização interrompida é a causa mais comum de celular que não liga depois.',
            'Se o aparelho ficar na logo, procure a assistência com a nota fiscal. Não instale ROM de site duvidoso sem saber o modelo exato.',
        ],
        aviso='ROM de site desconhecido, “atualização” por APK e root podem bloquear as atualizações oficiais do aparelho para sempre.',
        relacionados=[('guia-celular-nao-liga.html', 'Celular não liga'),
                      ('guia-backup-fotos-contatos.html', 'Backup de fotos e contatos'),
                      ('guia-liberar-espaco.html', 'Liberar espaço no celular')],
        proximo=('guia-celular-nao-liga.html', 'Celular não liga'),
    ),
]


def _json_ld(g):
    dados = {
        '@context': 'https://schema.org',
        '@type': 'HowTo',
        'name': g['titulo'].split(':')[0],
        'description': g['resumo'],
        'inLanguage': 'pt-BR',
        'totalTime': 'PT%sM' % g['minutos'],
        'step': [{'@type': 'HowToStep', 'position': i + 1, 'text': p}
                 for i, p in enumerate(g['passos'])],
    }
    return '<script type="application/ld+json">\n' + json.dumps(dados, ensure_ascii=False, indent=1) + '\n</script>'


def _svg(nome):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICONES.get(nome, PADRAO)


def cria_guias():
    nomes_nivel = {'simples': 'Simples', 'medio': 'Médio', 'avancado': 'Avançado'}
    nomes_risco = {'seguro': 'baixo', 'medio': 'médio', 'alto': 'alto'}
    for g in GUIAS:
        if (RAIZ / g['slug']).exists():
            print('ja existe:', g['slug'])
            continue
        c = ['    <div class="hero">',
             '      <h1>%s</h1>' % L.esc(g['titulo']),
             '      <p>%s</p>' % L.esc(g['resumo']),
             '      <div class="guia-meta"><span>Nível: <b class="nivel nivel-%s">%s</b></span><span>Tempo: %s min</span><span class="risco-%s">Risco: %s</span><span>Funciona em: %s</span><span>Revisado em dez/2026</span></div>'
             % (g['nivel'], nomes_nivel[g['nivel']], g['minutos'], g['risco'], nomes_risco[g['risco']], L.esc(g['ambiente'])),
             '    </div>',
             '    <div class="resposta-rapida"><b>Resposta rápida</b><p>%s</p></div>' % L.esc(g['resposta']),
             '    <article class="cartao guia">',
             '      <h2 class="oculto">Passo a passo</h2>',
             '      <div class="guia-pre">',
             '        <div class="ferramentas"><b><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94z"/></svg>Ferramentas</b><ul>%s</ul></div>'
             % ''.join('<li><span>%s</span></li>' % L.esc(x) for x in g['ferramentas']),
             '        <div class="pare-se"><b><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l9.5 17H2.5z"/><path d="M12 9v5M12 17h.01"/></svg>Pare se…</b><ul>%s</ul></div>'
             % ''.join('<li><span>%s</span></li>' % L.esc(x) for x in g['pare']),
             '      </div>',
             '      <ol>',
             ]
        c += ['        <li><span>%s</span></li>' % L.esc(p) for p in g['passos']]
        c += ['      </ol>',
              '      <div class="guia-ajudou"><b>Resolveu?</b><span>Manda para quem está com o mesmo problema.</span></div>',
              '    </article>',
              '    <p class="aviso">%s</p>' % L.esc(g['aviso']),
              '    <div class="nao-resolveu"><b>Não resolveu?</b><p>Veja o próximo caso parecido:</p><ul>%s</ul></div>'
              % ''.join('<li><a href="%s">%s</a></li>' % (u, L.esc(t)) for u, t in g['relacionados']),
              '    <div class="guia-fim"><a class="botao-sec" href="guias.html">Ver todos os guias</a></div>',
              '    <a class="guia-proximo" href="%s"><small>Próximo guia</small><b>%s</b></a>' % (g['proximo'][0], L.esc(g['proximo'][1])),
              '    <a class="voltar" href="guias.html">← Ver todos os guias</a>',
              '']
        L.montar(g['slug'], g['titulo'], g['descricao'], '\n'.join(c), _json_ld(g))
        print('criado:', g['slug'])


def atualiza_guias():
    arq = RAIZ / 'guias.html'
    t = arq.read_text(encoding='utf-8')
    # 1. um icone por guia na lista
    def troca(m):
        return m.group(1) + ICONES.get(m.group(2), PADRAO) + m.group(3)
    t = re.sub(r'(<a class="cartao resultado guia-lista" href="([^"]+)"[^>]*><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">)(.*?)(</svg>)',
               lambda m: m.group(1) + ICONES.get(m.group(2), PADRAO) + m.group(4), t, flags=re.S)
    # 2. cartoes dos guias novos
    faltando = [g for g in GUIAS if 'href="%s"' % g['slug'] not in t]
    if faltando:
        nomes_nivel = {'simples': 'Simples', 'medio': 'Médio', 'avancado': 'Avançado'}
        linhas = []
        for g in faltando:
            linhas.append('      <a class="cartao resultado guia-lista" href="%s" data-nivel="%s"><span class="ico">%s</span><span class="data">Passo a passo</span><h3>%s<b class="nivel nivel-%s">%s</b></h3><p>%s</p><span class="ler">Ler o guia →</span></a>'
                          % (g['slug'], g['nivel'], _svg(g['slug']), L.esc(g['titulo']), g['nivel'], nomes_nivel[g['nivel']], L.esc(g['resumo'])))
        marca = '      <p class="aviso" id="guia-vazio" hidden>'
        t = t.replace(marca, '\n'.join(linhas) + '\n' + marca, 1)
    # 3. JSON-LD com todos os guias da lista
    def ld(m):
        dados = json.loads(m.group(1))
        itens = re.findall(r'<a class="cartao resultado guia-lista" href="([^"]+)"[^>]*>.*?<h3>(.*?)<b class=', t, re.S)
        dados['mainEntity']['itemListElement'] = [
            {'@type': 'ListItem', 'position': i + 1, 'name': re.sub(r'\s+', ' ', nome).strip(),
             'url': BASE + url} for i, (url, nome) in enumerate(itens)]
        return '<script type="application/ld+json">\n' + json.dumps(dados, ensure_ascii=False, indent=1) + '\n</script>'
    t = re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', ld, t, count=1, flags=re.S)
    arq.write_text(t, encoding='utf-8')
    print('guias.html: %d guias na lista' % len(re.findall(r'class="cartao resultado guia-lista"', t)))


POPULARES = [
    ('guia-celular-lento.html', 'Celular lento', '9 testes na ordem'),
    ('guia-liberar-espaco.html', 'Celular cheio', 'Liberar espaço'),
    ('guia-bateria-durando-mais.html', 'Bateria fraca', 'Durar o dia todo'),
    ('guia-wifi-nao-conecta.html', 'Wi-Fi não conecta', 'O que testar'),
    ('guia-bateria-nao-carrega.html', 'Não carrega', '9 testes'),
    ('guia-notificacoes-nao-chegam.html', 'Sem notificação', 'O que fazer'),
    ('guia-celular-com-anuncios.html', 'Com anúncios', 'Achar o app'),
    ('guia-dados-moveis-sem-internet.html', 'Sem internet', 'Dados móveis'),
]


def atualiza_index():
    arq = RAIZ / 'index.html'
    t = arq.read_text(encoding='utf-8')
    if 'id="mais-guias"' in t:
        print('index.html: seção já existe')
        return
    total = len(re.findall(r'class="cartao resultado guia-lista"', (RAIZ / 'guias.html').read_text(encoding='utf-8')))
    cards = '\n'.join(
        '        <a class="bus-card" href="%s"><span class="bus-ico">%s</span><b>%s</b><small>%s</small></a>'
        % (slug, _svg(slug), titulo, sub) for slug, titulo, sub in POPULARES)
    secao = ('    <section id="mais-guias" aria-labelledby="mais-guias-t">\n'
             '      <h2 id="mais-guias-t">Mais buscados</h2>\n'
             '      <p>Os guias que mais resolvem o problema do dia. Escolha o seu caso.</p>\n'
             '      <div class="buscados">\n' + cards + '\n      </div>\n'
             '      <a class="ver-todos" href="guias.html">Ver os %d guias →</a>\n'
             '    </section>\n\n' % total)
    marca = '    <!-- ====== DICAS: copie um bloco'
    t = t.replace(marca, secao + marca, 1)
    arq.write_text(t, encoding='utf-8')
    print('index.html: seção Mais buscados')


CSS = """
/* ====== v0.24: guias mais buscados na pagina inicial ====== */
.buscados { display: grid; grid-template-columns: repeat(auto-fill, minmax(148px, 1fr)); gap: 10px; }
.bus-card { display: grid; gap: 6px; padding: 14px; border-radius: 18px; border: 1px solid var(--linha); background: var(--cartao); box-shadow: var(--sombra-cartao); color: var(--texto); text-decoration: none; transition: transform .2s, border-color .2s; }
.bus-card:hover, .bus-card:focus-visible { transform: translateY(-3px); border-color: var(--marca); }
.bus-ico { display: grid; place-items: center; width: 34px; height: 34px; border-radius: 11px; background: color-mix(in srgb, var(--marca) 82%, var(--cartao)); }
.bus-ico svg { width: 20px; height: 20px; fill: none; stroke: #16202e; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.bus-card b { font-size: .95rem; line-height: 1.2; }
.bus-card small { color: var(--suave); font-size: .78rem; }
.ver-todos { display: inline-flex; align-items: center; gap: 8px; margin-top: 14px; font-weight: 700; }
"""


def atualiza_css():
    arq = RAIZ / 'estilo.css'
    t = arq.read_text(encoding='utf-8')
    if 'v0.24' in t:
        print('estilo.css: v0.24 ja existe')
        return
    arq.write_text(t.rstrip('\n') + '\n' + CSS, encoding='utf-8')
    print('estilo.css: bloco v0.24')


# ---------- corrige o JSON-LD errado que veio de outro guia ----------
def corrige_json_ld():
    import glob
    alvos = ['guia-celular-esquentando.html', 'guia-celular-lento.html',
             'guia-notificacoes-nao-chegam.html', 'guia-som-baixo.html',
             'guia-wifi-nao-conecta.html']
    for nome in alvos:
        p = RAIZ / nome
        t = p.read_text(encoding='utf-8')
        blocos = re.findall(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', t, re.S)
        if len(blocos) < 2:
            continue
        for b in blocos:
            d = json.loads(b)
            if d.get('@type') == 'HowTo' and d.get('name') == 'Resolver Wi-Fi lento':
                t = t.replace('<script type="application/ld+json">\n' + b + '\n</script>\n', '', 1)
        p.write_text(t, encoding='utf-8')
        print('JSON-LD limpo:', nome)


if __name__ == '__main__':
    corrige_json_ld()
    cria_guias()
    atualiza_guias()
    atualiza_index()
    atualiza_css()
