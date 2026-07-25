"""ledger-core — minimal account ledger math over validated entries."""
from pydantic import BaseModel


class Entry(BaseModel):
    """A single ledger line."""

    description: str
    amount: float


def total(entries: list[Entry]) -> float:
    """Sum of all entry amounts."""
    return sum(e.amount for e in entries)


def average_txn(entries: list[Entry]) -> float:
    """Mean transaction amount. An empty account averages to 0.0."""
    amounts = [e.amount for e in entries]
    if not amounts:
        return 0.0
    return sum(amounts) / len(amounts)
