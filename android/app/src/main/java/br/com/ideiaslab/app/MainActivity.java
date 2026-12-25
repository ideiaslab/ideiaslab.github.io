package br.com.ideiaslab.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;

public class MainActivity extends Activity {

    private static final String PAGINA = "index.html";

    private WebView web;
    private View erro;
    private boolean jaLimpouSw;

    /** Desliga o service worker que ficou guardado numa versao antiga do app. */
    private static final String LIMPAR_SW =
            "(function(){try{if(navigator.serviceWorker){navigator.serviceWorker.getRegistrations()"
            + ".then(function(rs){rs.forEach(function(r){r.unregister()})})}}catch(e){}"
            + "try{if(window.caches){caches.keys().then(function(ks){ks.forEach(function(k){caches.delete(k)})})}}"
            + "catch(e){}})();";

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        // Garante as paginas dentro do app antes de abrir o WebView.
        ConteudoLocal.pasta(this);
        // So a primeira abertura depois de instalar precisa de limpar o service worker.
        jaLimpouSw = getSharedPreferences("ideiaslab", MODE_PRIVATE).getBoolean("sw_limpo", false);

        FrameLayout raiz = new FrameLayout(this);
        raiz.setBackgroundColor(Color.parseColor("#f6f8fc"));

        web = new WebView(this);
        WebSettings cfg = web.getSettings();
        cfg.setJavaScriptEnabled(true);
        cfg.setDomStorageEnabled(true);
        cfg.setDatabaseEnabled(true);
        cfg.setSupportZoom(false);
        cfg.setBuiltInZoomControls(false);
        cfg.setMediaPlaybackRequiresUserGesture(true);
        cfg.setCacheMode(WebSettings.LOAD_DEFAULT);
        cfg.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);

        web.setBackgroundColor(Color.parseColor("#f6f8fc"));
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
                    web.loadUrl(ConteudoLocal.CASA + caminho.substring(1) + extra + ancora);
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
                if (!jaLimpouSw) {
                    jaLimpouSw = true;
                    getSharedPreferences("ideiaslab", MODE_PRIVATE).edit().putBoolean("sw_limpo", true).apply();
                    v.evaluateJavascript(LIMPAR_SW, null);
                    // A pagina aberta ainda fica presa ao service worker antigo. Recarrega
                    // uma vez, para a correcao valer logo na primeira abertura.
                    v.postDelayed(() -> {
                        if (!isFinishing()) v.loadUrl(ConteudoLocal.CASA + PAGINA);
                    }, 300);
                }
            }

            @Override
            public void onReceivedError(WebView v, WebResourceRequest pedido, WebResourceError e) {
                if (pedido != null && pedido.isForMainFrame()) {
                    erro.setVisibility(View.VISIBLE);
                    web.setVisibility(View.GONE);
                }
            }
        });

        erro = getLayoutInflater().inflate(R.layout.erro_sem_internet, raiz, false);
        Button tentar = erro.findViewById(R.id.tentar_de_novo);
        tentar.setOnClickListener(x -> {
            erro.setVisibility(View.GONE);
            web.setVisibility(View.VISIBLE);
            web.loadUrl(ConteudoLocal.CASA + PAGINA);
        });
        erro.setVisibility(View.GONE);

        raiz.addView(web);
        raiz.addView(erro);
        setContentView(raiz);

        if (savedInstanceState != null) {
            web.restoreState(savedInstanceState);
        } else {
            web.loadUrl(ConteudoLocal.CASA + PAGINA);
        }

        atualizarConteudo();
    }

    /** Com internet, traz o conteudo novo do site para dentro do app. */
    private void atualizarConteudo() {
        if (!temInternet()) return;
        SharedPreferences guardado = getSharedPreferences("ideiaslab", MODE_PRIVATE);
        long agora = System.currentTimeMillis();
        if (agora - guardado.getLong("ultima_atualizacao", 0) < 60L * 60L * 1000L) return;
        new Thread(() -> {
            boolean trocou = ConteudoLocal.sincronizar(MainActivity.this);
            guardado.edit().putLong("ultima_atualizacao", System.currentTimeMillis()).apply();
            if (trocou) {
                runOnUiThread(() -> web.loadUrl(ConteudoLocal.CASA + PAGINA));
            }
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
    protected void onSaveInstanceState(Bundle estado) {
        super.onSaveInstanceState(estado);
        web.saveState(estado);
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
