# Decisão T9 — adaptador de banco para deploy

Status: **recomendação registrada; escolha final pendente do Operator** (aberta na T9).
Base: plano T8 §A51.

## Contexto

O projeto usa SQLite via `sqlite3` puro (`db.py` é a única fonte de SQL — A1)
com schema portável (A3: sem AUTOINCREMENT, FTS5 ou JSON1). Deploy em PaaS
free (Render/Fly) tem disco efêmero: o `data/crud.db` morre a cada restart.
As duas rotas viáveis:

## Opção (a) — Neon Postgres free + adaptador fino em db.py *(recomendada)*

- Neon: Postgres serverless com free tier generoso (0,5 GB), conexão via
  `DATABASE_URL`, banco persistido de verdade — o CRUD sobrevive a deploys.
- Custo técnico: um adaptador fino em `db.py` (parâmetros `%s` → `$n`,
  `sqlite3.Row` → `dict`, `INSERT ... RETURNING`), mantendo A1 (SQL só em
  `db.py`) e as rotas/API/validações idênticas. `models.py`, `seed.py` e o
  frontend não mudam; a suíte pytest ganha variante Postgres opcional (ou o
  modo SQLite local fica como default de dev).
- Risco: mais dependência (`psycopg`/`asyncpg`), e o modo local precisa
  continuar funcionando sem `DATABASE_URL` (fallback SQLite para dev e testes).

## Opção (b) — demo efêmera documentada

- Deploy Render free com SQLite local; dados resetam a cada cold start.
- Custo zero em código; basta documentar "a demo reinicia com os 5 seeds".
- Honestidade: o app funciona, mas o usuário da demo perde dados — para um
  portfólio de CRUD isto é uma fraqueza visível.

## Recomendação

**(a) Neon free + adaptador fino.** O projeto inteiro foi construído com
schema portável justamente para isto, e a proposta de vitrine (portfólio)
pede persistência real. (b) fica como fallback se o Operator preferir zero
dependência nova ou não quiser conta Neon.

Decisão do Operator na abertura da T9; o adaptador será implementado na T9
se (a) for escolhida, com a suíte T7 cobrindo os dois caminhos.
