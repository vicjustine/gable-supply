"""Freight quote lookup against the carrier service."""

from __future__ import annotations

from dataclasses import dataclass

BASE_RATE_CENTS = 1850
PER_KG_CENTS = 42


@dataclass(frozen=True)
class Quote:
    carrier: str
    weight_kg: int

    @property
    def total_cents(self) -> int:
        return BASE_RATE_CENTS + (self.weight_kg * PER_KG_CENTS)

    def formatted(self) -> str:
        return f"{self.carrier}: {self.total_cents / 100:,.2f}"


def cheapest(quotes: list[Quote]) -> Quote | None:
    return min(quotes, key=lambda q: q.total_cents, default=None)
