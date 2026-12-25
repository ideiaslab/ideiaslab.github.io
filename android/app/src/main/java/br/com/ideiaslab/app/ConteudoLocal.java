package br.com.ideiaslab.app;

import android.content.Context;
import android.net.Uri;
import android.webkit.WebResourceResponse;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.Locale;

/**
 * Guarda as paginas do site dentro do app.
 *
 * As paginas vao copiadas para os assets do APK e ficam na pasta do app. Quando ha
 * internet, o app desce a versao nova do site e troca a copia antiga pela nova.
 */
public class ConteudoLocal {

    public static final String BASE = "https://ideiaslab.github.io/";
    public static final String CASA = "https://appassets.androidplatform.net/";
    private static final String LISTA = "arquivos.json";
    private static final int ESPERA = 12000;

    /**
     * Resposta para o sw.js. Dentro do app o service worker nao serve para nada: todos os
     * pedidos sao lidos da pasta local, e o sw.js do site, sem rede, mandava tudo para o
     * index.html. Este texto apaga as copias guardadas e desliga o service worker.
     */
    private static final String SEM_SW = "self.addEventListener('install',function(){self.skipWaiting()});"
            + "self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(ks){"
            + "return Promise.all(ks.map(function(k){return caches.delete(k)}))}).then(function(){"
            + "return self.registration.unregister()}))});";

    /** A pasta com as paginas prontas a abrir. */
    public static File pasta(Context c) {
        File dir = new File(c.getFilesDir(), "site");
        if (!new File(dir, "index.html").exists()) {
            File novo = new File(c.getFilesDir(), "site_novo");
            apagar(novo);
            try {
                copiarAssets(c, "site", novo);
            } catch (IOException ignorado) {
                return dir;
            }
            if (new File(novo, "index.html").exists()) {
                apagar(dir);
                if (!novo.renameTo(dir)) {
                    copiarPasta(novo, dir);
                    apagar(novo);
                }
            }
        }
        return dir;
    }

    /**
     * Compara a copia local com o site. Se o site tiver conteudo novo, desce tudo.
     * Devolve true se trocou a copia local.
     */
    public static boolean sincronizar(Context c) {
        File dir = pasta(c);
        try {
            String remoto = texto(BASE + LISTA + "?t=" + System.currentTimeMillis());
            JSONObject json = new JSONObject(remoto);
            String marca = json.optString("atualizado");
            File guardada = new File(dir, LISTA);
            if (guardada.exists()) {
                String marcaLocal = new JSONObject(lerArquivo(guardada)).optString("atualizado");
                if (marcaLocal.length() > 0 && marcaLocal.equals(marca)) {
                    return false;
                }
            }
            JSONArray lista = json.getJSONArray("arquivos");
            File novo = new File(c.getFilesDir(), "site_novo");
            apagar(novo);
            if (!novo.mkdirs()) return false;
            for (int i = 0; i < lista.length(); i++) {
                String nome = lista.getString(i);
                if (nome.contains("..")) continue;
                File alvo = new File(novo, nome);
                File mae = alvo.getParentFile();
                if (mae != null && !mae.exists() && !mae.mkdirs()) return false;
                escrever(alvo, bytes(BASE + nome));
            }
            escrever(new File(novo, LISTA), remoto.getBytes(StandardCharsets.UTF_8));

            File velho = new File(c.getFilesDir(), "site_velho");
            apagar(velho);
            if (!dir.renameTo(velho)) return false;
            if (!novo.renameTo(dir)) {
                velho.renameTo(dir);
                return false;
            }
            apagar(velho);
            return true;
        } catch (Exception erro) {
            apagar(new File(c.getFilesDir(), "site_novo"));
            return false;
        }
    }

    /** Devolve o ficheiro pedido, lido da pasta local. Null quando nao existe. */
    public static WebResourceResponse responder(Context c, Uri endereco) {
        if (endereco == null) return null;
        try {
            String limpo = endereco.getPath();
            if (limpo == null) limpo = "/";
            while (limpo.startsWith("/")) limpo = limpo.substring(1);
            if (limpo.isEmpty()) limpo = "index.html";
            if (limpo.contains("..")) return null;
            if (limpo.equals("sw.js")) {
                return new WebResourceResponse("application/javascript", "utf-8",
                        new java.io.ByteArrayInputStream(SEM_SW.getBytes(StandardCharsets.UTF_8)));
            }
            File f = new File(pasta(c), limpo);
            if (f.isDirectory()) f = new File(f, "index.html");
            if (!f.exists() || !f.isFile()) return null;
            return new WebResourceResponse(tipo(limpo), null, new FileInputStream(f));
        } catch (Exception erro) {
            return null;
        }
    }

