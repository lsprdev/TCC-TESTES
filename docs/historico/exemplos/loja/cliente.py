"""Modelo mínimo para o exemplo didático de frete."""

from dataclasses import dataclass


@dataclass
class Cliente:
    vip: bool = False
