"""Casos com resultados esperados e limites definidos na regra de negócio."""

import pytest

from cliente import Cliente
from frete import calcular_frete


@pytest.mark.parametrize(
    "peso,vip,esperado",
    [
        pytest.param(5, True, 17.60, id="vip-no-limite-de-5kg"),
        pytest.param(5.01, True, 22.03, id="vip-acima-do-limite"),
        pytest.param(5, False, 22.00, id="nao-vip-sem-desconto"),
    ],
)
def test_valor_do_frete(peso, vip, esperado):
    assert calcular_frete(peso, "SUL", Cliente(vip=vip)) == pytest.approx(esperado)


@pytest.mark.parametrize("peso", [-1, 0], ids=["negativo", "zero"])
def test_rejeita_peso_nao_positivo(peso):
    with pytest.raises(ValueError, match="peso deve ser positivo"):
        calcular_frete(peso, "SUL", Cliente())


def test_rejeita_zona_invalida():
    with pytest.raises(ValueError, match="zona invalida"):
        calcular_frete(2, "CENTRO", Cliente())
