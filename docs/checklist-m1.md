# Checklist M1 — meu-primeiro-crud (para o Operator)

Checklist final da Milestone 1 (T1–T7). Rodar **no navegador**, de cima para
baixo. Cada item tem critério objetivo: ou passa, ou é defeito reportado.
Nada aqui exige ler código.

## Como subir o servidor

```
cd E:\Hermes_Project\Trabalho\meu-primeiro-crud
.venv\Scripts\activate
uvicorn app:app --reload
```

Abrir **http://127.0.0.1:8000** no navegador. O banco (`data/crud.db`) já tem
6 itens: Interestelar, Matrix, The Witcher 3: Wild Hunt, Hollow Knight, Duna,
Teste.

Dica de janela: rode os itens 1–6 e 8–10 com janela larga (~1280px+) e o item 7
com a janela estreita (~375px).

## As 10 verificações

1. **Grid inicial** — A página abre mostrando 6 cards com título, tipo, capa e
   nota, e o contador "6 item(ns)". Critério: os 6 cards aparecem inteiros, sem
   scroll horizontal.

2. **Criar item (modal)** — Clique "+ Novo item" → modal abre com campos
   VAZIOS → preencher título "Check M1", tipo Livro, nota 8 → Salvar.
   Critério: modal fecha, card "Check M1" aparece, contador vira "7 item(ns)".

3. **Editar item (modal)** — Abrir "Check M1" → os campos mostram os valores
   atuais → alterar título para "Check M1 v2" e nota para 9 → Salvar.
   Critério: o card atualiza na tela sem F5; reabrindo o modal, os campos
   mostram os valores NOVOS.

4. **Criar-após-fechar-edição começa vazio (A20)** — Abrir o modal de editar
   qualquer item, fechar com Cancelar, clicar "+ Novo item". Critério: o
   formulário novo está totalmente VAZIO (sem restos do item editado).

5. **Exclusão com confirmação (A19)** — Click em excluir no "Check M1 v2" →
   abre modal de CONFIRMAÇÃO (não apaga direto) → Confirmar. Critério: card
   some sem F5, contador volta a "6 item(ns)". Refazer a exclusão de outro
   item cancelando na confirmação: o card permanece.

6. **Busca / filtro / ordenação ao vivo** — Na barra: digitar "witch" → 1 card
   (The Witcher), sem F5; tipo "Jogos" + ordenação "Nota (maior → menor)" →
   Witcher (9.5) antes de Hollow Knight (8.0); buscar "zzz" → mensagem "Nenhum
   item encontrado para busca/filtro."; limpar busca → 6 cards; ordenar "Título
   (A → Z)" → Matrix, Interestelar... Critério: tudo muda só de digitar /
   selecionar, sem recarregar a página.

7. **Layout 375px** — Com janela em ~375px: barra de busca/filtros empilhada
   (busca, tipo, ordenação em linhas verticais), cards em coluna única,
   modal de criação legível e rolável. Critério: sem barra de rolagem
   horizontal e sem texto cortado em nenhum momento.

8. **Capa quebrada → moldura** — O card "Teste" tem capa inválida. Critério:
   aparece a moldura/placeholder com as iniciais do título, não uma imagem
   quebrada nem um buraco no layout.

9. **Formulário inválido → mensagens PT (A13/A42)** — "+ Novo item" com título
   vazio (ou nota 11) → Salvar. Critério: o modal NÃO fecha; abaixo dos campos
   aparecem mensagens em português ("Título é obrigatório", "Nota deve estar
   entre 0 e 10"). Corrigir → salva normalmente.

10. **API fora do ar → banner amigável (A43)** — Com a página aberta, derrube o
    `uvicorn` (Ctrl+C no terminal) e clique em qualquer filtro/busca (ou
    "+ Novo item" → Salvar). Critério: aparece o banner vermelho "API
    indisponível. Suba o servidor com uvicorn app:app --reload e recarregue.";
    a página continua desenhada (cabeçalho e barra visíveis), sem tela branca,
    sem erro técnico na tela, sem alert nativo do navegador.

## O que conta como "ok M1"

- Os 10 itens passam, na ordem, partindo do estado inicial (6 itens).
- Nenhum item original desaparece sem você ter excluído explicitamente.
- O banco termina com os 6 originais + nada extra (desfaça o "Check M1" como
  indicado nos itens 3–5).
- (Referência automatizada: `python -m pytest -q` → 32 testes verdes — roda
  Hades, não o Operator.)

## O que reportar como defeito

Para cada falha, reportar na room: número do item do checklist, passo exato
feito, navegador usado e captura de tela. Defeitos que valem reprovação:

- Card some, duplica ou não atualiza sem ação sua.
- Modal fecha com dados inválidos, ou formulário de criação abre preenchido.
- Mensagem de erro em inglês ou texto técnico (JSON cru na tela).
- Alert nativo do navegador (`alert()`).
- Scroll horizontal em 375px, ou texto cortado.
- Imagem quebrada sem placeholder.
- F5 necessário para ver uma mudança que deveria ser ao vivo.
- Mudança que persiste no banco sem você ter salvo.
