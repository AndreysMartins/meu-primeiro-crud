# T6 — Auditoria "antes" (fraquezas visíveis hoje)

Base: leitura de `static/css/styles.css` (305 linhas, 6 tokens em `:root`) + screenshots
`antes/` + análise visual das capturas 1440/375. Fraquezas observadas:

1. **Placeholder de capa sem desenho**: `.card-cover.is-placeholder` só pinta listras diagonais
   cinza e o `<img>` com `src=""` ainda vaza o `alt` "sem capa" + glifo de imagem quebrada do
   navegador. Falta um wrapper estrutural com um placeholder autorado.
2. **Badge de tipo monocromático**: `.card-type` usa sempre `--muted`; as classes `type-filme/
   jogo/livro` existem no JS mas sem cor própria no CSS. Sem semântica visual por categoria.
3. **Hierarquia de botões inconsistente**: primário amarelo se repete (`+ Novo item` e `#save-btn`)
   com pesos diferentes; `✏️ Editar` ghost-amarelo, `🗑️ Excluir` ghost-vermelho, cancel ghost-neutro.
   Ícones por **emoji** (✏️ 🗑️ +) — anti-padrão (craft-floor: não usar emoji como ícone).
4. **Sem estado de carregamento**: na primeira `loadItems()` a grade fica em branco até a resposta.
   Não existe skeleton.
5. **Foco sem anel padronizado**: `:focus` só em inputs; `:focus-visible` ausente em botões e
   selects interativos.
6. **Sem `aria-label`** na busca/nos selects; `#error-banner` sem `aria-live`.
7. **Hex crus fora de `:root`** em dezenas de lugares (bordas `#2c3140 #3a4150 #262a33 #5a2c26`,
   fundos `#2a1512 #232833 #2a2f3a`, textos `#15171c #ffb3ab #ff8b80`) — nada tokenizado além das
   6 cores base.
8. **Sem profundidade nem motion**: cards sem sombra; hover só `filter: brightness`; zero
   transições; zero `prefers-reduced-motion`.
9. **Tipografia sem escala**: h1 1.6rem sem tracking; pesos/alturas de linha implícitas; corpo
   0.88–1.05rem sem nome.
10. **Copy literal de código**: contador `#count` sai como "6 item(ns)".
11. **`empty-state`** é só texto solto, sem desenho/centralização; `#count` "Nenhum item…".
12. **`--muted` sobre fundo escuro ≈ 6.6:1** (ok AA), mas `#ff8b80` (excluir) e `#ffb3ab`
    (erro) são borderline — a medir (Task 5).

Contraste já medido na fase "antes" para registro: `--muted #9aa3b2` / `--surface #1a1d24`
≈ **6.6:1** (AA pass); `--text #e8eaf0` / `--surface #1a1d24` ≈ **14:1** (AAA).
