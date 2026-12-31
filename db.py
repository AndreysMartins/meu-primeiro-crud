"""Persistence seam (A1): the ONLY file in this project that contains SQL.

Everything else sees just the Item model and the repository functions below.
Schema and SQL are deliberately portable (A3): common types only, no
AUTOINCREMENT, no FTS5, no JSON1 — so the T9 adapter can swap the inside of
this file (e.g. Postgres/Neon) without touching app.py or the frontend.
Schema changes after T1: ALTER TABLE documented here.
"""

import contextlib
import datetime
import os
import sqlite3
from pathlib import Path

from models import Item, ItemCreate, ItemUpdate

# A4 — never relative to CWD (uvicorn trap); CRUD_DB_PATH overrides it.
DB_PATH: Path = Path(
    os.environ.get("CRUD_DB_PATH")
    or Path(__file__).resolve().parent / "data" / "crud.db"
)

_SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
    id         INTEGER PRIMARY KEY,                -- sqlite: rowid; postgres: GENERATED ALWAYS AS IDENTITY (T9)
    title      TEXT    NOT NULL,
    type       TEXT    NOT NULL CHECK (type IN ('filme','jogo','livro')),
    cover_url  TEXT,
    rating     REAL    NOT NULL CHECK (rating >= 0 AND rating <= 10),
    notes      TEXT    NOT NULL DEFAULT '',
    created_at TEXT    NOT NULL                    -- ISO 8601 UTC gerado em Python
);
"""


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    # F2: `with conn:` só commita, não fecha — padronizado em contextlib.closing
    with contextlib.closing(get_connection()) as conn:
        conn.execute(_SCHEMA)
        conn.commit()


def row_to_item(row: sqlite3.Row) -> Item:
    return Item(**dict(row))


# T5 (A29): ORDER BY por dicionário FIXO (whitelist) — o valor do usuário
# nunca entra interpolado na SQL. Fragments portáveis (SQLite e Postgres).
_ORDER_BY: dict[str, str] = {
    "recent": "created_at DESC, id DESC",
    "rating_desc": "rating DESC, lower(title) ASC, id ASC",
    "rating_asc": "rating ASC, lower(title) ASC, id ASC",
    "title_asc": "lower(title) ASC, id ASC",
}


def _escape_like(value: str) -> str:
    """A29: protege % e _ literais digitados pelo usuário no LIKE.

    Ordem importa: escape da barra primeiro para não duplos-escapar os outros.
    """
    return (
        value.replace("\\", "\\\\")
        .replace("%", "\\%")
        .replace("_", "\\_")
    )


def list_items(
    q: str | None = None,
    item_type: str | None = None,
    sort: str = "recent",
) -> list[Item]:
    """T5 (A27/A29): busca por título (LIKE case-insensitive), filtro de tipo
    e ordenação por whitelist. Defaults mantêm os call sites antigos (seed.py).

    Sort inválido aqui é KeyError de programação — a validação de entrada do
    usuário acontece no app.py via Literal (A28/422).
    """
    where: list[str] = []
    params: list[object] = []
    if q:
        # A29: lower() dos dois lados = case-insensitive portável; ESCAPE
        # protege %/_ literais. Nenhum valor entra interpolado.
        where.append("lower(title) LIKE lower(?) ESCAPE '\\'")
        params.append("%" + _escape_like(q) + "%")
    if item_type:
        where.append("type = ?")
        params.append(item_type)

    sql = "SELECT * FROM items"
    if where:
        sql += " WHERE " + " AND ".join(where)
    sql += " ORDER BY " + _ORDER_BY[sort]

    with contextlib.closing(get_connection()) as conn:
        rows = conn.execute(sql, params).fetchall()
    return [row_to_item(row) for row in rows]


def create_item(data: ItemCreate) -> Item:
    """INSERT ... RETURNING (A3: portável para Postgres no T9).

    created_at gerado em Python como ISO 8601 UTC (A3) — nunca pelo banco.
    """
    created_at = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    with contextlib.closing(get_connection()) as conn:
        cur = conn.execute(
            "INSERT INTO items (title, type, cover_url, rating, notes, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?) RETURNING *",
            (data.title, data.type, data.cover_url, data.rating, data.notes, created_at),
        )
        row = cur.fetchone()  # RETURNING deixa o cursor aberto: ler antes do commit
        conn.commit()
        return row_to_item(row)


def get_item(item_id: int) -> Item | None:
    with contextlib.closing(get_connection()) as conn:
        row = conn.execute("SELECT * FROM items WHERE id = ?", (item_id,)).fetchone()
    return row_to_item(row) if row is not None else None


def update_item(item_id: int, data: ItemUpdate) -> Item | None:
    """UPDATE ... WHERE id = ? RETURNING * (A3: portável para Postgres no T9).

    A17: full replace — todos os campos do form.
    """
    with contextlib.closing(get_connection()) as conn:
        cur = conn.execute(
            "UPDATE items SET title = ?, type = ?, cover_url = ?, rating = ?, notes = ?"
            " WHERE id = ? RETURNING *",
            (data.title, data.type, data.cover_url, data.rating, data.notes, item_id),
        )
        row = cur.fetchone()  # RETURNING deixa o cursor aberto: ler antes do commit
        conn.commit()
    return row_to_item(row) if row is not None else None


def delete_item(item_id: int) -> bool:
    """A24: DELETE FROM items WHERE id = ?; True se rowcount > 0 (A1/A3)."""
    with contextlib.closing(get_connection()) as conn:
        cur = conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
        deleted = cur.rowcount > 0
        conn.commit()
    return deleted
