"""Pydantic models shared by API validation and responses (plano A6)."""

from typing import Literal

from pydantic import BaseModel, Field, field_validator

ItemType = Literal["filme", "jogo", "livro"]
# T5 (A28): whitelist do query param ?type= (reuso de ItemType)
TypeFilter = ItemType
# T5 (A28): whitelist do query param ?sort=
SortKey = Literal["recent", "rating_desc", "rating_asc", "title_asc"]


class ItemBase(BaseModel):
    # A14 + F6: sem strip_whitespace (kwarg inerte no Pydantic 2.14, emitia
    # PydanticDeprecatedSince20 a cada import). O validator abaixo garante
    # a rejeicao de "   " e grava o titulo limpo (A21).
    title: str = Field(min_length=1, max_length=120)
    type: ItemType
    cover_url: str | None = None
    rating: float = Field(ge=0, le=10)
    notes: str = ""

    @field_validator("title")
    @classmethod
    def _title_not_blank(cls, v: str) -> str:
        if not v.strip():
            # A13: o msg é exibido tal qual no frontend — em PT.
            raise ValueError("não pode conter apenas espaços")
        return v.strip()  # A21: título é gravado limpo (" oi " -> "oi")


class Item(ItemBase):
    id: int
    created_at: str  # ISO 8601 UTC, ex.: "2026-12-31T10:30:00+00:00"


class ItemCreate(ItemBase):
    """Body do POST /api/items (contrato T2); sem id/created_at."""


class ItemUpdate(ItemBase):
    """Body do PUT /api/items/{item_id} (A17: full replace); sem id/created_at."""