    private static String tipo(String nome) {
        String n = nome.toLowerCase(Locale.ROOT);
        if (n.endsWith(".html") || n.endsWith(".htm")) return "text/html";
        if (n.endsWith(".css")) return "text/css";
        if (n.endsWith(".js")) return "application/javascript";
        if (n.endsWith(".json") || n.endsWith(".webmanifest")) return "application/json";
        if (n.endsWith(".png")) return "image/png";
        if (n.endsWith(".jpg") || n.endsWith(".jpeg")) return "image/jpeg";
        if (n.endsWith(".svg")) return "image/svg+xml";
        if (n.endsWith(".webp")) return "image/webp";
        if (n.endsWith(".ico")) return "image/x-icon";
        if (n.endsWith(".woff2")) return "font/woff2";
        if (n.endsWith(".woff")) return "font/woff";
        if (n.endsWith(".xml")) return "application/xml";
        return "text/plain";
    }

    private static void copiarAssets(Context c, String origem, File destino) throws IOException {
        String[] nomes = c.getAssets().list(origem);
        if (nomes == null) return;
        if (!destino.exists() && !destino.mkdirs()) throw new IOException("pasta");
        for (String nome : nomes) {
            String caminho = origem + "/" + nome;
            File alvo = new File(destino, nome);
            String[] fundo = c.getAssets().list(caminho);
            if (fundo != null && fundo.length > 0) {
                copiarAssets(c, caminho, alvo);
            } else {
                try (InputStream entrada = c.getAssets().open(caminho);
                     FileOutputStream saida = new FileOutputStream(alvo)) {
                    byte[] buffer = new byte[8192];
                    int lido;
                    while ((lido = entrada.read(buffer)) > 0) {
                        saida.write(buffer, 0, lido);
                    }
                }
            }
        }
    }

    private static void copiarPasta(File de, File para) {
        File[] filhos = de.listFiles();
        if (filhos == null) return;
        for (File f : filhos) {
            File alvo = new File(para, f.getName());
            if (f.isDirectory()) {
                copiarPasta(f, alvo);
            } else {
                try {
                    escrever(alvo, lerBytes(f));
                } catch (IOException ignorado) {
                }
            }
        }
    }

    private static byte[] lerBytes(File f) throws IOException {
        try (FileInputStream entrada = new FileInputStream(f)) {
            ByteArrayOutputStream saida = new ByteArrayOutputStream();
            byte[] buffer = new byte[8192];
            int lido;
            while ((lido = entrada.read(buffer)) > 0) {
                saida.write(buffer, 0, lido);
            }
            return saida.toByteArray();
        }
    }

    private static String lerArquivo(File f) throws IOException {
        return new String(lerBytes(f), StandardCharsets.UTF_8);
    }

    private static void escrever(File f, byte[] dados) throws IOException {
        File mae = f.getParentFile();
        if (mae != null && !mae.exists()) mae.mkdirs();
        try (FileOutputStream saida = new FileOutputStream(f)) {
            saida.write(dados);
        }
    }

    private static byte[] bytes(String url) throws IOException {
        HttpURLConnection lig = abrir(url);
        try (InputStream entrada = lig.getInputStream()) {
            ByteArrayOutputStream saida = new ByteArrayOutputStream();
            byte[] buffer = new byte[8192];
            int lido;
            while ((lido = entrada.read(buffer)) > 0) {
                saida.write(buffer, 0, lido);
            }
            return saida.toByteArray();
        } finally {
            lig.disconnect();
        }
    }

    private static String texto(String url) throws IOException {
        return new String(bytes(url), StandardCharsets.UTF_8);
    }

    private static HttpURLConnection abrir(String url) throws IOException {
        HttpURLConnection lig = (HttpURLConnection) new URL(url).openConnection();
        lig.setConnectTimeout(ESPERA);
        lig.setReadTimeout(ESPERA);
        lig.setInstanceFollowRedirects(true);
        lig.setUseCaches(false);
        lig.setRequestProperty("Cache-Control", "no-cache");
        lig.setRequestProperty("User-Agent", "IdeiasLab-Android");
        int codigo = lig.getResponseCode();
        if (codigo < 200 || codigo >= 300) {
            lig.disconnect();
            throw new IOException("resposta " + codigo);
        }
        return lig;
    }

    private static void apagar(File f) {
        File[] filhos = f.listFiles();
        if (filhos != null) {
            for (File g : filhos) apagar(g);
        }
        f.delete();
    }
}
