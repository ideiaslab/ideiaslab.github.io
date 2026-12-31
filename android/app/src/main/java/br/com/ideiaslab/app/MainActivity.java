package br.com.ideiaslab.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.Configuration;
import android.graphics.Color;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.ProgressBar;
import android.widget.Toast;

public class MainActivity extends Activity {

    private static final String PAGINA = "index.html";
    private static final String PREFS = "ideiaslab";
    private static final long UMA_HORA = 60L * 60L * 1000L;
    private static final String ESQUEMA = "ideiaslabapp";

    private PaginaWeb web;
    private ProgressBar progresso;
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
            + "s.textContent='a[href$=\"feed.xml\"],a[href$=\"sitemap.xml\"],a[href$=\"manifest.webmanifest\"]{display:none!important}';"
            + "document.head.appendChild(s);}"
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

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        // Garante as paginas dentro do app antes de abrir o WebView.
        ConteudoLocal.pasta(this);

        SharedPreferences guardado = getSharedPreferences(PREFS, MODE_PRIVATE);
        // So a primeira abertura depois de instalar precisa de limpar o service worker.
        jaLimpouSw = guardado.getBoolean("sw_limpo", false);
        tema = guardado.getString("tema", "sistema");

        setContentView(R.layout.principal);

        progresso = findViewById(R.id.progresso);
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
        configurarWeb();
        aplicarCores();

        // Atalho do icone: ideiaslabapp://pagina/guias.html
        String pedida = paginaDoIntent(getIntent());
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
                if (host.equals("ideiaslab.github.io")) {
                    String caminho = uri.getPath();
                    if (caminho == null || caminho.equals("/")) caminho = "/" + PAGINA;
                    String extra = uri.getQuery() != null ? "?" + uri.getQuery() : "";
                    String ancora = uri.getFragment() != null ? "#" + uri.getFragment() : "";
                    carregarPagina(caminho.substring(1) + extra + ancora);
                    return true;
                }
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, uri));
                } catch (ActivityNotFoundException ignored) {
                }
                return true;
            }

            @Override
            public void onPageFinished(WebView v, String url) {
                erro.setVisibility(View.GONE);
                web.setVisibility(View.VISIBLE);
                aplicarTema();
                v.evaluateJavascript(AJUSTE_APP, null);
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

    /** Le a pagina pedida por atalho do icone. So aceita nome simples de ficheiro. */
    private String paginaDoIntent(Intent intent) {
        if (intent == null || intent.getData() == null) return null;
        Uri uri = intent.getData();
        if (!ESQUEMA.equals(uri.getScheme())) return null;
        String nome = uri.getLastPathSegment();
        if (nome == null || !nome.matches("[a-z0-9-]+\\.html")) return null;
        return nome;
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        String pedida = paginaDoIntent(intent);
        if (pedida != null) carregarPagina(pedida);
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
        new Thread(() -> {
            boolean trocou = ConteudoLocal.sincronizar(MainActivity.this);
            getSharedPreferences(PREFS, MODE_PRIVATE).edit()
                    .putLong("ultima_atualizacao", System.currentTimeMillis()).apply();
            runOnUiThread(() -> {
                if (isFinishing()) return;
                if (trocou) {
                    Toast.makeText(this, R.string.conteudo_novo, Toast.LENGTH_SHORT).show();
                    carregarPagina(caminhoLocal());
                } else if (forcar) {
                    Toast.makeText(this, R.string.sem_novidade, Toast.LENGTH_SHORT).show();
                }
            });
        }).start();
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
