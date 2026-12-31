# T6 — Design de referência (polimento visual)

Projeto: `meu-primeiro-crud` · Tarefa: T6 (polimento visual e acabamento)
Aplicado por: Hefesto · Data: 2026-12-31
Escopo alterado: **apenas** `static/index.html`, `static/css/styles.css`, `static/js/app.js`.
Back-end (`app.py`, `db.py`, `models.py`, `seed.py`) e banco: não alterados por esta tarefa.

---

## 1. Direção (rationale)

O app já funcionava (T1–T5). A T6 não reescreveu a interface: **endureceu o que já existia**.

1. **Identidade preservada.** A paleta dark + acento amarela da T5 foi mantida. O que mudou foi a
   *sistematização*: todo valor de cor passou a ser token em `:root`, sem hex crus espalhados.
2. **Hierarquia por restrição, não por decoração.** Título, tipo e nota ganharam tamanhos fixos de
   escala (não valores ad hoc). O tipo passou a chip com cor própria e tinta AA. Rodapé de card
   alinhado por `margin-top: auto` em grid de eixo Y — a linha de ações fica na mesma altura em
   cards de texto curto e longo.
3. **Superfície com profundidade real, contida.** Elevação em 2 níveis apenas
   (`--shadow-card` → `--shadow-card-hover`) + `translateY(-3px)`. Sem vidro, sem glow decorativo.
4. **Estado é design, não remendo.** Cada estado que o app pode mostrar recebeu tratamento próprio:
   carregando (skeleton shimmer), vazio (mensagem autorada), capa quebrada (moldura "Sem capa"),
   API fora do ar (banner), erro de validação PT (lista de mensagens no formulário).
5. **Acessibilidade como critério de aceite**, não como conferência: foco visível em todos os
   controles interativos, contraste medido, `prefers-reduced-motion` respeitado, toque ≥44 px.

**CSS puro — registro do plano.** Nenhuma dependência externa foi adicionada: sem CDN, sem
framework de UI, sem folha de estilo remota, sem fonte web, sem biblioteca JS. Tokens, escalas e
movimento vivem em `styles.css`; a moldura de capa é SVG inline em data-URI. O HTML não ganhou
`<link>` externo.

---

## 2. Paleta final (tokens)

| Token | Valor | Uso |
|-------|-------|-----|
| `--bg` | `#0f1115` | fundo da página |
| `--surface` | `#1a1d24` | cards, modais, controles |
| `--raised` | `#21252e` | hover/modal levemente acima da superfície |
| `--border` | `#2c3140` | borda padrão |
| `--border-soft` | `#262a33` | borda de repouso |
| `--border-hover` | `#3a4150` | borda em interação |
| `--text` | `#e8eaf0` | texto principal |
| `--muted` | `#9aa3b2` | texto secundário, contador |
| `--accent` | `#f5c518` | acento (CTA, nota, foco) |
| `--accent-ink` | `#15171c` | texto sobre acento |
| `--danger` | `#b3382c` | **cromo** de exclusão (borda/fundo), nunca texto |
| `--danger-soft` | `#2a1512` | fundo de estado de erro |
| `--danger-ink` | `#ffb3ab` | texto de erro |
| `--warn-ink` | `#ff8b80` | texto de alerta (`#delete-message`, hover de excluir) |
| `--type-filme-bg` / `-ink` | `rgba(224,106,84,.16)` / `#f0a894` | chip FILME |
| `--type-jogo-bg` / `-ink` | `rgba(56,189,153,.16)` / `#7fd6b4` | chip JOGO |
| `--type-livro-bg` / `-ink` | `rgba(120,140,240,.16)` / `#9fb0f5` | chip LIVRO |
| `--cover-a` / `--cover-b` | `#1f232c` / `#181b22` | gradiente da moldura de capa |
| `--sk-mid` | `#2b303a` | meio do shimmer do skeleton |
| `--scroll-thumb` | `#2f3542` | barra de rolagem |

Sombras: `--shadow-card` (repouso) · `--shadow-card-hover` (elevação) · `--shadow-modal`.
Raios: `--r-sm 6px` · `--r-md 10px` · `--r-lg 14px`.
Espaçamento (escala 4/8/12/16/24): `--s-1 … --s-5`.
Movimento: `--dur-fast 120ms`, `--dur 180ms`, `--ease cubic-bezier(.2,.7,.3,1)`.

## 3. Escala tipográfica

Fonte: `system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif` (sem fonte web).

