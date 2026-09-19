"""Função autoral usada exclusivamente para explicar os testes no projeto."""

from cliente import Cliente
from tarifas import tarifa


def calcular_frete(peso: float, zona: str, cliente: Cliente) -> float:
    if peso <= 0:
        raise ValueError("peso deve ser positivo")
    base = tarifa(zona)
    total = base + max(0, peso - 1) * 3
    if cliente.vip and peso <= 5:
        total *= 0.8
    return round(total, 2)
