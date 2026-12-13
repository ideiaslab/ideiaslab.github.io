# Ativar os feedbacks de verdade (Supabase)

## 1. Criar o projeto
1. Crie uma conta grátis em supabase.com e toque em **New project**.
2. Dê um nome (ex.: ideiaslab), crie uma senha e escolha uma região. Espere uns 2 minutos.

## 2. Criar a tabela
Abra **SQL Editor**, cole o código abaixo e toque em **Run**:

```sql
create table public.feedbacks (
  id bigint generated always as identity primary key,
  criado_em timestamptz not null default now(),
  nome text check (nome is null or char_length(nome) <= 40),
  mensagem text not null check (char_length(mensagem) between 1 and 500),
  aprovado boolean not null default false
);

alter table public.feedbacks enable row level security;
grant select, insert on public.feedbacks to anon;

create policy "qualquer um pode enviar" on public.feedbacks
  for insert to anon with check (aprovado = false);

create policy "qualquer um pode ver os aprovados" on public.feedbacks
  for select to anon using (aprovado = true);
```

## 3. Copiar o endereço e a chave
Em **Project Settings > API Keys** (ou no botão **Connect**), copie:
- a **Project URL** (termina em .supabase.co);
- a **Publishable key** (começa com sb_publishable_). Se não existir, toque em **Create new API keys**.

Nunca use a chave **secret** ou **service_role**: ela dá acesso total ao seu banco.

## 4. Colocar no site
Abra o arquivo `feedback-config.js`, cole a URL e a chave entre as aspas e suba o arquivo no GitHub junto com as páginas.

## 5. Aprovar os feedbacks
Cada feedback novo chega escondido. Para publicar, abra **Table Editor > feedbacks** e marque `aprovado` na linha. Para apagar um, é só excluir a linha.

Se preferir que tudo apareça sem aprovação, troque `default false` por `default true` na criação da tabela e `aprovado = false` por `true` na política de envio. Eu não recomendo, porque qualquer pessoa poderia publicar qualquer texto no seu site.

---

# Contador de visitas (GoatCounter)

1. Crie uma conta grátis em goatcounter.com e escolha um **código** (exemplo: ideiaslab). O seu painel fica em ideiaslab.goatcounter.com.
2. Abra o `feedback-config.js`, escreva só o código entre as aspas em `GOATCOUNTER` e suba o arquivo no GitHub.
3. Entre no painel para ver as visitas. O GoatCounter não usa cookies e só você vê os números.