| Token | Valor | Onde |
|-------|-------|------|
| `--fs-h1` | 1.6rem | título do app |
| `--fs-h2` | 1.2rem | título de modal |
| `--fs-title` | 1.05rem | título de card |
| `--fs-base` | 1rem | corpo, controles |
| `--fs-sm` | 0.875rem | descrição, botões de ação |
| `--fs-xs` | 0.75rem | chip de tipo, contador, placeholder "Sem capa" |
| `--lh-base` | 1.5 | corpo |
| `--lh-tight` | 1.2 | títulos |
| `--track-tight` | -0.01em | títulos |

Razão da escala: 1.6 / 1.2 / 1.05 / 1.0 / 0.875 / 0.75 — passos suficientes para separar
nível de página, nível de card e metadado sem criar degrau ambíguo entre corpo e legenda.

---

## 4. Antes → depois

| Aspecto | Antes | Depois |
|---------|-------|--------|
| Cores | hex repetidos ao longo da folha | tokens em `:root`; nenhum hex cru fora dos tokens |
| Card | bloco plano, borda única | `--surface` + sombra em 2 níveis, raio `--r-md`, hover com elevação e `translateY(-3px)` |
| Chip de tipo | texto simples | chip colorido por tipo (`--type-*`) com tinta AA/AAA |
| Nota | número solto | estrela `--accent` + número, alinhada ao rodapé do card |
| Rodapé do card | altura variável entre cards | `margin-top:auto` → ações na mesma linha em todos os cards |
| Capa | `<img>` cru; URL quebrada estourava | `.card-cover-wrap` com gradiente e placeholder autorado "Sem capa" (SVG data-URI via `:has()`) |
| Carregando | tela vazia | skeleton de 4 cards com shimmer |
| Vazio / sem resultado | grid vazio silencioso | mensagem autorada distinguindo "sem itens" de "nenhum resultado" |
| API fora do ar | tela branca | banner `--danger-soft` + borda `--danger` + `--danger-ink` |
| Erro de validação | mensagem crua | lista de erros PT no formulário (`#form-errors`), campo a campo |
| Foco | padrão do navegador | `:focus-visible` com anel `--accent` em botões e selects |
| Movimento | transições inconsistentes | durações/ease tokenizadas + `@media (prefers-reduced-motion: reduce)` |
| Mobile | controles apertados | `@media (max-width: 480px)`: coluna única, alvos ≥44 px, modais ≤90vw |

Evidência 1:1 (8 screenshots, sha256 e mtimes): `docs/evidencia-t6/manifest.md`,
`docs/evidencia-t6/antes/manifest.json`, `docs/evidencia-t6/depois/_manifest.json`.

---

## 5. Contraste verificado (WCAG, calculado)

Fonte dos números: `docs/evidencia-t6/contrast-t6.json` (razões calculadas sobre os tokens finais).

| Par | Razão | Nível |
|-----|-------|-------|
| `--text` / `--bg` | 15.71 | AAA |
| `--text` / `--surface` | 14.02 | AAA |
| `--text` / `--raised` | 12.76 | AAA |
| `--muted` / `--bg` | 7.43 | AAA |
| `--muted` / `--surface` | 6.63 | AA |
| `--accent` / `--bg` | 11.59 | AAA |
| `--accent` / `--surface` | 10.35 | AAA |
| `--accent-ink` / `--accent` | 11.00 | AAA |
| `--danger-ink` / `--danger-soft` | 10.12 | AAA |
| `--danger-ink` / `--bg` | 11.06 | AAA |
| `--warn-ink` / `--bg` | 8.33 | AAA |
| `--type-jogo-ink` / chip | 7.44 | AAA |
| `--type-filme-ink` / chip | 7.03 | AAA |
| `--type-livro-ink` / chip | 6.38 | AA |
| `#fff` / `--danger` (botão confirmar exclusão) | 5.97 | AA |
| `--danger` / `--surface` | 2.83 | — cromo, ver abaixo |

**Nota sobre `--danger`.** O token tem 2.83 sobre `--surface` e 3.17 sobre `--bg`, mas ele **nunca
pinta texto**: as únicas ocorrências são `border-color`, `background` e `border-left`
(`styles.css:227, 231, 352`). O texto de erro usa `--danger-ink` (11.06) e `--warn-ink` (8.33);
o botão de confirmar exclusão usa texto branco sobre `--danger` (5.97, AA). Nenhum texto do app
fica abaixo de AA.

## 6. Movimento e reduced-motion

- Transições tokenizadas (`--dur` 180ms / `--dur-fast` 120ms, `--ease cubic-bezier(.2,.7,.3,1)`):
  elevação de card, hover de botão, selects, shimmer do skeleton.
