// Frontend da T1: consome GET /api/items.
// A8 (higiene XSS): texto sempre via textContent, nunca innerHTML com dados do banco.

const grid = document.getElementById("grid");
const banner = document.getElementById("error-banner");
const emptyState = document.getElementById("empty-state");
const count = document.getElementById("count");

// ---------------------------------------------------------------------------
// T5 — controles de busca/filtro/ordenação (A27 server-side, A31, A32)
// ---------------------------------------------------------------------------
const searchInput = document.getElementById("search-input");
const typeFilter = document.getElementById("type-filter");
const sortFilter = document.getElementById("sort-filter");

// T6 (Task 4): skeleton de carregamento — visível só até a primeira resposta.
const loadingState = document.getElementById("loading-state");
let firstLoad = true;
function showSkeleton() { loadingState.hidden = false; grid.hidden = true; }
function hideSkeleton() { loadingState.hidden = true; grid.hidden = false; }

// A32: contador de sequência — resposta de request obsoleto é descartada.
let loadSeq = 0;

async function loadItems() {
  // A31: sempre releva os valores ATUAIS dos controles — criar/editar/excluir
  // com filtro ativo re-fetcha com ele.
  const q = searchInput.value.trim();
  const type = typeFilter.value;
  const sort = sortFilter.value;
  const seq = ++loadSeq;
  if (firstLoad) showSkeleton(); // T6: skeleton apenas na primeira carga

  const url = new URL("/api/items", window.location.origin);
  if (q) url.searchParams.set("q", q);
  if (type) url.searchParams.set("type", type);
  if (sort && sort !== "recent") url.searchParams.set("sort", sort);
  const hasFilters = Boolean(q || type || sort !== "recent");

  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    if (seq !== loadSeq) return; // A32: resposta fora de ordem -> descarta
    banner.hidden = true;
    render(data, hasFilters);
    firstLoad = false; hideSkeleton(); // T6: primeira resposta -> esconde skeleton
  } catch (err) {
    // Review Focus 2 (T1): API fora do ar -> banner amigável, nunca tela branca.
    if (seq !== loadSeq) return;
    grid.replaceChildren();
    emptyState.hidden = true;
    banner.hidden = false;
    firstLoad = false; hideSkeleton(); // T6
    console.error("failed to load items:", err);
  }
}

// A32: debounce ~250ms na busca; selects atualizam imediato.
let searchTimer = null;
searchInput.addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(loadItems, 250);
});
typeFilter.addEventListener("change", loadItems);
sortFilter.addEventListener("change", loadItems);

function render(items, hasFilters = false) {
  grid.replaceChildren();
  if (items.length === 0) {
    // A30: estado vazio dinâmico — banco vazio vs filtro sem resultado.
    emptyState.textContent = hasFilters
      ? "Nenhum item encontrado para busca/filtro."
      : "Nenhum item no catálogo ainda.";
    emptyState.hidden = false;
  } else {
    emptyState.hidden = true;
  }
  count.textContent = `${items.length} item(ns)`;

  for (const item of items) {
    const card = document.createElement("article");
    card.className = "card";

    const img = document.createElement("img");
    img.className = "card-cover";
    img.alt = item.title;
    img.loading = "lazy";
    img.src = item.cover_url || "";
    // Review Focus 1: capa quebrada -> placeholder, nunca imagem estourada.
    img.onerror = () => {
      img.removeAttribute("src");
      img.classList.add("is-placeholder");
      img.alt = "sem capa";
    };

    const body = document.createElement("div");
    body.className = "card-body";

    const type = document.createElement("span");
    type.className = `card-type type-${item.type}`;
    type.textContent = item.type;

    const title = document.createElement("h2");
    title.className = "card-title";
    title.textContent = item.title;

    const notes = document.createElement("p");
    notes.className = "card-notes";
    notes.textContent = item.notes;

    const rating = document.createElement("span");
    rating.className = "card-rating";
    rating.textContent = `★ ${item.rating.toFixed(1)}`;

    // T3 (A19): botão "✏️ Editar" criado dentro de render(), em cada card.
    const editBtn = document.createElement("button");
    editBtn.className = "edit-btn";
    editBtn.type = "button";
    editBtn.textContent = "✏️ Editar";
    editBtn.addEventListener("click", () => openEditModal(item));

    // T4 (Review Focus 5): "🗑️ Excluir" ao lado de "✏️ Editar" no rodapé do card.
    const deleteBtn = document.createElement("button");
    deleteBtn.className = "delete-btn";
    deleteBtn.type = "button";
    deleteBtn.textContent = "🗑️ Excluir";
    deleteBtn.addEventListener("click", () => openDeleteModal(item));

    const actions = document.createElement("div");
    actions.className = "card-actions";
    actions.append(editBtn, deleteBtn);

    body.append(type, title, notes, rating, actions);
    // T6 (Task 2): wrapper estrutural da capa — mantém aspect-ratio e placeholder autorado
    // quando a URL quebra (onerror continua no <img>; CSS :has() desenha a moldura).
    const coverWrap = document.createElement("div");
    coverWrap.className = "card-cover-wrap";
    coverWrap.append(img);
    card.append(coverWrap, body);
    grid.append(card);
  }
}

