# T6 — Manifesto de baseline "antes"

Captura: 2026-12-31T13:56 (UTC-3) · método: Browser Use (Chromium) em `http://127.0.0.1:8000/`.
Servidor em execução no momento da captura. Estado `banner-api` obtido **sem derrubar o servidor**:
override temporário de `window.fetch` para `/api/*` (rejeita com network error) + reexecução de
`loadItems()`, reproduzindo o caminho do catch "API fora do ar".

Viewports canônicos (A37a): desktop **1440×1400**, mobile **375×900**. Frame sempre com o alvo
inteiro dentro (F12).

## Evidência "antes" (capturada ANTES de qualquer edição de `static/*`)

| # | Estado | Arquivo | SHA-256 (16) | Tamanho | Mtime local |
|---|---|---|---|---|---|
| 01 | grid-1440 | `t6-antes-01-grid-1440.png` | `0621e2f579c56bda` | 908397 | 2026-12-31T13:56:01 |
| 02 | grid-375 | `t6-antes-02-grid-375.png` | `bade914d0fd4df26` | 23245 | 2026-12-31T13:56:38 |
| 03 | modal-criar | `t6-antes-03-modal-criar.png` | `9db8ba33f961f373` | 683517 | 2026-12-31T13:56:04 |
| 04 | modal-excluir | `t6-antes-04-modal-excluir.png` | `f64bb98ad77b3c3c` | 847471 | 2026-12-31T13:56:16 |
| 05 | sem-result | `t6-antes-05-sem-result.png` | `1f34a641b57db201` | 22722 | 2026-12-31T13:56:20 |
| 06 | capa-quebrada | `t6-antes-06-capa-quebrada.png` | `6dceb90f3ba3d795` | 34430 | 2026-12-31T13:56:23 |
| 07 | banner-api | `t6-antes-07-banner-api.png` | `f5c26f69c69b7a2d` | 116948 | 2026-12-31T13:56:36 |

Has completo (SHA-256) e mtimes em `manifest.json` ao lado.

## Referências de hash dos arquivos-fonte / back-end (estado congelado na T6)

| Arquivo | SHA-256 (8) | Tamanho | Mtime local |
|---|---|---|---|
| `app.py` | `616d71bf` | 2201 | 2026-12-31T11:47 |
| `db.py` | `ef8082ec` | 5552 | 2026-12-31T11:44 |
| `models.py` | `a5cb1589` | 1448 | 2026-12-31T11:44 |
| `seed.py` | `eb70d43d` | 1652 | 2026-12-31T09:44 |
| `static/index.html` | `de1049d8` | 3574 | 2026-12-31T11:49 |
| `static/css/styles.css` | `93e0dc0c` | 6377 | 2026-12-31T11:56 |
| `static/js/app.js` | `4e17c04f` | 11872 | 2026-12-31T11:50 |
| `data/crud.db` | `0969c7ff` | 8192 | 2026-12-31T11:54 |

### ⚠ Divergência de hash de back-end (repor à @atena / @zeus)

O plano T6 (Task 5, step 3) traz a baseline de back-end gravada pela @atena:
`db.py cb9baa24`, `app.py 4651192c`, `models.py c54e20c8`. O hash **real** dos arquivos em disco
nesta T6 difere:

| Arquivo | baseline @atena (plano) | observado na T6 |
|---|---|---|
| `app.py` | `4651192c` | `616d71bf` |
| `db.py` | `cb9baa24` | `ef8082ec` |
| `models.py` | `c54e20c8` | `a5cb1589` |

Interpretação (hipótese a validar): o back-end foi alterado **depois** que a @atena registrou a
baseline T5 (ou a baseline usa outro algoritmo/truncamento). A T6 **não** edita nenhum arquivo de
back-end — os 3 mantêm os hashes observados acima do início ao fim da T6. Recomenda-se que a @atena
re-concile a baseline em `tarefas.md`/`INDICE.md` para a próxima revisão. Nenhuma mudança de
contrato funcional detectada visualmente durante o smoke (detalhado no report).