- Hover medido em runtime: `transform: none → matrix(1,0,0,1,0,-3)` (i.e. `translateY(-3px)`) com
  troca para `--shadow-card-hover`.
- Foco medido em runtime: anel `rgba(245,197,24,…)` em selects e `2px solid #f5c518` em botões
  via `:focus-visible`.
- `@media (prefers-reduced-motion: reduce)` presente na folha (456 linhas) e suprimindo a animação
  de shimmer. Limitação registrada: na emulação CDP usada, a propriedade `transition` continuou
  declarada no estilo calculado — o que foi verificado é a **declaração** da regra e a supressão da
  animação de shimmer, não a anulação de toda transição pelo browser emulado.

## 7. Smoke funcional após o polimento (Review Focus 3)

Executado em runtime contra a API local (2026-12-31, ~17:4x–18:1x):

- Grid renderiza os 6 itens; contador do rodapé correto.
- Busca `q=witch` → 1 card. Busca sem correspondência → estado vazio autorado.
- Filtro `type=jogo` → 2 cards; ordenação `rating_desc` → Witcher (9.5) antes de Hollow Knight (8.0).
  *Nota de método:* o teste exige `dispatchEvent(new Event('change'))` no `<select>` — atribuir
  `.value` sozinho não dispara o listener, e o grid não muda.
- POST com título só espaços → **422** com mensagem PT renderizada em `#form-errors`:
  "Título: Value error, não pode conter apenas espaços".
- Capa quebrada → moldura `is-placeholder` com `alt="sem capa"` (fixture "Teste").
- API indisponível (fetch interceptado) → banner "API indisponível…" exibido, grid não fica branco.
- Nenhum uso de `innerHTML` no caminho de render; textos por `textContent`.

## 8. Mtimes (prova de sequência)

| Artefato | mtime |
|----------|-------|
| último screenshot "antes" (`antes/manifest.json`) | 2026-12-31T13:56:46 |
| `audit-t6-antes.md` | 2026-12-31T13:57:17 |
| **primeiro edit de código** (`static/js/app.js`) | 2026-12-31T14:09:30 |
| `static/index.html` | 2026-12-31T14:34:55 |
| `static/css/styles.css` | 2026-12-31T14:44:34 |
| `contrast-t6.json` | 2026-12-31T17:45:39 |
| suíte "depois" (8 PNG) | 17:55:14 → 18:10:52 |
| `manifest.md` atualizado | 2026-12-31T18:14:48 |

O primeiro edit de código é posterior ao último screenshot "antes". ✔

## 9. Estado final

- Banco: **6 itens originais** (ids 1–6: Interestelar, Matrix, The Witcher 3, Hollow Knight, Duna,
  Teste) — ordem `recent` Teste, Duna, Hollow Knight, Witcher, Matrix, Interestelar.
  Divergência única: `created_at` do id 6 (`2026-12-31T21:10:42Z`), pois o card foi recriado via
  API depois de ter sido removido durante o smoke. Campos funcionais idênticos ao baseline.
- Servidor: **derrubado**. Porta 8000 **livre** (sem listener; probe HTTP → conexão recusada).
- Git: **nenhum** (sem `.git`, nenhuma operação git executada).
- Hashes de back-end inalterados: `app.py 616d71bff44b`, `db.py ef8082ec8e02`,
  `models.py a5cb158967ca`, `seed.py eb70d43dae92`.
- Estáticos alterados: `index.html 5ee0619b7aeb`, `styles.css ec35d92a6f80`, `app.js 98caa7415bf4`.
- `app.js`: 11.872 → 12.711 bytes (≈ +23 linhas, aditivo, zero linhas removidas) — dentro do
  orçamento de ≤40 linhas de JS anunciado no plano. Funções de contrato (seq de carga, rótulos de
  campo, guards, mensagens PT, `textContent`) preservadas.

## 10. Pendências e honestidade

- As capturas da suíte "depois" foram refeitas às 18:10 para refletir o grid de 6 itens; as
  versões anteriores (5 itens, com o smoke incompleto) foram substituídas — os hashes deste
  documento são os dos arquivos hoje em disco.
- O teste de `prefers-reduced-motion` prova a declaração CSS e a supressão do shimmer, não o
  comportamento de todos os browsers reais.
- O par `--danger`/`--surface` segue abaixo de AA como *cromo*; se a T7 introduzir texto nessa cor,
  o token precisa ser reavaliado antes.
