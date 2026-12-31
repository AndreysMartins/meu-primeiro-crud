# T6 — Índice de evidência (antes → depois)

Viewports canônicos (regra A37a/F12): desktop **1440×1400**, mobile **375×900**.
Sempre com o alvo inteiro no frame. Sem CDN externo; nenhuma alteração de back-end.

## Screenshots canônicos

| # | Estado | antes (sha256 ·16) | depois (sha256 ·16) |
|---|--------|--------------------|---------------------|
| 01 | grid 1440 | 0621e2f579c56bda | 89bf6b69b6000e61 |
| 02 | grid 375  | bade914d0fd4df26 | d90ad73fa57f46e4 |
| 03 | modal criar | 9db8ba33f961f373 | 6db3f271ba9d96c6 |
| 04 | modal excluir | f64bb98ad77b3c3c | 3c04c7f774977923 |
| 05 | sem resultado | 1f34a641b57db201 | 2c6d0b23f0a61b68 |
| 06 | capa quebrada | 6dceb90f3ba3d795 | c5a9f30df679080d |
| 07 | banner API fora | f5c26f69c69b7a2d | 4a264a4fdc80745d |
| 08 | skeleton (só depois) | — | 48bcb9401449a213 |

Mtimes dos "depois" (registro do manifesto `depois/_manifest.json`):
01 18:10:47 · 02 18:10:48 · 03 17:55:14 · 04 17:55:45 · 05 17:55:48 · 06 18:10:52 · 07 17:59:43 · 08 17:57:00.
"Antes" capturados entre 13:56:01 e 13:56:46 (`antes/manifest.json`).

## Fontes — prova de que o back-end não mudou

| Arquivo | antes (·12) | depois (·12) | Status |
|---------|-------------|--------------|--------|
| app.py | 616d71bff44b | 616d71bff44b | **UNCHANGED** |
| db.py | ef8082ec8e02 | ef8082ec8e02 | **UNCHANGED** |
| models.py | a5cb158967ca | a5cb158967ca | **UNCHANGED** |
| seed.py | eb70d43dae92 | eb70d43dae92 | **UNCHANGED** |
| static/index.html | de1049d8cac0 | 5ee0619b7aeb | alterado (polimento) |
| static/css/styles.css | 93e0dc0ccbf2 | ec35d92a6f80 | alterado (polimento) |
| static/js/app.js | 4e17c04f20fd | 98caa7415bf4 | alterado (polimento) |
| data/crud.db | 0969c7ff085a | (reescrito pelo CRUD) | 6 itens 1–6 no estado final |

## Correções registradas durante a T6

1. **Grid colapsado + skeleton persistente.** As 4 linhas `.skeleton-card` do `index.html`
   ficaram com uma `</div>` a menos (31 abre / 27 fecha), fazendo o navegador aninhar
   `<section id="grid">` **dentro** de `#loading-state` (que tem `hidden`), ocultando o grid.
   Corrigido fechando cada `.skeleton-card` (31/31) e adicionada a regra global
   `[hidden] { display: none !important }`. Re-captura refeita.

2. **Item "Teste" (id 6) removido e restaurado.** Durante a bateria de smoke da T6 o id 6 foi
   excluído junto dos itens de teste, reduzindo o banco a 5 itens. Como o contrato da T6 exige
   **os 6 itens originais no estado final**, o card foi recriado via API (`title=Teste`,
   `type=filme`, `rating=5.0`, `cover_url` vazio, `notes` vazio) às 18:10 e o grid voltou à ordem
   `recent` do plano: Teste, Duna, Hollow Knight, Witcher, Matrix, Interestelar. Único campo
   divergente do baseline: `created_at` do id 6 (2026-12-31T21:10:42Z). Nada mais no banco mudou.

3. **Captura 06 (capa quebrada).** A moldura `is-placeholder` não aparecia em captura porque o
   `<img loading="lazy">` não completava o pedido dentro do frame. Evidência final usa o próprio
   fixture "Teste" (capa vazia) isolado pela busca — placeholder renderizado, `alt="sem capa"`.
   O teste paralelo com URL inválida temporária foi feito e removido em seguida, como manda o plano.

4. **Captura 07 (banner de API).** O override de `window.fetch` não interceptava porque
   `loadItems()` chama `fetch(new URL(...))` (objeto, não string). Interceptação ajustada para
   `String(url)`; banner "API indisponível…" exibido e capturado.
