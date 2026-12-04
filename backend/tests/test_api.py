PRODUTO = {
    "nome": "Café 500g",
    "categoria": "Mercearia",
    "quantidade": 3,
    "estoque_minimo": 5,
    "custo": 20.0,
    "margem_lucro": 50.0,
}


def criar_produto(client, **dados):
    response = client.post("/produtos/", json={**PRODUTO, **dados})
    assert response.status_code == 200
    return response.json()


def test_health_check(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_cria_produto_com_preco_de_venda(client):
    produto = criar_produto(client)
    assert produto["id"] == 1
    assert produto["preco_venda"] == 30.0


def test_lista_produtos(client):
    criar_produto(client)
    criar_produto(client, nome="Açúcar 1kg", custo=5.0, margem_lucro=20.0)

    response = client.get("/produtos/")
    assert response.status_code == 200
    nomes = [p["nome"] for p in response.json()]
    assert nomes == ["Café 500g", "Açúcar 1kg"]


def test_busca_produto_inexistente_retorna_404(client):
    response = client.get("/produtos/999")
    assert response.status_code == 404


def test_cria_produto_com_payload_invalido_retorna_422(client):
    response = client.post("/produtos/", json={"nome": "Sem custo"})
    assert response.status_code == 422


def test_atualiza_estoque(client):
    produto = criar_produto(client)

    response = client.patch(f"/estoque/{produto['id']}", json={"quantidade": 40})
    assert response.status_code == 200
    assert response.json()["quantidade"] == 40


def test_atualiza_estoque_de_produto_inexistente_retorna_404(client):
    response = client.patch("/estoque/999", json={"quantidade": 1})
    assert response.status_code == 404


def test_sugestoes_de_reposicao(client):
    criar_produto(client, nome="Baixo estoque", quantidade=1, estoque_minimo=5)
    criar_produto(client, nome="Estoque ok", quantidade=50, estoque_minimo=5)

    response = client.get("/previsoes/reposicao")
    assert response.status_code == 200

    sugestoes = {s["nome"]: s for s in response.json()}
    assert sugestoes["Baixo estoque"]["precisa_repor"] is True
    assert sugestoes["Baixo estoque"]["quantidade_sugerida"] == 9
    assert sugestoes["Estoque ok"]["precisa_repor"] is False