loadItems();

// ---------------------------------------------------------------------------
// T2/T3 — modal de criação/edição (A11 <dialog>, A13 parser de 422, A16 duplo
// POST/PUT, A8 textContent).
// ---------------------------------------------------------------------------
const newBtn = document.getElementById("new-item-btn");
const dialog = document.getElementById("item-modal");
const form = document.getElementById("item-form");
const saveBtn = document.getElementById("save-btn");
const cancelBtn = document.getElementById("cancel-btn");
const formErrors = document.getElementById("form-errors");
const modalTitle = document.getElementById("modal-title");

// T3 (A19): estado único de modo — null = criar (POST), inteiro = editar (PUT).
let editingId = null;

// A13: mapa único PT para o parser de 422 (loc[-1] -> label)
const FIELD_LABELS = {
  title: "Título",
  type: "Tipo",
  cover_url: "Capa URL",
  rating: "Nota",
  notes: "Observações",
};

newBtn.addEventListener("click", () => {
  // A20: abrir "+ Novo item" SEMPRE em modo criar, form vazio.
  editingId = null;
  modalTitle.textContent = "Novo item";
  form.reset();
  formErrors.hidden = true;
  formErrors.replaceChildren();
  dialog.showModal();
});

// A20: fechar o dialog (Esc, cancel, X) zera o modo de edição.
dialog.addEventListener("close", () => {
  editingId = null;
  modalTitle.textContent = "Novo item";
});

// T3 (A19): reabre o MESMO modal pré-preenchido para editar o item.
function openEditModal(item) {
  editingId = item.id;
  modalTitle.textContent = "Editar item";
  form.reset();
  form.elements["title"].value = item.title;
  form.elements["type"].value = item.type;
  form.elements["cover_url"].value = item.cover_url || "";
  form.elements["rating"].value = item.rating;
  form.elements["notes"].value = item.notes;
  formErrors.hidden = true;
  formErrors.replaceChildren();
  dialog.showModal();
}

