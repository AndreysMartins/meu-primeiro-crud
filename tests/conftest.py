"""T7 (A39/A40): fixtures isoladas — a suíte JAMAIS toca data/crud.db.

db.get_connection() resolve db.DB_PATH em tempo de chamada (late binding),
então monkeypatch no módulo é suficiente; zero mudança no backend.
TestClient como context manager roda o lifespan real (init_db + seed)
contra o DB temporário -> cada teste começa com os 5 seeds canônicos.
"""

import pytest
from fastapi.testclient import TestClient

import db
from app import app

# Seed canônico (seed.py) — fonte dos asserts "5 seeds".
SEED_TITLES = {
    "Interestelar",
    "Matrix",
    "The Witcher 3: Wild Hunt",
    "Hollow Knight",
    "Duna",
}


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """TestClient com lifespan real sobre DB descartável em tmp_path."""
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "test.db")
    with TestClient(app) as test_client:
        yield test_client
