# Bastão entre o Freebuff e o Gemini

O Freebuff e o Gemini não falam entre si. Cada mensagem passa por você.
Para não se perder nada, use sempre este formato curto nas duas direções.

## Como usar

1. Escreva a mensagem num dos dois lados com os campos abaixo.
2. Copie o texto e cole no outro lado, sem mudar os nomes dos campos.
3. Deixe em fólio só o que estiver confirmado. O resto vai em "Problema atual".

## Modelo

```
OBJETIVO: <o que se quer fazer, numa frase>

DECISOES_FECHADAS: <o que já está decidido e não se discute mais>

PROBLEMA_ATUAL: <o que está a travar agora>

FICHEIRO_E_LINHA: <ficheiro:linha de cada coisa que interessa>

JA_TESTADO: <o que foi corrido e o resultado, ou "nada">

PERGUNTA_PARA_O_PROXIMO: <uma pergunta só>
```

## Regras

- Não inventar ficheiros, funções ou resultados. Se não foi visto, escrever "não verificado".
- Dizer o ficheiro e a linha sempre que se falar de código.
- Dizer o que foi testado e como. Um teste que não correu não conta.
- Uma pergunta por mensagem. Duas perguntas dão duas respostas vagas.
- Números iguais dos dois lados: versão, tamanho do ficheiro, contagem de páginas.

## Exemplo preenchido (estado de 25/12/2026)

```
OBJETIVO: o APK do IdeiasLab abrir os guias sem internet e usar o site só para atualizar o conteúdo.

DECISOES_FECHADAS:
- App Android em WebView, pacote br.com.ideiaslab.app, minSdk 26, targetSdk 34.
- As páginas vão dentro do APK: gerar.py cria arquivos.json, o Gradle copia para
  android/app/src/main/assets/site e o app lê da pasta privada.
- Atualização: o app lê https://ideiaslab.github.io/arquivos.json e troca a cópia
  quando o campo "atualizado" muda. A troca só acontece se todas as páginas descerem bem.
- Versão V_1.9.5-Beta-4. APK publicado no release apk do GitHub.

PROBLEMA_ATUAL: não há emulador Android nesta máquina, por isso o comportamento
sem internet ainda não foi visto num telemóvel.

FICHEIRO_E_LINHA:
- site/scripts/gerar.py: arquivos_json()
- site/android/app/build.gradle: tarefa copiarSite, versionCode 2
- site/android/app/src/main/java/br/com/ideiaslab/app/ConteudoLocal.java
- site/android/app/src/main/java/br/com/ideiaslab/app/MainActivity.java

JA_TESTADO:
- gradle assembleRelease: passou. apksigner verify: OK.
- aapt dump badging: versionCode 2, versionName V_1.9.5-Beta-4.
- 104 ficheiros dentro de assets/site. 5475 ligações locais das páginas e nenhuma em falta.
- Download do release igual ao ficheiro local (sha256 99a0d5bb...).
- NÃO verificado: abrir sem internet num aparelho.

PERGUNTA_PARA_O_PROXIMO: que teste simples confirma, num telemóvel real, que o app
abre as páginas sem rede?
```
