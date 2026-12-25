# App do IdeiasLab

Este app abre o site do IdeiasLab num WebView.

## Compilar

1. Instale o Java 17 e o Android SDK (platform 34 e build-tools 34.0.0).
2. Na pasta `android`, rode `gradle assembleRelease`.
3. O APK fica em `app/build/outputs/apk/release/app-release.apk`.

## Compilar no GitHub Actions

O ficheiro `github-workflow-apk.yml` é o workflow pronto. Para o ativar, mova-o para `.github/workflows/apk.yml` e faça o envio com um token que tenha a permissão `workflow`.

O workflow gera o APK a cada envio para a `main` e publica o ficheiro `IdeiasLab.apk` num release com a etiqueta `apk`.

## Assinatura

O APK usa hoje a chave de debug do Android. Serve para testar e para instalar por link.

Para publicar de verdade, crie uma chave própria:

```
keytool -genkey -v -keystore ideiaslab.jks -alias ideiaslab -keyalg RSA -keysize 2048 -validity 10000
```

Guarde a chave fora do repositório e passe a assinar com ela. Se a chave mudar, o telemóvel não aceita a atualização por cima da versão antiga.
