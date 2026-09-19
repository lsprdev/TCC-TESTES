"""Tarifas fictícias; não representam preços reais."""

TARIFAS = {"SUL": 10.0, "NORTE": 20.0}


def tarifa(zona: str) -> float:
    if zona not in TARIFAS:
        raise ValueError("zona invalida")
    return TARIFAS[zona]
