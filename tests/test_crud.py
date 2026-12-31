"""T7 (A41): caminhos felizes C/R/U/D + estáticos.

Cada teste recebe um DB temporário seedado com os 5 itens canônicos
(conftest) — nenhum teste depende do estado do anterior (Review Focus 2).
"""

from conftest import SEED_TITLES

ITEM_FIELDS = {"id", "title", "type", "cover_url", "rating", "notes"}


def test_get_lista_200_com_5_seeds(client):
    res = client.get("/api/items")
    assert res.status_code == 200
    assert res.headers["content-type"].startswith("application/json")
    data = res.json()
    assert len(data) == 5
    assert {i["title"] for i in data} == SEED_TITLES
    for item in data:
        assert ITEM_FIELDS <= set(item)


def test_post_valido_201_echo_com_id_e_persistencia(client):
    payload = {"title": "T7-criado", "type": "jogo", "cover_url": None,
               "rating": 7.5, "notes": "teste pytest"}
    res = client.post("/api/items", json=payload)
    assert res.status_code == 201
    created = res.json()
    assert isinstance(created["id"], int)
    assert created["title"] == "T7-criado"
    # persistência: GET passa a listar 6 com o novo id
    listing = client.get("/api/items").json()
    assert len(listing) == 6
    assert created["id"] in {i["id"] for i in listing}


def test_put_full_valido_200_campos_substituidos(client):
    target = client.get("/api/items").json()[0]["id"]
    full = {"title": "T7-editado", "type": "livro", "cover_url": None,
            "rating": 1.0, "notes": "substituiu tudo"}
    res = client.put(f"/api/items/{target}", json=full)
    assert res.status_code == 200
    updated = res.json()
    assert updated["id"] == target
    assert updated["title"] == "T7-editado"
    assert updated["type"] == "livro"
    assert updated["rating"] == 1.0
    assert updated["notes"] == "substituiu tudo"
    # leitura do item alterado confere
    again = [i for i in client.get("/api/items").json() if i["id"] == target][0]
    assert again["title"] == "T7-editado"
    assert again["rating"] == 1.0


def test_delete_204_sem_body(client):
    """Review Focus 3: 204 com body VAZIO — contrato que o frontend consome."""
    target = client.get("/api/items").json()[0]["id"]
    res = client.delete(f"/api/items/{target}")
    assert res.status_code == 204
    assert res.content == b""
    listing = client.get("/api/items").json()
    assert len(listing) == 4
    assert target not in {i["id"] for i in listing}


def test_fluxo_criar_editar_excluir_sumir_da_lista(client):
    """Teste encadeado (A41): fluxo completo contra a lista visível."""
    created = client.post("/api/items", json={
        "title": "T7-fluxo", "type": "filme", "cover_url": None,
        "rating": 5.0, "notes": ""}).json()
    assert len(client.get("/api/items").json()) == 6

    edited = client.put(f"/api/items/{created['id']}", json={
        "title": "T7-fluxo v2", "type": "jogo", "cover_url": None,
        "rating": 6.0, "notes": "editado"}).json()
    titles = {i["title"] for i in client.get("/api/items").json()}
    assert "T7-fluxo v2" in titles and "T7-fluxo" not in titles

    res = client.delete(f"/api/items/{created['id']}")
    assert res.status_code == 204 and res.content == b""
    final = client.get("/api/items").json()
    assert len(final) == 5
    assert "T7-fluxo v2" not in {i["title"] for i in final}


def test_get_raiz_devolve_html(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.headers["content-type"].startswith("text/html")
    # não amarra à copy (mudou na T6): prova que é um documento HTML servido
    assert res.text.lstrip().lower().startswith("<!doctype html")
    assert "<section id=\"grid\"" in res.text


def test_get_static_app_js_200(client):
    res = client.get("/static/js/app.js")
    assert res.status_code == 200
    assert len(res.content) > 0
