package br.com.ideiaslab.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.app.job.JobInfo;
import android.app.job.JobScheduler;
import android.content.ActivityNotFoundException;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.graphics.Color;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;

import androidx.browser.customtabs.CustomTabsIntent;

import org.json.JSONTokener;

import java.net.URLEncoder;
import java.util.Collections;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class MainActivity extends Activity {

    private static final String PAGINA = "index.html";
    private static final String PREFS = "ideiaslab";
    private static final long UMA_HORA = 60L * 60L * 1000L;
    private static final String ESQUEMA = "ideiaslabapp";
    private static final int TRABALHO_ATUALIZAR = 1;
    private static final int PEDIDO_NOTIFICACOES = 1;
    private static final Pattern LINK_SITE =
            Pattern.compile("https?://(?:www\\.)?ideiaslab\\.github\\.io/([^\\s\"'<>]+)");
    private static final Pattern PAGINA_SEGURA =
            Pattern.compile("[a-z0-9-]+\\.html([?#][^\\s]*)?");

    private PaginaWeb web;
    private ProgressBar progresso;
    private TextView atualizando;
    private View abertura;
    private View erro;
    private boolean jaLimpouSw;
    private boolean abriuUmaVez;
    private String tema;
    private int posicaoAbrir;
    private boolean posicaoUsada;
    private long ultimaTentativa;

    /** Desliga o service worker que ficou guardado numa versao antiga do app. */
    private static final String LIMPAR_SW =
            "(function(){try{if(navigator.serviceWorker){navigator.serviceWorker.getRegistrations()"
            + ".then(function(rs){rs.forEach(function(r){r.unregister()})})}}catch(e){}"
            + "try{if(window.caches){caches.keys().then(function(ks){ks.forEach(function(k){caches.delete(k)})})}}"
            + "catch(e){}})();";

    /** Fecha o telemovel do site: esconde o que so faz sentido numa pagina web. */
    private static final String AJUSTE_APP =
            "(function(){try{"
            + "var s=document.getElementById('ajuste-app');"
            + "if(!s){s=document.createElement('style');s.id='ajuste-app';"
            + "s.textContent='a[href$=\"feed.xml\"],a[href$=\"sitemap.xml\"],a[href$=\"manifest.webmanifest\"],#instalar,.aviso-cookies{display:none!important}';"
            + "document.head.appendChild(s);}"
            + "var base=document.querySelector('.rodape-base');"
            + "if(base&&window.Android&&!document.getElementById('sobre-app')){"
            + "var a=document.createElement('a');a.id='sobre-app';a.href='#';a.textContent='Sobre o app';"
            + "a.addEventListener('click',function(e){e.preventDefault();window.Android.abrirSobre();});"
            + "var alvo=base.lastElementChild;"
            + "if(alvo){var sep=document.createElement('span');sep.textContent=' · ';alvo.appendChild(sep);alvo.appendChild(a);}"
            + "else{base.appendChild(a);}"
            + "}"
            + "}catch(e){}})();";

    /** WebView que avisa quando o dedo puxa a pagina para baixo, ja no topo. */
    private static class PaginaWeb extends WebView {
        interface AoPuxar {
            void puxou();
        }

        private final AoPuxar aoPuxar;

        PaginaWeb(Context c, AoPuxar a) {
            super(c);
            this.aoPuxar = a;
        }

        @Override
        protected void onOverScrolled(int x, int y, boolean presoX, boolean presoY) {
            super.onOverScrolled(x, y, presoX, presoY);
            if (presoY && getScrollY() == 0) aoPuxar.puxou();
        }
    }

    /** Pontes que o site chama pelo JavaScript (window.Android). */
    private class Ponte {
        @JavascriptInterface
        public void abrirSobre() {
            runOnUiThread(MainActivity.this::mostrarSobre);
        }

        @JavascriptInterface
        public void compartilhar(String titulo, String texto, String url) {
            runOnUiThread(() -> {
                String cabeca = titulo == null || titulo.isEmpty() ? getString(R.string.app_name) : titulo;
                String corpo = texto == null ? "" : texto.trim();
                if (url != null && !url.isEmpty()) corpo = corpo.isEmpty() ? url : corpo + "\n" + url;
                Intent envio = new Intent(Intent.ACTION_SEND);
                envio.setType("text/plain");
                envio.putExtra(Intent.EXTRA_SUBJECT, cabeca);
                envio.putExtra(Intent.EXTRA_TEXT, corpo.trim());
                try {
                    startActivity(Intent.createChooser(envio, getString(R.string.partilhar_escolher)));
                } catch (ActivityNotFoundException e) {
                    Toast.makeText(MainActivity.this, R.string.sem_app_compartilhar, Toast.LENGTH_SHORT).show();
                }
            });
        }
    }

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // A splash nativa (Android 12+) usa o tema Arranque; depois vem o tema normal.
        setTheme(R.style.Theme_IdeiasLab);
        super.onCreate(savedInstanceState);

        // Garante as paginas dentro do app antes de abrir o WebView.
        ConteudoLocal.pasta(this);

        SharedPreferences guardado = getSharedPreferences(PREFS, MODE_PRIVATE);
        // So a primeira abertura depois de instalar precisa de limpar o service worker.
        jaLimpouSw = guardado.getBoolean("sw_limpo", false);
        tema = guardado.getString("tema", "sistema");

        setContentView(R.layout.principal);

        progresso = findViewById(R.id.progresso);
        atualizando = findViewById(R.id.atualizando);
        abertura = findViewById(R.id.abertura);
        erro = findViewById(R.id.erro);

        findViewById(R.id.tentar_de_novo).setOnClickListener(x -> {
            erro.setVisibility(View.GONE);
            web.setVisibility(View.VISIBLE);
            carregarPagina(caminhoLocal());
        });

        web = new PaginaWeb(this, this::atualizarConteudoAoPuxar);
        android.widget.FrameLayout area = findViewById(R.id.area);
        area.addView(web, 0, new android.widget.FrameLayout.LayoutParams(
                android.widget.FrameLayout.LayoutParams.MATCH_PARENT,
                android.widget.FrameLayout.LayoutParams.MATCH_PARENT));
        web.addJavascriptInterface(new Ponte(), "Android");
        configurarWeb();
        aplicarCores();

        // No Android 12+ a splash nativa ja mostrou a marca; a tela de abertura antiga sai.
        if (Build.VERSION.SDK_INT >= 31) {
            abertura.setVisibility(View.GONE);
            abriuUmaVez = true;
        }

        // Voltar preditivo (Android 13+): o sistema entrega o gesto ao app.
        if (Build.VERSION.SDK_INT >= 33) {
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(
                    android.window.OnBackInvokedDispatcher.PRIORITY_DEFAULT, () -> {
                        if (web != null && web.canGoBack()) web.goBack();
                        else finish();
                    });
        }

        Notificacoes.criarCanal(this);
        pedirPermissaoNotificacoes();
        agendarAtualizacao(guardado);

        // Atalho do icone, link do site ou texto compartilhado por outro app.
        // ideiaslabapp://pagina/guias.html | https://ideiaslab.github.io/... | ACTION_SEND
        String pedida = destinoDoIntent(getIntent());
        String guardada = savedInstanceState == null ? guardado.getString("ultima_pagina", null) : null;
        if (pedida == null) pedida = guardada != null ? guardada : PAGINA;
        // So volta a posicao quando abre a mesma pagina que ficou guardada.
        posicaoAbrir = pedida.equals(guardada) ? guardado.getInt("ultima_posicao", 0) : 0;

        carregarPagina(pedida);
        atualizarConteudo(false);
    }

    private void configurarWeb() {
        WebSettings cfg = web.getSettings();
        cfg.setJavaScriptEnabled(true);
        cfg.setDomStorageEnabled(true);
        cfg.setDatabaseEnabled(true);
        cfg.setSupportZoom(false);
        cfg.setBuiltInZoomControls(false);
        cfg.setMediaPlaybackRequiresUserGesture(true);
        cfg.setCacheMode(WebSettings.LOAD_DEFAULT);
        cfg.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onProgressChanged(WebView v, int progresso) {
                if (progresso >= 100) {
                    MainActivity.this.progresso.setVisibility(View.INVISIBLE);
                } else {
                    MainActivity.this.progresso.setProgress(progresso);
                    MainActivity.this.progresso.setVisibility(View.VISIBLE);
                }
            }
        });

        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest pedido) {
                if (pedido == null) return null;
                Uri uri = pedido.getUrl();
                String host = uri.getHost();
                if (host == null || !host.equals("appassets.androidplatform.net")) {
                    return super.shouldInterceptRequest(v, pedido);
                }
                return ConteudoLocal.responder(MainActivity.this, uri);
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest pedido) {
                Uri uri = pedido.getUrl();
                if (uri == null) return false;
                String host = uri.getHost();
                if (host == null) return false;
                if (host.equals("appassets.androidplatform.net")) return false;
                // Um link para o site abre a copia que esta dentro do app.
                if (host.equals("ideiaslab.github.io") || host.equals("www.ideiaslab.github.io")) {
                    String caminho = uri.getPath();
                    if (caminho == null || caminho.equals("/")) caminho = "/" + PAGINA;
                    String extra = uri.getQuery() != null ? "?" + uri.getQuery() : "";
                    String ancora = uri.getFragment() != null ? "#" + uri.getFragment() : "";
                    carregarPagina(caminho.substring(1) + extra + ancora);
                    return true;
                }
                abrirFora(uri);
                return true;
            }

            @Override
            public void onPageFinished(WebView v, String url) {
                erro.setVisibility(View.GONE);
                web.setVisibility(View.VISIBLE);
                aplicarTema();
                v.evaluateJavascript(AJUSTE_APP, null);
                v.evaluateJavascript("document.title", valor -> guardarAtalho(limparJson(valor)));
                if (!posicaoUsada && posicaoAbrir > 0) {
                    posicaoUsada = true;
                    v.evaluateJavascript("window.scrollTo(0," + posicaoAbrir + ");", null);
                }
                esconderAbertura();
                if (!jaLimpouSw) {
                    jaLimpouSw = true;
                    getSharedPreferences(PREFS, MODE_PRIVATE).edit().putBoolean("sw_limpo", true).apply();
                    v.evaluateJavascript(LIMPAR_SW, null);
                    // A pagina aberta ainda fica presa ao service worker antigo. Recarrega
                    // uma vez, para a correcao valer logo na primeira abertura.
                    v.postDelayed(() -> {
                        if (!isFinishing()) carregarPagina(caminhoLocal());
                    }, 300);
                }
            }

            @Override
            public void onReceivedError(WebView v, WebResourceRequest pedido, WebResourceError e) {
                if (pedido != null && pedido.isForMainFrame()) {
                    esconderAbertura();
                    erro.setVisibility(View.VISIBLE);
                    web.setVisibility(View.GONE);
                }
            }
        });
    }

    /** Abre um link de fora do site numa aba interna (Custom Tabs); se nao der, no navegador. */
    private void abrirFora(Uri uri) {
        try {
            CustomTabsIntent aba = new CustomTabsIntent.Builder().setShowTitle(true).build();
            aba.launchUrl(this, uri);
            return;
        } catch (Exception ignorado) {
        }
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, uri));
        } catch (ActivityNotFoundException ignorado) {
        }
    }

    // ---------- tema ----------

    private boolean escuro() {
        if ("escuro".equals(tema)) return true;
        if ("claro".equals(tema)) return false;
        return (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK)
                == Configuration.UI_MODE_NIGHT_YES;
    }

    private void aplicarCores() {
        int fundo = Color.parseColor(escuro() ? "#13141b" : "#f6f8fc");
        if (web != null) web.setBackgroundColor(fundo);
        View raiz = findViewById(android.R.id.content);
        if (raiz != null) raiz.setBackgroundColor(fundo);
        // As barras do sistema seguem o tema (sem barra amarela no topo).
        getWindow().setStatusBarColor(fundo);
        getWindow().setNavigationBarColor(fundo);
        int bandeiras = 0;
        if (!escuro()) bandeiras = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
        getWindow().getDecorView().setSystemUiVisibility(bandeiras);
    }

    private void aplicarTema() {
        if (web == null) return;
        String nome = escuro() ? "dark" : "light";
        web.evaluateJavascript(
                "(function(){try{document.documentElement.setAttribute('data-theme','" + nome + "');}catch(e){}})();",
                null);
    }

    @Override
    public void onConfigurationChanged(Configuration nova) {
        super.onConfigurationChanged(nova);
        aplicarCores();
        aplicarTema();
    }

    // ---------- abrir, guardar, partilhar ----------

    private String caminhoLocal() {
        String atual = web == null ? null : web.getUrl();
        if (atual == null) return PAGINA;
        String caminho = atual.replace(ConteudoLocal.CASA, "");
        if (caminho.isEmpty()) return PAGINA;
        // about:blank e enderecos com esquema nao sao paginas do app.
        if (caminho.contains(":") || caminho.startsWith("//")) return PAGINA;
        return caminho;
    }

    private void carregarPagina(String caminho) {
        if (caminho == null || caminho.isEmpty()) caminho = PAGINA;
        String c = caminho;
        while (c.startsWith("/")) c = c.substring(1);
        web.loadUrl(ConteudoLocal.CASA + c);
    }

    /** Aceita so o nome de uma pagina do site, com busca ou ancora opcional. */
    private String paginaValida(String caminho) {
        if (caminho == null) return null;
        String c = caminho;
        while (c.startsWith("/")) c = c.substring(1);
        if (c.isEmpty()) return PAGINA;
        return PAGINA_SEGURA.matcher(c).matches() ? c : null;
    }

    /** Le a pagina pedida por atalho do icone ou por link do site aberto no app. */
    private String paginaDoIntent(Intent intent) {
        if (intent == null || intent.getData() == null) return null;
        Uri uri = intent.getData();
        if (ESQUEMA.equals(uri.getScheme())) {
            return paginaValida(uri.getLastPathSegment());
        }
        String host = uri.getHost();
        if ("https".equals(uri.getScheme()) && host != null
                && (host.equals("ideiaslab.github.io") || host.equals("www.ideiaslab.github.io"))) {
            String caminho = uri.getPath() == null ? "" : uri.getPath();
            String extra = uri.getQuery() != null ? "?" + uri.getQuery() : "";
            String ancora = uri.getFragment() != null ? "#" + uri.getFragment() : "";
            return paginaValida(caminho + extra + ancora);
        }
        return null;
    }

    /** Texto compartilhado por outro app: link do site abre a copia local, o resto vira busca. */
    private String compartilhadoParaDestino(String texto) {
        if (texto == null || texto.trim().isEmpty()) return null;
        Matcher m = LINK_SITE.matcher(texto);
        if (m.find()) {
            String alvo = paginaValida(m.group(1));
            if (alvo != null) return alvo;
        }
        String limpo = texto.replaceAll("https?://\\S+", " ").replaceAll("\\s+", " ").trim();
        if (limpo.length() > 80) limpo = limpo.substring(0, 80).trim();
        if (limpo.isEmpty()) return "buscar.html";
        try {
            return "buscar.html?q=" + URLEncoder.encode(limpo, "UTF-8");
        } catch (Exception erro) {
            return "buscar.html";
        }
    }

    private String destinoDoIntent(Intent intent) {
        if (intent == null) return null;
        if (Intent.ACTION_SEND.equals(intent.getAction())) {
            return compartilhadoParaDestino(intent.getStringExtra(Intent.EXTRA_TEXT));
        }
        return paginaDoIntent(intent);
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        String pedida = destinoDoIntent(intent);
        if (pedida != null) {
            posicaoUsada = true;
            carregarPagina(pedida);
        }
    }

    private void esconderAbertura() {
        if (abriuUmaVez || abertura.getVisibility() != View.VISIBLE) return;
        abriuUmaVez = true;
        abertura.animate().alpha(0f).setDuration(220).withEndAction(() -> {
            abertura.setVisibility(View.GONE);
            abertura.setAlpha(1f);
        }).start();
    }

    private void guardarPosicao() {
        if (web == null || web.getUrl() == null) return;
        final String caminho = caminhoLocal();
        web.evaluateJavascript("window.scrollY", valor -> {
            int y = 0;
            try {
                y = (int) Double.parseDouble(valor.replace("\"", ""));
            } catch (Exception ignored) {
            }
            getSharedPreferences(PREFS, MODE_PRIVATE).edit()
                    .putString("ultima_pagina", caminho)
                    .putInt("ultima_posicao", y > 40 ? y : 0)
                    .apply();
        });
    }

    // ---------- atalhos dinamicos ----------

    private static String limparJson(String valor) {
        if (valor == null) return "";
        try {
            Object o = new JSONTokener(valor).nextValue();
            return o instanceof String ? (String) o : "";
        } catch (Exception erro) {
            return "";
        }
    }

    /** Guarda "Continuar lendo" com a ultima pagina vista. */
    private void guardarAtalho(String titulo) {
        try {
            String caminho = caminhoLocal();
            if (caminho == null || caminho.isEmpty()) return;
            String pagina = caminho.split("[?#]")[0];
            if (pagina.equals("404.html")) return;
            String nome = titulo == null ? "" : titulo.replaceAll("\\s*\\|\\s*IdeiasLab\\s*$", "").trim();
            if (nome.length() > 40) nome = nome.substring(0, 38) + "…";
            SharedPreferences g = getSharedPreferences(PREFS, MODE_PRIVATE);
            if (pagina.equals(g.getString("atalho_pagina", "")) && nome.equals(g.getString("atalho_nome", ""))) {
                return;
            }
            g.edit().putString("atalho_pagina", pagina).putString("atalho_nome", nome).apply();
            android.content.pm.ShortcutManager sm = getSystemService(android.content.pm.ShortcutManager.class);
            if (sm == null) return;
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("ideiaslabapp://pagina/" + pagina), this, MainActivity.class);
            android.content.pm.ShortcutInfo atalho = new android.content.pm.ShortcutInfo.Builder(this, "continuar")
                    .setShortLabel(getString(R.string.atalho_continuar))
                    .setLongLabel(nome.isEmpty() ? getString(R.string.atalho_continuar_longo) : nome)
                    .setIcon(android.graphics.drawable.Icon.createWithResource(this, R.drawable.ic_launcher_foreground))
                    .setIntent(i)
                    .build();
            sm.setDynamicShortcuts(Collections.singletonList(atalho));
        } catch (Exception ignorado) {
        }
    }

    // ---------- atualizacao, notificacoes e puxar para atualizar ----------

    private void atualizarConteudoAoPuxar() {
        atualizarConteudo(true);
    }

    /** Com internet, traz o conteudo novo do site para dentro do app. */
    private void atualizarConteudo(boolean forcar) {
        if (!temInternet()) {
            if (forcar) Toast.makeText(this, R.string.sem_rede, Toast.LENGTH_SHORT).show();
            return;
        }
        long agora = System.currentTimeMillis();
        if (agora - ultimaTentativa < 20000) return;
        SharedPreferences guardado = getSharedPreferences(PREFS, MODE_PRIVATE);
        if (!forcar && agora - guardado.getLong("ultima_atualizacao", 0) < UMA_HORA) return;
        ultimaTentativa = agora;
        if (forcar) atualizando.setVisibility(View.VISIBLE);
        new Thread(() -> {
            boolean trocou = ConteudoLocal.sincronizar(MainActivity.this);
            getSharedPreferences(PREFS, MODE_PRIVATE).edit()
                    .putLong("ultima_atualizacao", System.currentTimeMillis()).apply();
            runOnUiThread(() -> {
                if (isFinishing()) return;
                atualizando.setVisibility(View.GONE);
                if (trocou) {
                    Toast.makeText(this, R.string.conteudo_novo, Toast.LENGTH_SHORT).show();
                    carregarPagina(caminhoLocal());
                } else if (forcar) {
                    Toast.makeText(this, R.string.sem_novidade, Toast.LENGTH_SHORT).show();
                }
            });
        }).start();
    }

    private void agendarAtualizacao(SharedPreferences guardado) {
        try {
            JobScheduler js = getSystemService(JobScheduler.class);
            if (js == null) return;
            for (JobInfo j : js.getAllPendingJobs()) {
                if (j.getId() == TRABALHO_ATUALIZAR) return;
            }
            JobInfo trabalho = new JobInfo.Builder(TRABALHO_ATUALIZAR, new ComponentName(this, AtualizarJob.class))
                    .setPeriodic(12L * 60L * 60L * 1000L)
                    .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
                    .setPersisted(true)
                    .build();
            js.schedule(trabalho);
        } catch (Exception ignorado) {
        }
    }

    private void pedirPermissaoNotificacoes() {
        try {
            if (Build.VERSION.SDK_INT >= 33
                    && checkSelfPermission("android.permission.POST_NOTIFICATIONS") != PackageManager.PERMISSION_GRANTED
                    && !getSharedPreferences(PREFS, MODE_PRIVATE).getBoolean("pediu_notificacoes", false)) {
                getSharedPreferences(PREFS, MODE_PRIVATE).edit().putBoolean("pediu_notificacoes", true).apply();
                requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, PEDIDO_NOTIFICACOES);
            }
        } catch (Exception ignorado) {
        }
    }

    private boolean temInternet() {
        try {
            ConnectivityManager cm = (ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE);
            if (cm == null) return false;
            Network rede = cm.getActiveNetwork();
            return rede != null;
        } catch (Exception erro) {
            return false;
        }
    }

    // ---------- sobre o app ----------

    private String versaoNome() {
        try {
            return getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
        } catch (Exception erro) {
            return "";
        }
    }

    private void mostrarSobre() {
        new AlertDialog.Builder(this)
                .setTitle(R.string.app_name)
                .setMessage(getString(R.string.sobre_texto, versaoNome()) + "\n\n" + getString(R.string.sobre_conteudo))
                .setPositiveButton(R.string.menu_atualizar, (d, w) -> atualizarConteudo(true))
                .setNeutralButton(R.string.privacidade, (d, w) -> {
                    posicaoUsada = true;
                    carregarPagina("privacidade.html");
                })
                .setNegativeButton(R.string.fechar, null)
                .show();
    }

    @Override
    protected void onPause() {
        guardarPosicao();
        super.onPause();
    }

    @Override
    public void onBackPressed() {
        if (web.canGoBack()) {
            web.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
