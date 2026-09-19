"""Asserção permissiva: os três defeitos didáticos continuam positivos."""

from cliente import Cliente
from frete import calcular_frete


def test_frete_positivo():
    assert calcular_frete(2, "SUL", Cliente()) >= 0
