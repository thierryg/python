# XVI. Style, typing and tooling

## PEP 8 — the style guide {.dense}

**PEP 8** is the community style guide. Readable code is the goal; consistency
inside a project matters more than any single rule.

::: columns
::: column
### Layout
- **4 spaces** per indent level — never tabs (and never mix the two)
- Limit lines to **79 columns** (many teams use **88**, the Black default)
- Blank lines to separate functions and logical blocks
- Break long lines inside `()`/`[]`/`{}`, not with backslashes
:::
::: column
### Naming
- `snake_case` for functions, methods, variables
- `CapWords` for classes
- `UPPER_CASE` for constants
- `_protected`, `__private` (name-mangled) by convention
:::
:::

::: warn
Forget the old habit of prefixing class names with `C` (`CMyClass`). Modern Python
uses plain **CapWords**: `class MyClass:` — and `object` as a base is implicit.
:::

## Auto-format and lint {.dense}

Do not argue about whitespace — let tools enforce it. The modern stack:

```sh
pip install ruff          # linter + formatter, extremely fast
ruff format .             # format the code (Black-compatible)
ruff check . --fix        # lint and auto-fix what it safely can

# the classic combo still works:
pip install black isort flake8
black . && isort . && flake8
```

::: tip
Wire these into **pre-commit** (`pip install pre-commit`) so every commit is
formatted and linted automatically — no style nits in code review.
:::

## Type hints — annotate your data {.dense}

Python stays dynamically typed at run time, but **type hints** (PEP 484) let you
declare the shape of your data. They power editor completion, refactoring and bug
detection — without changing behavior.

```python
from collections.abc import Iterable


def total(prices: list[float], *, tax: float = 0.0) -> float:
    return sum(prices) * (1 + tax)


def first(items: Iterable[str]) -> str | None:
    for item in items:
        return item
    return None
```

- Built-in generics: `list[int]`, `dict[str, float]`, `tuple[int, ...]`
- `X | None` is the modern `Optional[X]`; `X | Y` is a union
- Hints are **not enforced at run time** — they are checked statically

## Type hints — static checking {.dense}

A type checker reads the hints and flags mismatches before you run the code:

```sh
pip install mypy          # or: pip install pyright
mypy my_package/          # reports type errors statically
```

::: columns
::: column
### Why bother
- Editors give precise completion (Pylance, PyCharm)
- Refactors are safer — the checker catches broken call sites
- Hints double as **always-accurate documentation**
:::
::: column
### Practical notes
- Adopt **gradually** — annotate the tricky interfaces first
- `from __future__ import annotations` defers evaluation (cheaper, forward refs)
- Ship typed libraries with a `py.typed` marker (**PEP 561**)
:::
:::

## Docstrings — PEP 257 {.code}

Every module, public function, class and method should carry a **docstring**. It
is reachable at run time via `help(obj)` and `obj.__doc__`.

```python
def clamp(value: float, low: float, high: float) -> float:
    """Return value limited to the [low, high] range.

    Args:
        value: The number to constrain.
        low: Lower bound (inclusive).
        high: Upper bound (inclusive).

    Returns:
        low if value < low, high if value > high, else value.
    """
    return max(low, min(value, high))
```

::: tip
Use the **Google**, **NumPy** or **Sphinx** docstring style (the old `epydoc`
`@param` tags are obsolete). **Sphinx** then generates HTML/PDF docs from them.
:::

## Testing your code {.code}

`pytest` is the de-facto test runner: plain functions, plain `assert`.

```python
# test_clamp.py  —  run with:  pytest
from mymodule import clamp


def test_clamp_inside_range() -> None:
    assert clamp(5, 0, 10) == 5


def test_clamp_above_range() -> None:
    assert clamp(42, 0, 10) == 10
```

- `unittest` (stdlib, class-based) and `doctest` (tests embedded in docstrings)
  are alternatives.
- Measure what the tests exercise with **coverage.py** (`pytest --cov`).

## The Zen of Python — PEP 20 {.dense}

Python's design philosophy, printed by `import this`:

```python
>>> import this
```

::: tip
19 aphorisms (Tim Peters) that explain *why* idiomatic Python looks the way it
does. The next slide lists them in full.
:::

## The Zen of Python, in full {.xdense}

::: columns
::: column
- Beautiful is better than ugly.
- Explicit is better than implicit.
- Simple is better than complex.
- Complex is better than complicated.
- Flat is better than nested.
- Sparse is better than dense.
- Readability counts.
- Special cases aren't special enough to break the rules.
- Although practicality beats purity.
- Errors should never pass silently.
:::
::: column
- Unless explicitly silenced.
- In the face of ambiguity, refuse the temptation to guess.
- There should be one — and preferably only one — obvious way to do it.
- Although that way may not be obvious at first unless you're Dutch.
- Now is better than never.
- Although never is often better than *right* now.
- If the implementation is hard to explain, it's a bad idea.
- If the implementation is easy to explain, it may be a good idea.
- Namespaces are one honking great idea — let's do more of those!
:::
:::
