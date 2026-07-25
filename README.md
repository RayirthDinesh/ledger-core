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

| Branch              | Difficulty | Failure mode                                                         |
|---------------------|------------|---------------------------------------------------------------------|
| `bug/div-by-zero-empty` | Medium–Hard (3/3) | `average_txn` drops the empty-list guard → `ZeroDivisionError` on an empty account |

Gold fix: `return 0.0 if not amounts else sum(amounts) / len(amounts)`.

**Source:** hand-authored for the SRE agent's test suite — not taken from a public
bug dataset. It reproduces a classic archetype: a **missing edge-case guard**
(division by zero on empty input). Approach inspired by fault-injection benchmarks
such as [BugsInPy](https://github.com/soarsmu/BugsInPy), on modern deps (py3.11)
for reliable reproduction. Ranked **hardest** of the three: it crashes (clear
signal) but the fix requires reasoning about the empty-input *edge case* and
choosing the right default (`0.0`), not just correcting a typo.
