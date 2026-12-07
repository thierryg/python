# XVII. Documentation and testing

## Why document? {.dense}

Code is read far more often than it is written. Documentation records the
**intent** that the code itself cannot express: *why* a function exists, what it
guarantees, and how to use it correctly.

::: columns
::: column
**Three layers**

- **Docstrings** — API reference, attached to the objects themselves
- **Narrative docs** — tutorials, how-tos, design notes (Sphinx / MkDocs)
- **Comments** — local *why*, not *what*
:::
::: column
**Keep docs honest**

- Put types in the **signature** (hints), meaning in the **docstring**
- Make examples **runnable** (`doctest`)
- Generate the reference **from the source**, so it never drifts
:::
:::

::: tip
A docstring is the single source of truth: `help()`, IDEs, and doc generators
all read it. Write it once, use it everywhere.
:::

## Docstrings (PEP 257) {.dense}

A **docstring** is a string literal as the first statement of a module, class,
function, or method. It is stored as that object's `__doc__` and shown by
`help()`.

```python
def area(radius: float) -> float:
    """Return the area of a circle of the given radius."""
    return 3.14159 * radius**2

print(area.__doc__)   # Return the area of a circle of the given radius.
help(area)            # signature + docstring in the pager
```

::: tip
PEP 257 conventions: use triple double-quotes `"""..."""`; first line a short
imperative summary; a blank line before any elaboration; closing quotes on their
own line for multi-line docstrings.
:::

## Docstring styles {.tight}

Three styles dominate; pick one and stay consistent (your doc generator parses it).

| Style | Looks like | Parsed by |
|---|---|---|
| **reStructuredText** / Sphinx | `:param x:` / `:returns:` | Sphinx (native) |
| **Google** | `Args:` / `Returns:` / `Raises:` sections | Sphinx + Napoleon, mkdocstrings |
| **NumPy** | `Parameters` / `Returns` under underlined headers | Sphinx + Napoleon, mkdocstrings |

::: tip
Google style is the most readable in plain source; NumPy style suits
science-heavy APIs with many parameters. Both need the **Napoleon** extension
under Sphinx.
:::

## A function documented (Google style) {.code}

```python
def withdraw(balance: float, amount: float) -> float:
    """Debit an account and return the new balance.

    Args:
        balance: Current balance, in euros.
        amount: Amount to withdraw; must be positive.

    Returns:
        The balance after the withdrawal.

    Raises:
        ValueError: If ``amount`` is negative or exceeds ``balance``.
    """
    if amount < 0 or amount > balance:
        raise ValueError("invalid withdrawal amount")
    return balance - amount
```

## Type hints *are* documentation {.dense}

Modern Python splits the job in two:

::: columns
::: column
**The signature carries the types**

```python
def send(
    to: list[str],
    subject: str,
    retries: int = 3,
) -> bool:
    ...
```
:::
::: column
**The docstring carries the meaning**

- What each argument *means*, not its type
- Pre-/post-conditions, side effects
- What is raised, and when
- A usage example
:::
:::

::: tip
Don't repeat the type in the docstring (`to (list[str]): ...`) — it duplicates
the signature and rots. Let hints and docstrings each do what they do best.
:::

## Sphinx — the classic doc generator {.dense}

**Sphinx** turns docstrings + reStructuredText pages into HTML, PDF (LaTeX), and
more. It is the engine behind the official Python docs.

```sh
pip install sphinx
sphinx-quickstart docs           # scaffold docs/ (conf.py, index.rst)
# enable autodoc + napoleon in conf.py:
#   extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon"]
sphinx-build -b html docs docs/_build/html
```

- **autodoc** pulls docstrings straight from the imported modules
- **napoleon** lets autodoc read Google/NumPy styles
- Host for free on **Read the Docs**, which rebuilds on every push

## MkDocs + mkdocstrings — the Markdown alternative {.dense}

If you'd rather write **Markdown** than reStructuredText, use **MkDocs** with the
**mkdocstrings** plugin to pull in API docs.

```sh
pip install mkdocs-material mkdocstrings[python]
mkdocs new .                     # creates mkdocs.yml + docs/
mkdocs serve                     # live preview on http://127.0.0.1:8000
mkdocs build                     # static site -> site/
```

::: columns
::: column
**Pick MkDocs when**

- You want Markdown + a fast, pretty site (Material theme)
- Docs are mostly guides/tutorials
:::
::: column
**Pick Sphinx when**

- You need PDF output, cross-references, i18n
- Large API, heavy autodoc, scientific ecosystem
:::
:::

## doctest — examples that must stay true {.dense}

`doctest` runs the `>>>` examples embedded in docstrings and checks their output,
so your documentation can never silently go stale.

```python
def double(n: int) -> int:
    """Return twice n.

    >>> double(21)
    42
    >>> double(-5)
    -10
    """
    return 2 * n
```

