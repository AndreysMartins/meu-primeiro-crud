"""FastAPI monolith: JSON API under /api + static frontend (plano A6/A7)."""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

import db
from models import Item, ItemCreate, ItemUpdate, SortKey, TypeFilter
from seed import seed

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.init_db()
    seed()  # idempotente (A5): garante os 5 cards no primeiro boot; nunca duplica
    yield


app = FastAPI(title="meu-primeiro-crud", lifespan=lifespan)


@app.get("/api/items", response_model=list[Item])
def get_items(
    q: str = "",
    type: TypeFilter | None = None,
    sort: SortKey = "recent",
) -> list[Item]:
    """T5 (A27): busca/filtro/ordenação server-side via query params.

    A28: type/sort validam pelos Literals — valor fora da whitelist -> 422
    automático do FastAPI. q livre; vazio = sem filtro.
    """
    return db.list_items(q or None, type, sort)


@app.post("/api/items", response_model=Item, status_code=201)
def post_item(data: ItemCreate) -> Item:
    # A13: 422 automático do Pydantic (título em branco/só espaços, rating fora
    # de 0–10, type fora do enum) — nada chega ao banco.
    return db.create_item(data)


@app.put("/api/items/{item_id}", response_model=Item)
def put_item(item_id: int, data: ItemUpdate) -> Item:
    """A18: 200 + Item atualizado; 404 quando o id não existe; 422 automático."""
    updated = db.update_item(item_id, data)
    if updated is None:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return updated


@app.delete("/api/items/{item_id}", status_code=204)
def delete_item_route(item_id: int) -> None:
    """A24: 204 No Content em sucesso; 404 {"detail": "Item não encontrado"}."""
    if not db.delete_item(item_id):
        raise HTTPException(status_code=404, detail="Item não encontrado")


@app.get("/")
def home() -> FileResponse:
    return FileResponse(BASE_DIR / "static" / "index.html")


app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
