# meu-primeiro-crud

Catálogo pessoal de itens (filmes, jogos, livros…) — um CRUD completo feito
do zero, em camadas revisadas uma a uma: backend FastAPI + SQLite portável,
frontend vanilla JS e testes automatizados.

![Demo do app: criar item, buscar ao vivo, ordenar](docs/demo/demo.gif)

## O que ele faz

- **Criar, editar e excluir** itens por modais (exclusão com confirmação).
- **Busca ao vivo** por título, **filtro por tipo** e **ordenação**
  (relevância, título A→Z, nota maior/menor) — tudo sem recarregar a página.
- **Capas por URL** com placeholder (moldura com iniciais) quando a imagem
  quebra.
- **Validação com mensagens em português** no formulário e erros da API em
  JSON (`detail`), consistentes em qualquer 4xx.
- **Banner amigável quando a API está fora do ar** — a página nunca vira
  tela branca nem mostra erro cru.
- Layout responsivo: grid largo em 1440px, coluna única legível em 375px.

## Stack

| Camada | Tecnologia |
|---|---|
| API | FastAPI + Uvicorn (Python 3.12) |
| Persistência | SQLite via `sqlite3` puro (schema portável, sem extensões) |
| Frontend | HTML + CSS + JavaScript vanilla (sem frameworks) |
| Testes | pytest + FastAPI TestClient (banco isolado em tmp, nunca toca o real) |

## Como rodar

```bash
git clone https://github.com/AndreysMartins/meu-primeiro-crud.git
cd meu-primeiro-crud

python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app:app --reload
```

Abra **http://127.0.0.1:8000**. O banco `data/crud.db` é criado na primeira
execução com 5 itens de seed (Interestelar, Matrix, The Witcher 3: Wild Hunt,
Hollow Knight, Duna).

> O diretório `data/` é local e **não** faz parte do repositório
> (`.gitignore` cobre o banco inteiro).

## Testes

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

32 testes verdes: CRUD feliz, 422/404 com contrato de erro JSON, validação
de query params e a shape de erro exigida pelo frontend. A suíte roda com um
banco temporário — o seu `data/crud.db` não é tocado.

## API

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/items` | Lista itens (`q`, `type`, `sort` opcionais) |
| POST | `/api/items` | Cria item (validação Pydantic) |
| GET | `/api/items/{id}` | Detalhe |
| PUT | `/api/items/{id}` | Atualização parcial |
| DELETE | `/api/items/{id}` | Remove (204) |

Erros: qualquer 4xx devolve JSON com a chave `detail` — forma validada pela
suíte de testes.

## Capturas

| | |
|---|---|
| Grid em 1440px | Layout em 375px (mobile) |
| ![Grid desktop](docs/screenshots/grid-1440.png) | ![Grid mobile](docs/screenshots/grid-375.png) |
| Modal de criação | |
| ![Modal criar](docs/screenshots/modal-criar.png) | |

## Estrutura

```
app.py            # FastAPI: rotas, lifespan, estáticos
db.py             # Camada SQLite (única fonte de SQL do projeto)
models.py         # Pydantic: entrada/saída e validação
seed.py           # Seeds canônicos (schema único compartilhado)
static/           # index.html, css, js — frontend vanilla
tests/            # suíte pytest (conftest isola o banco em tmp)
docs/             # design, evidências das tarefas e checklist visual
data/             # (local) SQLite — fora do git por contrato
```

## Licença

[MIT](LICENSE) © 2026 AndreysMartins
