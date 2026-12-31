"""Idempotent seed (A5): inserts exactly 5 demo items only when the table is empty.

A1: este arquivo NÃO contém SQL — tudo passa por db.create_item (F1).
"""

import db
from models import ItemCreate


def seed() -> None:
    if db.list_items():
        return  # already seeded — running twice keeps the same count (Review Focus 4)

    demo_items = [
        # (title, type, cover_url, rating, notes)
        ("Interestelar", "filme",
         "https://upload.wikimedia.org/wikipedia/pt/3/3a/Interstellar_Filme.png",
         9.0, "Ficção científica de Nolan. Trilha do Hans Zimmer."),
        ("Matrix", "filme",
         "https://upload.wikimedia.org/wikipedia/pt/c/c1/The_Matrix_Poster.jpg",
         8.5, "Clássico cyberpunk com coreografia de kung fu."),
        ("The Witcher 3: Wild Hunt", "jogo",
         "https://upload.wikimedia.org/wikipedia/pt/0/06/TW3_Wild_Hunt.png",
         9.5, "RPG open world. Melhor DLC: Blood and Wine."),
        ("Hollow Knight", "jogo",
         "https://upload.wikimedia.org/wikipedia/pt/a/a1/Hollow_Knight_Cover.jpg",
         8.0, "Metroidvania desafiador, mapa enorme."),
        ("Duna", "livro",
         "https://upload.wikimedia.org/wikipedia/pt/3/39/Duna_-_Frank_Herbert.jpg",
         10.0, "Frank Herbert, 1965. Ecologia e política em Arrakis."),
    ]

    for title, item_type, cover_url, rating, notes in demo_items:
        db.create_item(ItemCreate(title=title, type=item_type, cover_url=cover_url,
                                  rating=rating, notes=notes))


if __name__ == "__main__":
    db.init_db()
    seed()
    print(f"seed done — {len(db.list_items())} items in DB")
