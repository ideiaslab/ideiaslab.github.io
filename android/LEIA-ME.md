# App do IdeiasLab

O app guarda as paginas do site dentro de si. Os guias abrem sem internet.

## Como funciona

1. `python3 scripts/gerar.py`, na pasta do site, cria `arquivos.json` com a lista dos
   ficheiros que o app deve guardar (paginas, estilos, scripts, dados e imagens).
2. Ao compilar, a tarefa `copiarSite` copia esses ficheiros para `app/src/main/assets/site`.
3. Na primeira abertura, o app copia os ficheiros dos assets para a pasta privada do app.
4. O WebView abre `https://appassets.androidplatform.net/index.html`. O app responde a
   esse endereco com os ficheiros da pasta privada, por isso o JavaScript e as buscas
   internas funcionam como no site.
5. Quando tem internet, o app le `https://ideiaslab.github.io/arquivos.json`. Se o campo
   `atualizado` for diferente do que tem guardado, desce as paginas novas, guarda numa
   pasta temporaria e troca a copia antiga pela nova. A troca so acontece quando todas
   as paginas descem bem.

O `versionCode` fica em `app/build.gradle` e deve subir antes de publicar uma versao nova.
O `versionName` vem do campo `versao` de `arquivos.json`.

## Compilar

1. Instale o Java 17 e o Android SDK (platform 34 e build-tools 34.0.0).
2. Rode `python3 scripts/gerar.py` na pasta do site.
3. Na pasta `android`, rode `gradle assembleRelease`.
4. O APK fica em `app/build/outputs/apk/release/app-release.apk`.

## Compilar no GitHub Actions

O ficheiro `github-workflow-apk.yml` e o workflow pronto. Para o ativar, mova-o para
`.github/workflows/apk.yml` e faca o envio com um token que tenha a permissao `workflow`.

O workflow gera o APK a cada envio para a `main` e publica o ficheiro `IdeiasLab.apk`
num release com a etiqueta `apk`.

## Assinatura

O APK usa hoje a chave de debug do Android. Serve para testar e para instalar por link.

Para publicar de verdade, crie uma chave propria:

```
keytool -genkey -v -keystore ideiaslab.jks -alias ideiaslab -keyalg RSA -keysize 2048 -validity 10000
```

Guarde a chave fora do repositorio e passe a assinar com ela. Se a chave mudar, o
telemovel nao aceita a atualizacao por cima da versao antiga.
