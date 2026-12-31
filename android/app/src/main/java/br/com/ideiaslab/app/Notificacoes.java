package br.com.ideiaslab.app;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;

/** Canal e aviso de "guias novos" quando o conteudo em segundo plano muda. */
final class Notificacoes {

    private static final String CANAL = "novidades";
    private static final int AVISO_ID = 1001;

    private Notificacoes() {
    }

    static void criarCanal(Context c) {
        try {
            NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm == null) return;
            nm.createNotificationChannel(new NotificationChannel(
                    CANAL, c.getString(R.string.canal_novidades), NotificationManager.IMPORTANCE_DEFAULT));
        } catch (Exception ignorado) {
        }
    }

    static void avisarNovidade(Context c) {
        try {
            criarCanal(c);
            NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm == null) return;
            Intent abre = new Intent(c, MainActivity.class);
            abre.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
            PendingIntent pi = PendingIntent.getActivity(c, 0, abre,
                    PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
            Notification aviso = new Notification.Builder(c, CANAL)
                    .setSmallIcon(R.drawable.ic_notificacao)
                    .setContentTitle(c.getString(R.string.novidade_titulo))
                    .setContentText(c.getString(R.string.novidade_texto))
                    .setContentIntent(pi)
                    .setAutoCancel(true)
                    .build();
            nm.notify(AVISO_ID, aviso);
        } catch (Exception ignorado) {
        }
    }
}
