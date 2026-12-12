# Testing, API, and Twist Implementation

This week, you will extend your existing **Dugout Fantasy Cricket League** project by adding automated tests, API testing, and one custom feature (Twist).

**Important:** These files are additions to your existing repository. Do not replace or delete your existing project code.

## 1. Files to Add

Copy the following files into your existing repository:

| File                       | Destination     | Responsibility                                                      |
| -------------------------- | --------------- | ------------------------------------------------------------------- |
| `tests/conftest.py`        | `tests/`        | Provided fixtures. Do not import it manually.                       |
| `tests/test_scoring.py`    | `tests/`        | Write scoring tests (Sessions 13–14).                               |
| `tests/test_team_rules.py` | `tests/`        | Write team-rule tests (Session 13).                                 |
| `tests/test_json.py`       | `tests/`        | Write JSON-related tests (Session 13).                              |
| `tests/test_api.py`        | `tests/`        | Write API tests (Sessions 13–14).                                   |
| `tests/test_twist.py`      | `tests/`        | Write tests for your twist feature (Sessions 14–15).                |
| `dugout/twist.py`          | `dugout/`       | Implement ONE of the three available twist options.                 |
| `check_tests.py`           | Repository root | Provided script that checks whether your tests detect broken rules. |
| `AI_NOTES.md`              | Repository root | Record your AI usage, with one line for each use.                   |
| `README_TEMPLATE.md`       | Repository root | Complete it and save it as `README.md` (Session 15).                |

### Understanding File Ownership

- **Given files:** `conftest.py` and `check_tests.py` are provided. Use them as supplied.
- **Your testing work:** You must write the tests in the five `test_*.py` files.
- **Your implementation:** You must choose and implement one twist in `dugout/twist.py`.
- **Your documentation:** Maintain `AI_NOTES.md` and complete your final `README.md`.

## 2. Install Dependencies

Open your terminal in the project root directory and run:

```bash
pip install -r requirements-week4.txt
```

**Important: Don't miss `httpx`.**

FastAPI's `TestClient` requires `httpx`, but FastAPI does not automatically install it.

Without `httpx`, importing TestClient may produce an error.

You can also install it separately if needed:

```bash
pip install httpx
```

## 3. Run Your Tests

Always run commands from your **project root directory**.

Your project root is the folder containing:

- `dugout/`
- `tests/`
- `data/`
- `check_tests.py`

### Command 1: Run your test suite

```bash
pytest -q tests
```

This runs only the tests inside your `tests/` directory.

### Command 2: Check whether your tests detect broken rules

```bash
python check_tests.py
```

This script intentionally introduces rule-breaking scenarios to verify that your tests can detect problems.

**Why does this matter?**

A test passing does not necessarily mean your test is good. Your test should also fail when the functionality it checks is broken.

### Important: Avoid running all tests

Do not use:

```bash
pytest -q
```

The teaching demonstrations include tests that are intentionally designed to fail. Running pytest without specifying `tests` may also collect those demonstration files.

Instead, always use:

```bash
pytest -q tests
```

## 4. Common Errors and Solutions

### Error 1: ModuleNotFoundError: No module named 'dugout'

**Reason:** You are probably running the command from inside the `tests/` directory instead of the project root.

**Solution:** Navigate back to the project root:

```bash
cd ..
```

Then run:

```bash
pytest -q tests
```

### Error 2: TestClient import error involving httpx

**Reason:** The `httpx` dependency is missing.

**Solution:**

```bash
pip install httpx
```

## 5. Final Completion Requirements

Your Week 4 work is considered complete when you achieve all of the following:

- [ ] At least 10 tests successfully pass.
- [ ] At least 2 tests cover your chosen twist feature.
- [ ] `pytest -q tests` runs successfully.
- [ ] `python check_tests.py` confirms that every intentional break was detected.
- [ ] Your `AI_NOTES.md` contains one line for each AI use.
- [ ] Your completed `README.md` documents the project.

## 6. Recommended Project Structure

Your repository should look approximately like this:

```text
Dugout-League/
│
├── dugout/
│   ├── __init__.py
│   ├── models.py
│   ├── rules.py
│   ├── loader.py
│   ├── main.py
│   └── twist.py
│
├── tests/
│   ├── conftest.py
│   ├── test_scoring.py
│   ├── test_team_rules.py
│   ├── test_json.py
│   ├── test_api.py
│   └── test_twist.py
│
├── data/
│   ├── players.csv
│   ├── sample_teams.csv
│   └── my_team.csv
│
├── check_tests.py
├── AI_NOTES.md
├── README.md
├── requirements-week4.txt
└── .gitignore
```

*Note: Keep all your existing files and folders. This is the expected structure with the new Week 4 additions.*

---

**Final reminder:** Your goal is not just to write tests that pass. Your goal is to write reliable tests that can detect problems when someone accidentally breaks your project's functionality.