```sh
python -m doctest -v mymodule.py     # run the embedded examples
```

::: tip
Great for small, pure functions and for README snippets. For anything stateful,
reach for pytest instead.
:::

## Why test? {.dense}

Tests are **executable specifications**. They let you change code without fear,
document expected behavior, and catch regressions before your users do.

::: columns
::: column
**The testing pyramid**

- **Unit** — one function/class, fast, many (the base)
- **Integration** — components together, fewer
- **End-to-end** — the whole system, slow, few
:::
::: column
**TDD in one line**

Write a failing test → make it pass → refactor.

The suite is your safety net: green means *still works*.
:::
:::

::: warn
A test suite that is slow or flaky gets ignored. Keep unit tests fast,
deterministic, and independent of each other.
:::

## pytest basics {.code}

`pytest` is the de-facto standard: plain functions named `test_*`, ordinary
`assert`, rich failure output. No boilerplate classes required.

```python
# mymath.py
def add(a: int, b: int) -> int:
    return a + b

# test_mymath.py
from mymath import add

def test_add_positive() -> None:
    assert add(2, 3) == 5

def test_add_negative() -> None:
    assert add(-1, -1) == -2
```

```sh
pytest -q            # discover test_*.py / *_test.py, run quietly
```

## Fixtures — setup, teardown, injection {.dense}

A **fixture** builds a resource and injects it into any test that names it as a
parameter. Code after `yield` runs as teardown.

```python
import pytest

@pytest.fixture
def db() -> dict[str, int]:
    conn = {"alice": 100}        # setup
    yield conn                   # hand it to the test
    conn.clear()                 # teardown

def test_balance(db: dict[str, int]) -> None:
    assert db["alice"] == 100
```

::: tip
pytest ships fixtures like `tmp_path` (a fresh `Path` to a temp dir) and
`capsys` (captured stdout/stderr). `scope="module"` / `"session"` share a
fixture across tests.
:::

## Parametrization — one test, many cases {.code}

Run the same test body over a table of inputs instead of copy-pasting.

```python
import pytest

@pytest.mark.parametrize(
    "value, expected",
    [
        (0, True),
        (2, True),
        (3, False),
        (-4, True),
    ],
)
def test_is_even(value: int, expected: bool) -> None:
    assert (value % 2 == 0) is expected
```

Each row is reported as its own test, so a failure names the exact case.

## Testing exceptions and floats {.dense}

```python
import pytest

def withdraw(balance: float, amount: float) -> float:
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount

def test_overdraw_raises() -> None:
    with pytest.raises(ValueError, match="insufficient"):
        withdraw(50.0, 80.0)

def test_float_result() -> None:
    assert withdraw(0.3, 0.1) == pytest.approx(0.2)
```

::: tip
Use `pytest.approx` for floating-point comparisons — `0.3 - 0.1 != 0.2` exactly.
`match=` asserts on the exception message (a regex).
:::

## Mocking — isolate from the outside world {.dense}

Replace slow or non-deterministic dependencies (network, clock, filesystem) with
controllable stand-ins, so a unit test stays a *unit* test.

```python
from unittest.mock import patch
import mymodule                      # defines fetch() -> dict

def test_fetch_parses(monkeypatch) -> None:
    # monkeypatch: replace an attribute for this test only
    monkeypatch.setattr(mymodule, "now", lambda: 1700000000)

    # patch: swap a callable with a Mock returning canned data
    with patch("mymodule.http_get", return_value='{"ok": true}'):
        assert mymodule.fetch()["ok"] is True
```

::: warn
Mock at the boundary you own, and no deeper — over-mocking tests the mocks, not
the code. Prefer real objects (e.g. `tmp_path`) when they are fast.
:::

## Coverage, multi-version, and CI {.dense}

::: columns
::: column
**Measure coverage**

```sh
pip install pytest-cov
pytest --cov=mypkg --cov-report=term-missing
```

**Across versions**

```sh
# tox.ini / noxfile.py drive
# pytest under 3.10..3.13
tox          # or: nox
```
:::
::: column
**In CI (GitHub Actions)**

```yaml
- uses: actions/setup-python@v5
  with: {python-version: "3.12"}
- run: pip install -e .[test]
- run: pytest --cov=mypkg
```
:::
:::

::: warn
Coverage shows which lines *ran*, not whether they were *checked*. 100% coverage
with weak assertions still proves little — aim for meaningful tests first.
:::

## Alternatives in the standard library {.dense}

::: columns
::: column
**`unittest`** — xUnit style, no install

```python
import unittest

class TestAdd(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(2 + 3, 5)

if __name__ == "__main__":
    unittest.main()
```
:::
::: column
**`doctest`** — examples in docstrings

```sh
python -m doctest -v mymod.py
```

**Rule of thumb**

- `pytest` for the real suite
- `doctest` to keep docs honest
- `unittest` when you can't add deps
:::
:::
