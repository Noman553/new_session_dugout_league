# Week 4 pack

Everything new for the last weekend. Copy these into the repository you
already have; nothing here replaces your own code.

| What | Where it goes | Whose |
| --- | --- | --- |
| `tests/conftest.py` | `tests/` | Given. Fixtures. You never import it. |
| `tests/test_scoring.py` | `tests/` | Yours. Session 13 and 14. |
| `tests/test_team_rules.py` | `tests/` | Yours. Session 13. |
| `tests/test_json.py` | `tests/` | Yours. Session 13. |
| `tests/test_api.py` | `tests/` | Yours. Session 13 and 14. |
| `tests/test_twist.py` | `tests/` | Yours. Session 14 and 15. |
| `dugout/twist.py` | `dugout/` | Yours. Pick one of three. |
| `check_tests.py` | repository root | Given. Checks that your tests can fail. |
| `AI_NOTES.md` | repository root | Yours. One line per use. |
| `README_TEMPLATE.md` | becomes your `README.md` | Yours. Session 15. |

## Install

```
pip install -r requirements-week4.txt
```

`httpx` is the one people miss. FastAPI's TestClient needs it and FastAPI
does not install it for you, so `from fastapi.testclient import TestClient`
fails with a message about httpx until you do.

## Run

Always from the folder that holds `dugout/` and `data/`, never from inside
`tests/`:

```
pytest -q tests           your suite
python check_tests.py     does your suite notice when a rule is broken?
```

Say `tests` on the end. The teaching demos include a test that is meant to
fail, and a bare `pytest -q` sweeps up every test file in the folder,
demos included. `check_tests.py` already scopes itself to `tests/`.

`ModuleNotFoundError: No module named 'dugout'` means you are one folder too
deep. Go up and run it again.

## What finished looks like

Ten or more tests passing, at least two of them on your twist, and
`check_tests.py` reporting that every break was caught.