cancelBtn.addEventListener("click", () => {
  dialog.close(); // A11: Esc fecha; nenhum request é disparado
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  formErrors.hidden = true;
  formErrors.replaceChildren();

  const body = {
    title: form.elements["title"].value,
    type: form.elements["type"].value,
    cover_url: form.elements["cover_url"].value.trim() || null,
    rating: Number(form.elements["rating"].value),
    notes: form.elements["notes"].value,
  };

  saveBtn.disabled = true; // A16: evita duplo POST/PUT (duplo clique em "Salvar")
  try {
    const isEdit = editingId !== null;
    const res = await fetch(isEdit ? `/api/items/${editingId}` : "/api/items", {
      method: isEdit ? "PUT" : "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    if (res.status === 201 || res.status === 200) {
      dialog.close(); // A20: close zera editingId + modal-title
      await loadItems(); // card atualiza na hora; persiste após recarregar
      return;
    }

    if (res.status === 404) {
      // A22: 404 do PUT é caminho próprio (não reusa o parser de 422).
      formErrors.hidden = false;
      formErrors.textContent = "Item não encontrado — recarregue a página.";
      return;
    }

    if (res.status === 422) {
      const payload = await res.json().catch(() => null);
      showValidationErrors(payload);
      return;
    }

    console.error((isEdit ? "PUT" : "POST") + " /api/items inesperado:", res.status);
    formErrors.hidden = false;
    formErrors.textContent = "Não foi possível salvar. Tente novamente.";
  } catch (err) {
    console.error((editingId !== null ? "PUT" : "POST") + " /api/items falhou:", err);
    formErrors.hidden = false;
    formErrors.textContent = "Não foi possível salvar. Tente novamente.";
  } finally {
    saveBtn.disabled = false;
  }
});

function showValidationErrors(payload) {
  const errors =
    payload && Array.isArray(payload.detail) ? payload.detail : null;

  if (errors) {
    for (const err of errors) {
      const loc = Array.isArray(err.loc) ? err.loc : [];
      const last = loc[loc.length - 1];
      const label = FIELD_LABELS[last] ?? String(last ?? "Campo");
      const p = document.createElement("p");
      p.textContent = `${label}: ${err.msg}`; // A8: textContent, nunca innerHTML
      formErrors.append(p);
    }
  } else {
    formErrors.textContent = "Não foi possível salvar. Tente novamente.";
  }
  formErrors.hidden = false;
}

// ---------------------------------------------------------------------------
// T4 — exclusão com confirmação (A23 #delete-modal, A24 204/404, A25 sync).
// ---------------------------------------------------------------------------
const deleteDialog = document.getElementById("delete-modal");
const deleteMessage = document.getElementById("delete-message");
const deleteErrors = document.getElementById("delete-errors");
const confirmDeleteBtn = document.getElementById("confirm-delete-btn");
const cancelDeleteBtn = document.getElementById("cancel-delete-btn");

// T4: estado da exclusão — null = nada sendo excluído; inteiro = id alvo do DELETE.
let deletingId = null;

// A23: modal dedicado, separado do #item-modal; mostra o título entre aspas.
function openDeleteModal(item) {
  deletingId = item.id;
  deleteMessage.textContent = `Deseja realmente excluir "${item.title}"?`; // A8
  deleteErrors.hidden = true;
  deleteErrors.replaceChildren();
  deleteDialog.showModal();
}

cancelDeleteBtn.addEventListener("click", () => {
  deleteDialog.close(); // Review Focus 1: Cancelar fecha sem apagar nada
});

// Fechar por Esc/X também zera o estado (mesma regra A20 do modal de item).
deleteDialog.addEventListener("close", () => {
  deletingId = null;
});

confirmDeleteBtn.addEventListener("click", async () => {
  if (deletingId === null) return;
  const targetId = deletingId;
  deleteErrors.hidden = true;
  deleteErrors.replaceChildren();
  confirmDeleteBtn.disabled = true; // A16 também no DELETE
  try {
    const res = await fetch(`/api/items/${targetId}`, { method: "DELETE" });

    if (res.status === 204) {
      // A24: sucesso sem body -> card some na hora, sem F5.
      deleteDialog.close();
      await loadItems();
      return;
    }

    if (res.status === 404) {
      // A25: item já removido (outra aba) -> sincroniza o grid e mostra aviso.
      // loadItems() reesconde o banner em sucesso: o aviso vem DEPOIS dela.
      console.warn(`DELETE /api/items/${targetId}: item já não existe (404)`);
      deleteDialog.close();
      await loadItems();
      banner.hidden = false;
      banner.textContent =
        "Aquele item já foi removido (talvez em outra aba). A lista foi atualizada.";
      return;
    }

    console.error(`DELETE /api/items/${targetId} inesperado:`, res.status);
    deleteErrors.hidden = false;
    deleteErrors.textContent = "Não foi possível excluir. Tente novamente.";
  } catch (err) {
    console.error(`DELETE /api/items/${targetId} falhou:`, err);
    deleteErrors.hidden = false;
    deleteErrors.textContent = "Não foi possível excluir. Tente novamente.";
  } finally {
    confirmDeleteBtn.disabled = false;
  }
});
