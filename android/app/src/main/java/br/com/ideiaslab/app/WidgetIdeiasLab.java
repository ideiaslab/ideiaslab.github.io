package br.com.ideiaslab.app;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.widget.RemoteViews;

/** Widget da tela inicial com atalhos para buscar, guias e celular. */
public class WidgetIdeiasLab extends AppWidgetProvider {

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        RemoteViews v = montar(c);
        for (int id : ids) m.updateAppWidget(id, v);
    }

    static RemoteViews montar(Context c) {
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget);
        v.setOnClickPendingIntent(R.id.widget_buscar, abrir(c, "buscar.html", 1));
        v.setOnClickPendingIntent(R.id.widget_guias, abrir(c, "guias.html", 2));
        v.setOnClickPendingIntent(R.id.widget_celular, abrir(c, "celular.html", 3));
        return v;
    }

    private static PendingIntent abrir(Context c, String pagina, int codigo) {
        Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("ideiaslabapp://pagina/" + pagina));
        i.setClass(c, MainActivity.class);
        return PendingIntent.getActivity(c, codigo, i,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }
}
