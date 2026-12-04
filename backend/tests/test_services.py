import pytest

from app.services.calculo_precificacao import calcular_preco_venda
from app.services.sugestao_reposicao import calcular_sugestao_reposicao


def test_preco_venda_aplica_margem():
    assert calcular_preco_venda(custo=100, margem_lucro=30) == 130.0


def test_preco_venda_arredonda_duas_casas():
    assert calcular_preco_venda(custo=9.99, margem_lucro=15) == 11.49


@pytest.mark.parametrize("custo, margem", [(-1, 30), (10, -5)])
def test_preco_venda_rejeita_valores_negativos(custo, margem):
    with pytest.raises(ValueError):
        calcular_preco_venda(custo=custo, margem_lucro=margem)


def test_reposicao_nao_necessaria_acima_do_minimo():
    assert calcular_sugestao_reposicao(quantidade=10, estoque_minimo=5) == {
        "precisa_repor": False,
        "quantidade_sugerida": 0,
    }


def test_reposicao_sugere_dobro_do_minimo():
    resultado = calcular_sugestao_reposicao(quantidade=2, estoque_minimo=5)
    assert resultado == {"precisa_repor": True, "quantidade_sugerida": 8}


def test_reposicao_no_limite_do_minimo():
    resultado = calcular_sugestao_reposicao(quantidade=5, estoque_minimo=5)
    assert resultado["precisa_repor"] is True
    assert resultado["quantidade_sugerida"] == 5
