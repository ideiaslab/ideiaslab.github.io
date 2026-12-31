package br.com.ideiaslab.app;

import android.app.job.JobParameters;
import android.app.job.JobService;

/** Busca conteudo novo do site em segundo plano e avisa por notificacao. */
public class AtualizarJob extends JobService {

    @Override
    public boolean onStartJob(JobParameters params) {
        new Thread(() -> {
            boolean trocou = false;
            try {
                trocou = ConteudoLocal.sincronizar(this);
            } catch (Exception ignorado) {
            }
            try {
                getSharedPreferences("ideiaslab", MODE_PRIVATE).edit()
                        .putLong("ultima_atualizacao", System.currentTimeMillis()).apply();
            } catch (Exception ignorado) {
            }
            if (trocou) Notificacoes.avisarNovidade(this);
            jobFinished(params, false);
        }).start();
        return true;
    }

    @Override
    public boolean onStopJob(JobParameters params) {
        return false;
    }
}
