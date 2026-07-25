"""ledger-core suite — all green on main."""
from ledger.core import Entry, average_txn, total


def _entries(*amounts):
    return [Entry(description="txn", amount=a) for a in amounts]


def test_total():
    assert total(_entries(10, 20, 30)) == 60


def test_average():
    assert average_txn(_entries(10, 20, 30)) == 20.0


def test_average_single():
    assert average_txn(_entries(42)) == 42.0


def test_average_of_empty_account():
    # No entries must not blow up — an empty account averages to 0.0.
    assert average_txn([]) == 0.0
