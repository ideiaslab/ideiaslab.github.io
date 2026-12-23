#!/usr/bin/env python3
"""Publica 6 guias novos e liga os guias antigos, os temas e as marcas entre si.

Rode com: python3 scripts/semana_guias.py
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

ICONES = {
    'guia-celular-roubado.html': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    'guia-touch-nao-funciona.html': '<path d="M9 11V5a2 2 0 0 1 4 0v6"/><path d="M13 11V4a2 2 0 0 1 4 0v7"/><path d="M17 11V6a2 2 0 0 1 4 0v9a7 7 0 0 1-14 0v-3a2 2 0 0 1 4 0"/>',
    'guia-camera-nao-abre.html': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/><path d="M2 2l20 20"/>',
    'guia-celular-nao-vibra.html': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M3 8v8M21 8v8"/>',
    'guia-app-nao-abre.html': '<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>',
    'guia-celular-nao-recebe-ligacoes.html': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2 4.2 2 2 0 0 1 4 2h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .8 2.9a2 2 0 0 1-.5 2.1L8 10a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.4 1.9.7 2.9.8A2 2 0 0 1 22 16.9z"/>',
}

GUIAS = [
    dict(
        slug='guia-celular-roubado.html',
        titulo='Celular roubado ou perdido: o que fazer',
        descricao='Celular roubado ou perdido? Bloqueie o aparelho, a linha e as contas na ordem certa, e evite o golpe do resgate.',
        resumo='Bloqueie o aparelho, a linha e as contas na ordem certa. Cada minuto conta.',
        resposta='Use o Encontrar meu aparelho para bloquear e, se preciso, apagar o celular. Depois peça o bloqueio do IMEI à operadora e troque as senhas das contas que estavam no aparelho.',
        nivel='simples', minutos=20, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Outro celular ou computador com internet.', 'Caixa ou nota fiscal com o número do IMEI.'],
        pare=['Alguém pedir senha, código do SMS ou dinheiro para devolver o aparelho.',
              'Chegar mensagem com link de “rastreamento” do celular.',
              'O banco ligar pedindo para instalar um app de segurança.'],
        passos=[
            'Abra o Encontrar meu aparelho pelo site: google.com/android/find no Android, ou icloud.com/find no iPhone. Veja a última localização.',
            'Bloqueie o aparelho pelo mesmo site e escreva uma mensagem com um telefone de contato para aparecer na tela.',
            'Se o aparelho não vai voltar, apague os dados pelo mesmo site. Faça isso só depois de salvar o que precisar.',
            'Peça o bloqueio do IMEI à operadora e anote o protocolo. Aparelho com IMEI bloqueado não funciona em nenhuma operadora do país.',
            'Faça o boletim de ocorrência. A operadora, o seguro e a polícia pedem o número do boletim.',
            'Troque a senha da conta Google ou iCloud e ative a verificação em duas etapas. Sem isso, o ladrão entra no seu e-mail.',
            'Troque as senhas do banco, do WhatsApp e das redes sociais. Ative a verificação em duas etapas em todas.',
            'Peça um chip novo à operadora com o mesmo número. O código de confirmação do WhatsApp só chega no chip novo.',
            'Avise os contatos. Pedir dinheiro em nome de quem perdeu o celular é o golpe mais comum depois do roubo.',
            'Guarde a nota fiscal e o número do IMEI. Isso ajuda no seguro e na recuperação do aparelho.',
        ],
        aviso='Não pague resgate e não marque encontro para recuperar o aparelho. Entregue o caso à polícia.',
        relacionados=[('guia-esqueci-senha-celular.html', 'Esqueci a senha do celular'),
                      ('guia-limpar-contas-antigas.html', 'Limpar apps e contas antigas'),
                      ('guia-backup-fotos-contatos.html', 'Backup de fotos e contatos')],
        proximo=('guia-esqueci-senha-celular.html', 'Esqueci a senha do celular'),
        tema='tema-seguranca.html',
    ),
    dict(
        slug='guia-touch-nao-funciona.html',
        titulo='Touch não funciona: o que testar',
        descricao='Toque que falha, parte da tela morta ou tela que não responde: veja a ordem certa dos testes antes da assistência.',
        resumo='Toque que falha em um ponto, ou em toda a tela? O teste certo mostra se é película, app ou peça.',
        resposta='Limpe a tela, tire a película e reinicie. Se o toque falhar só em um ponto, é a camada de toque. Se falhar em tudo, teste no modo seguro para separar app de sistema.',
        nivel='simples', minutos=20, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Pano de microfibra seco.', 'Nenhum app novo.'],
        pare=['O aparelho ficar quente perto da câmera e a tela dar listras.',
              'O toque funcionar sozinho, como se alguém apertasse a tela.',
              'O celular cair ou levar pressão no bolso e a falha começar depois disso.'],
        passos=[
            'Limpe a tela com pano de microfibra seco. Gordura e gota de água atrapalham o toque.',
            'Tire a película e a capa e teste de novo. Película barata e capa que aperta a borda travam o toque.',
            'Seque as mãos. Toque com dedo molhado falha em quase todo aparelho.',
            'Reinicie o celular. Toque preso por app costuma voltar ao normal.',
            'Abra três apps diferentes e teste o toque. Se falhar só em um, o problema é do app.',
            'Ligue o modo seguro: segure o botão de desligar e toque em “Modo seguro”. Se o toque voltar, um app instalado é a causa.',
            'Se o toque falhar em tudo, inclusive no modo seguro, faça backup e restaure o celular de fábrica.',
            'Veja se o aparelho levou queda ou pressão. Faixa morta na tela é peça, não software.',
            'Teste com uma caneta de toque. Se a caneta funciona e o dedo não, procure a assistência.',
        ],
        aviso='Não use secador nem congelador para “consertar” o toque. O calor e a umidade estragam a tela.',
        relacionados=[('guia-tela-preta.html', 'Celular com tela preta'),
                      ('guia-trocar-tela.html', 'Trocar a tela do celular'),
                      ('guia-camera-nao-abre.html', 'Câmera não abre')],
        proximo=('guia-tela-preta.html', 'Celular com tela preta'),
        tema='tema-camera-tela.html',
    ),
    dict(
        slug='guia-camera-nao-abre.html',
        titulo='Câmera não abre ou fica preta',
        descricao='Câmera que fecha sozinha, tela preta ou aviso de falha: veja o que testar antes de pagar uma assistência.',
        resumo='Câmera que fecha sozinha quase sempre é app ou permissão. Veja a ordem dos testes.',
        resposta='Reinicie o celular e limpe o cache do app de câmera. Se outro app abrir a câmera, o problema é do app de câmera. Se nenhum abrir, pode ser a peça.',
        nivel='simples', minutos=20, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Outro app que use a câmera, como o WhatsApp.'],
        pare=['A lente estiver trincada ou entrar poeira por dentro.',
              'O celular esquentar muito e a câmera parar em seguida.',
              'Aparecer “falha da câmera” logo depois de o aparelho cair.'],
        passos=[
            'Feche todos os apps: abra a lista de apps recentes e feche a lista inteira.',
            'Reinicie o celular. A câmera fica travada quando outro app a usa e não solta.',
            'Limpe o cache: Configurações > Apps > Câmera > Armazenamento > Limpar cache. Não toque em “Limpar dados” sem salvar as fotos.',
            'Confira a permissão: Configurações > Apps > Câmera > Permissões > Câmera.',
            'Abra a câmera pelo WhatsApp ou pelo Instagram. Se abrir, o problema é do app de câmera.',
            'Tire a película da lente e a capa. Película grossa e capa mal cortada tapam a lente.',
            'Atualize o app de câmera e o sistema pela loja oficial.',
            'Ligue o modo seguro e teste. Se a câmera abrir, um app instalado está atrapalhando.',
            'Faça backup dos arquivos e restaure o aparelho de fábrica. Isso resolve a maior parte dos erros de software.',
            'Se continuar preta, é peça. Peça orçamento e confira a garantia antes de autorizar o conserto.',
        ],
        aviso='Não aponte a câmera para o sol nem para laser. Isso queima o sensor e não tem conserto.',
        relacionados=[('guia-camera-embacada.html', 'Câmera embaçada'),
                      ('guia-trocar-tela.html', 'Trocar a tela do celular'),
                      ('guia-app-nao-abre.html', 'App não abre')],
        proximo=('guia-camera-embacada.html', 'Câmera embaçada'),
        tema='tema-camera-tela.html',
    ),
    dict(
        slug='guia-celular-nao-vibra.html',
        titulo='Celular não vibra: o que testar',
        descricao='O celular parou de vibrar? Veja modo silencioso, ajustes de vibração e o teste que separa app de defeito na peça.',
        resumo='Vibração fraca ou nenhuma vibração: veja os ajustes antes de pensar em peça.',
        resposta='Veja primeiro o modo silencioso e o “não perturbe”. Depois confira os ajustes de vibração e teste no modo seguro. Se nada vibrar, pode ser o motor de vibração.',
        nivel='simples', minutos=15, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Nenhuma. Só o celular.'],
        pare=['O aparelho tiver caído e o motor fazer barulho solto.',
              'A vibração voltar sozinha e o celular esquentar na parte de baixo.'],
        passos=[
            'Tire o celular do modo silencioso e do “não perturbe”. Os dois cortam a vibração.',
            'Abra Configurações > Sons e vibração. Confira a vibração de chamada, de notificação e do teclado.',
            'Ajuste a intensidade da vibração, se o aparelho tiver essa opção. Intensidade baixa parece que não vibra.',
            'Reinicie o celular. Vibração presa por app volta depois do reinício.',
            'Teste pelo próprio sistema: Configurações > Sons e vibração > Vibração de chamada.',
            'Instale um app de teste de vibração da loja oficial, teste e desinstale depois.',
            'Tire a capa. Capa muito grossa abafa a vibração, mas não a desliga.',
            'Veja se o aparelho caiu ou levou pancada. Motor solto é defeito comum depois de queda.',
            'Ligue o modo seguro e teste. Se vibrar, um app instalado está bloqueando.',
            'Se nada vibrar, leve à assistência. O motor é peça barata, mas exige abrir o aparelho.',
        ],
        aviso='Não bata no celular para “descolar” a vibração. Você solta o motor e o problema aumenta.',
        relacionados=[('guia-som-baixo.html', 'Som baixo no celular'),
                      ('guia-notificacoes-nao-chegam.html', 'Notificações não chegam'),
                      ('guia-celular-nao-recebe-ligacoes.html', 'Celular não recebe chamadas')],
        proximo=('guia-som-baixo.html', 'Som baixo no celular'),
        tema='tema-sistema.html',
    ),
    dict(
        slug='guia-app-nao-abre.html',
        titulo='App não abre: como resolver',
        descricao='App que fecha, trava na tela de abertura ou dá erro: veja como separar problema do app, da conta e do sistema.',
        resumo='App que fecha sozinho quase sempre é cache, espaço ou versão velha. Veja a ordem.',
        resposta='Atualize o app e reinicie o celular. Se só um app falha, limpe o cache dele. Se todos falham, veja espaço livre e atualização do sistema.',
        nivel='simples', minutos=15, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Loja oficial de apps.', '1 GB livre no armazenamento.'],
        pare=['O app pedir a senha do banco fora do app do banco.',
              'Aparecer aviso de “versão modificada” e pedir para instalar outro arquivo.',
              'O celular esquentar e reiniciar sempre que você abre o app.'],
        passos=[
            'Reinicie o celular. Metade dos apps que travam voltam ao normal.',
            'Veja o espaço livre. Com menos de 1 GB livre, app não abre nem atualiza.',
            'Atualize o app pela loja oficial. Versão velha quebra quando o sistema muda.',
            'Limpe o cache: Configurações > Apps > (app) > Armazenamento > Limpar cache.',
            'Se o app abre e trava na conta, saia e entre de novo. Senha trocada em outro aparelho derruba a sessão.',
            'Desinstale e instale de novo. Isso apaga os dados do app; faça só se aceitar perder o que está dentro.',
            'Teste outro app do mesmo tipo. Se todos falham, o problema é do sistema ou do espaço.',
            'Ligue o modo seguro e abra o app. Se abrir, um app de terceiro atrapalha.',
            'Confira data e hora no automático. Data errada impede o app de conectar no servidor.',
            'Se só um app falha e nada resolve, o problema é do app. Procure o suporte e espere a atualização.',
        ],
        aviso='Baixar “versão modificada” do app para resolver é o caminho mais curto para perder a conta e os dados.',
        relacionados=[('guia-app-nao-instala.html', 'App não instala: os erros'),
                      ('guia-app-fecha-sozinho.html', 'App fecha sozinho'),
                      ('guia-liberar-espaco.html', 'Liberar espaço no celular')],
        proximo=('guia-app-nao-instala.html', 'App não instala: os erros'),
        tema='tema-sistema.html',
    ),
    dict(
        slug='guia-celular-nao-recebe-ligacoes.html',
        titulo='Celular não recebe chamadas: o que testar',
        descricao='Chamada cai na caixa postal ou nem toca? Veja o que testar no celular e na linha, na ordem certa, sem trocar de chip.',
        resumo='Chamada que cai direto na caixa postal quase sempre é desvio, bloqueio ou conta da operadora.',
        resposta='Veja o modo avião, o “não perturbe” e o desvio de chamada. Depois teste o chip em outro celular. Se lá tocar, o problema é no seu aparelho.',
        nivel='simples', minutos=15, risco='seguro', ambiente='Android e iPhone',
        ferramentas=['Outro celular para testar o chip.', 'App ou site da operadora.'],
        pare=['A linha estiver cancelada ou o número tiver sido portado sem você pedir.',
              'Chegar cobrança de serviços que você não contratou.'],
        passos=[
            'Confira o sinal. Sem sinal, ninguém consegue ligar para você.',
            'Desligue o modo avião e o “não perturbe”. O “não perturbe” manda chamada direto para a caixa postal.',
            'Veja o desvio de chamada: app do telefone > Configurações > Contas > Desvio de chamada. Desligue.',
            'Veja se o número está bloqueado: app do telefone > Configurações > Números bloqueados.',
            'Teste o chip em outro celular. Se a chamada tocar lá, o problema é no aparelho.',
            'Confira a conta da operadora. Linha pré-paga sem crédito e linha suspensa não recebem chamada.',
            'Veja se o 4G ou 5G está ligado. Em algumas operadoras a chamada usa o VoLTE e falha quando o 4G está desligado.',
            'Reinicie o celular. Depois desligue, tire o chip, limpe o contato e recoloque.',
            'Atualize o sistema. Falha de chamada em versão antiga é comum em aparelho comprado fora do país.',
            'Se nada resolver, chame a operadora e peça para conferir o roteamento da linha. Anote o protocolo.',
        ],
        aviso='Não use app de “segunda linha” para resolver. Ele só esconde o problema e ainda pede acesso às suas chamadas.',
        relacionados=[('guia-chip-sem-sinal.html', 'Celular sem sinal: o que testar'),
                      ('guia-dados-moveis-sem-internet.html', 'Dados móveis não funcionam'),
                      ('guia-notificacoes-nao-chegam.html', 'Notificações não chegam')],
        proximo=('guia-chip-sem-sinal.html', 'Celular sem sinal'),
        tema='tema-sistema.html',
    ),
]

NIVEL = {'simples': 'Simples', 'medio': 'Médio', 'avancado': 'Avançado'}
RISCO = {'seguro': 'baixo', 'medio': 'médio', 'alto': 'alto'}


def svg(slug):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICONES.get(slug, '')


def cria(g):
    if (RAIZ / g['slug']).exists():
        print('ja existe:', g['slug'])
        return
    c = ['    <div class="hero">',
         '      <h1>%s</h1>' % L.esc(g['titulo']),
         '      <p>%s</p>' % L.esc(g['resumo']),
         '      <div class="guia-meta"><span>Nível: <b class="nivel nivel-%s">%s</b></span><span>Tempo: %s min</span><span class="risco-%s">Risco: %s</span><span>Funciona em: %s</span><span>Revisado em dez/2026</span></div>'
         % (g['nivel'], NIVEL[g['nivel']], g['minutos'], g['risco'], RISCO[g['risco']], L.esc(g['ambiente'])),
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
         '      <ol>']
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
    ld = L._json_ld({'titulo': g['titulo'].split(':')[0], 'resumo': g['resumo'],
                     'minutos': g['minutos'], 'passos': g['passos']})
    L.montar(g['slug'], g['titulo'], g['descricao'], '\n'.join(c), ld)
    print('criado:', g['slug'])


def cartao(g, tema=False):
    if tema:
        return ('      <a class="cartao resultado guia-lista" href="%s"><span class="ico">%s</span><span class="data">Guia %s</span><h3>%s</h3><p>%s</p><span class="ler">Abrir →</span></a>'
                % (g['slug'], svg(g['slug']), NIVEL[g['nivel']].lower(), L.esc(g['titulo']), L.esc(g['resumo'])))
    return ('      <a class="cartao resultado guia-lista" href="%s" data-nivel="%s"><span class="ico">%s</span><span class="data">Passo a passo</span><h3>%s<b class="nivel nivel-%s">%s</b></h3><p>%s</p><span class="ler">Ler o guia →</span></a>'
            % (g['slug'], g['nivel'], svg(g['slug']), L.esc(g['titulo']), g['nivel'], NIVEL[g['nivel']], L.esc(g['resumo'])))


def guias_html():
    arq = RAIZ / 'guias.html'
    t = arq.read_text(encoding='utf-8')
    falta = [g for g in GUIAS if 'href="%s"' % g['slug'] not in t]
    if falta:
        linhas = '\n'.join(cartao(g) for g in falta)
        marca = '      <p class="aviso" id="guia-vazio" hidden>'
        t = t.replace(marca, linhas + '\n' + marca, 1)
    # JSON-LD com a lista certa
    def ld(m):
        dados = json.loads(m.group(1))
        itens = re.findall(r'<a class="cartao resultado guia-lista" href="([^"]+)"[^>]*>.*?<h3>(.*?)<b class=', t, re.S)
        dados['mainEntity']['itemListElement'] = [
            {'@type': 'ListItem', 'position': i + 1,
             'name': re.sub(r'\s+', ' ', nome).strip(), 'url': BASE + url}
            for i, (url, nome) in enumerate(itens)]
        return '<script type="application/ld+json">\n' + json.dumps(dados, ensure_ascii=False, indent=1) + '\n</script>'
    t = re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', ld, t, count=1, flags=re.S)
    arq.write_text(t, encoding='utf-8')
    print('guias.html:', len(re.findall(r'class="cartao resultado guia-lista"', t)), 'guias')


def temas():
    for tema in {'tema-seguranca.html', 'tema-camera-tela.html', 'tema-sistema.html'}:
        arq = RAIZ / tema
        t = arq.read_text(encoding='utf-8')
        novos = [g for g in GUIAS if g['tema'] == tema and 'href="%s"' % g['slug'] not in t]
        if not novos:
            continue
        bloco = '\n'.join(cartao(g, tema=True) for g in novos)
        marca = '      <div class="guia-fim"><a class="botao-sec" href="temas.html">'
        t = t.replace(marca, bloco + '\n' + marca, 1)
        arq.write_text(t, encoding='utf-8')
        print(tema, '+', len(novos), 'guias')


def marcas():
    extras = [('guia-celular-roubado.html', 'Celular roubado ou perdido: o que fazer'),
              ('guia-touch-nao-funciona.html', 'Touch não funciona: o que testar'),
              ('guia-camera-nao-abre.html', 'Câmera não abre ou fica preta'),
              ('guia-celular-nao-recebe-ligacoes.html', 'Celular não recebe chamadas')]
    for marca in ('marca-samsung.html', 'marca-xiaomi.html', 'marca-motorola.html'):
        arq = RAIZ / marca
        t = arq.read_text(encoding='utf-8')
        add = [x for x in extras if 'href="%s"' % x[0] not in t]
        if add:
            itens = ''.join('<li><a href="%s">%s</a></li>\n' % x for x in add)
            t = t.replace('</ul>', itens + '</ul>', 1)
        arq.write_text(t, encoding='utf-8')
        print(marca, '+', len(add), 'links')


def contagens():
    total_guias = len(list(RAIZ.glob('guia-*.html')))
    total_paginas = len([p for p in RAIZ.glob('*.html') if not p.name.startswith('google')])
    sobre = RAIZ / 'sobre.html'
    t = sobre.read_text(encoding='utf-8')
    t = re.sub(r'data-alvo="\d+">0</b><span>guias', 'data-alvo="%d">0</b><span>guias' % total_guias, t)
    t = re.sub(r'data-alvo="\d+">0</b><span>páginas', 'data-alvo="%d">0</b><span>páginas' % total_paginas, t)
    sobre.write_text(t, encoding='utf-8')
    for nome in ('index.html', 'novidades.html', 'guias.html'):
        arq = RAIZ / nome
        s = arq.read_text(encoding='utf-8')
        novo = re.sub(r'\b\d+ guias\b', '%d guias' % total_guias, s)
        arq.write_text(novo, encoding='utf-8')
    print('contagens:', total_guias, 'guias,', total_paginas, 'paginas')


def rodape():
    for p in RAIZ.glob('*.html'):
        t = p.read_text(encoding='utf-8')
        novo = t
        if 'href="comprar-celular-por-preco.html"' not in novo:
            novo = novo.replace('<a href="guia-root.html">Root: visão geral</a>',
                                '<a href="guia-root.html">Root: visão geral</a><a href="comprar-celular-por-preco.html">Celular por preço</a>')
        if 'href="privacidade.html"' not in novo:
            novo = novo.replace('<a href="salvos.html">Minhas dicas</a>',
                                '<a href="salvos.html">Minhas dicas</a><a href="privacidade.html">Privacidade</a>')
        if novo != t:
            p.write_text(novo, encoding='utf-8')


if __name__ == '__main__':
    for g in GUIAS:
        cria(g)
    guias_html()
    temas()
    marcas()
    rodape()
    contagens()
