package br.com.ideiaslab.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;

public class MainActivity extends Activity {

    private static final String SITE = "https://ideiaslab.github.io/";
    private static final String HOST = "ideiaslab.github.io";

    private WebView web;
    private View erro;

    @SuppressLint("SetJavaScriptEnabled")
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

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
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest pedido) {
                Uri uri = pedido.getUrl();
                if (uri == null) return false;
                String host = uri.getHost();
                if (host != null && (host.equals(HOST) || host.endsWith(".github.io"))) return false;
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
            web.loadUrl(SITE);
        });
        erro.setVisibility(View.GONE);

        raiz.addView(web);
        raiz.addView(erro);
        setContentView(raiz);

        if (savedInstanceState != null) {
            web.restoreState(savedInstanceState);
        } else {
            web.loadUrl(SITE);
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
