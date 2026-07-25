# ledger-core

Minimal account-ledger math over pydantic-validated entries, used as a test
subject for the
[Self-Healing Autonomous SRE Agent](https://github.com/RayirthDinesh/Self-Healing-Autonomous-DevOps-Agent).
Push to `main` or `bug/*` runs pytest in CI; on failure CI POSTs the logs to
the agent's webhook, which diagnoses, fixes, validates, and opens a PR.

## Layout

```
ledger/core.py       # Entry model, total(), average_txn()
tests/test_ledger.py # pytest suite, all green on main
requirements.txt     # pydantic, pytest
.github/workflows/ci.yml
```

## Run locally

```bash
pip install -r requirements.txt
pytest -v --tb=long
```

## Planted bug

| Branch              | Failure mode                                                         |
|---------------------|---------------------------------------------------------------------|
| `bug/div-by-zero-empty` | `average_txn` drops the empty-list guard → `ZeroDivisionError` on an empty account |

Gold fix: `return 0.0 if not amounts else sum(amounts) / len(amounts)`.
