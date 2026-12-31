"""T7 (A41/A42): validações -> 422, 404 JSON e o contrato de shape que a UI consome.

A42: todo status >= 400 responde application/json com "detail" presente —
a API nunca devolve HTML de erro. O teste de shape amarra o payload do
FastAPI ao parser PT do static/js/app.js (A13/A22): ele lê detail[].loc
(usando loc[-1] como nome de campo) e detail[].msg.
"""

import pytest

VALID_BODY = {"title": "Válido", "type": "filme", "cover_url": None,
              "rating": 5.0, "notes": ""}

# Matriz de POST inválido (A41)
INVALID_POSTS = [
    ("titulo vazio", {**VALID_BODY, "title": ""}),
    ("titulo so-espacos", {**VALID_BODY, "title": "   "}),
    ("rating 11", {**VALID_BODY, "rating": 11}),
    ("rating -0.1", {**VALID_BODY, "rating": -0.1}),
    ("type invalido", {**VALID_BODY, "type": "Filme"}),
]

# Casos de query param inválidos (A28)
INVALID_QUERIES = [
    ("sort invalido", "/api/items?sort=invalido"),
    ("type query invalido", "/api/items?type=Filme"),
]

# Todos os erros usados pelo teste A42 (content-type JSON + detail presente)
ALL_ERROR_CASES = (
    [("post", "/api/items", body) for _, body in INVALID_POSTS]
    + [("put", "/api/items/1", {"title": "so titulo"})]
    + [("put", "/api/items/99999", VALID_BODY)]
    + [("delete", "/api/items/99999", None)]
    + [("get", url, None) for _, url in INVALID_QUERIES]
)


@pytest.mark.parametrize("label,body", INVALID_POSTS,
                         ids=[label for label, _ in INVALID_POSTS])
def test_post_invalido_422(client, label, body):
    res = client.post("/api/items", json=body)
    assert res.status_code == 422, label
    assert "application/json" in res.headers["content-type"]
    assert len(client.get("/api/items").json()) == 5  # nada chegou ao banco


def test_put_corpo_parcial_422_nunca_null_silencioso(client):
    """A17 full-replace: PUT com só title -> 422 (não atualiza parcialmente)."""
    res = client.put("/api/items/1", json={"title": "só o título"})
    assert res.status_code == 422
    untouched = client.get("/api/items").json()
    item1 = [i for i in untouched if i["id"] == 1][0]
    assert item1["title"] != "só o título"


@pytest.mark.parametrize("label,url", INVALID_QUERIES,
                         ids=[label for label, _ in INVALID_QUERIES])
def test_query_param_invalido_422(client, label, url):
    res = client.get(url)
    assert res.status_code == 422, label
    assert "application/json" in res.headers["content-type"]
    assert "detail" in res.json()


def test_put_inexistente_404_json(client):
    res = client.put("/api/items/99999", json=VALID_BODY)
    assert res.status_code == 404
    assert res.json() == {"detail": "Item não encontrado"}


def test_delete_duplo_segunda_chamada_404(client):
    target = client.get("/api/items").json()[0]["id"]
    first = client.delete(f"/api/items/{target}")
    assert first.status_code == 204
    second = client.delete(f"/api/items/{target}")
    assert second.status_code == 404
    assert second.json() == {"detail": "Item não encontrado"}


@pytest.mark.parametrize("label,body", INVALID_POSTS,
                         ids=[label for label, _ in INVALID_POSTS])
def test_shape_422_e_contrato_do_parser_ui(client, label, body):
    """A42: amarra o payload ao que showValidationErrors(app.js) extrai de fato.

    O parser da UI exige: payload.detail como ARRAY; cada item com 'loc'
    (array; loc[-1] = nome do campo -> FIELD_LABELS) e 'msg' (string).
    Se o FastAPI mudar o shape, a UI quebra — este teste trava isso.
    """
    res = client.post("/api/items", json=body)
    detail = res.json()["detail"]
    assert isinstance(detail, list) and len(detail) >= 1
    for err in detail:
        assert isinstance(err["loc"], list) and len(err["loc"]) >= 1
        assert isinstance(err["msg"], str) and err["msg"]
        # loc[-1] precisa ser o nome do campo (ex.: "title"), não índice numérico
        assert isinstance(err["loc"][-1], str)
    locs_last = {err["loc"][-1] for err in detail}
    expected_field = {
        "titulo vazio": "title", "titulo so-espacos": "title",
        "rating 11": "rating", "rating -0.1": "rating",
        "type invalido": "type",
    }[label]
    assert expected_field in locs_last
    # loc do corpo: ["body", "<campo>"] — exatamente o que FIELD_LABELS resolve
    target_err = next(e for e in detail if e["loc"][-1] == expected_field)
    assert "body" in target_err["loc"]


@pytest.mark.parametrize("method,path,body", ALL_ERROR_CASES,
                         ids=[f"{m} {p}" for m, p, _ in ALL_ERROR_CASES])
def test_todo_erro_responde_json_com_detail(client, method, path, body):
    """A42: a API nunca devolve HTML de erro."""
    res = client.request(method, path, json=body)
    assert res.status_code >= 400
    assert res.headers["content-type"].startswith("application/json")
    payload = res.json()
    assert "detail" in payload
