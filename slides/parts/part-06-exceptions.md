# VI. Exception handling

## Why exceptions? EAFP, not LBYL {.dense}

An exception is an error raised by Python at run time that interrupts the normal
flow. Instead of checking every precondition first (**LBYL** — "look before you
leap"), Python favors **EAFP** — "easier to ask forgiveness than permission":
try the operation, handle the failure if it happens.

::: columns
::: column
### LBYL (less Pythonic)
```python
if "key" in config and config["key"]:
    use(config["key"])
```
:::
::: column
### EAFP (idiomatic)
```python
try:
    use(config["key"])
except KeyError:
    use_default()
```
:::
:::

## `try` / `except` / `else` / `finally` {.image}

![](diagrams/py-exception.svg)

## The four clauses in code {.code}

```python
try:
    f = open("data.txt")          # might raise OSError
    value = int(f.readline())     # might raise ValueError
except FileNotFoundError:
    print("no such file")
except ValueError as err:
    print(f"bad contents: {err}")
else:
    print(f"read {value}")        # runs only if no exception
finally:
    print("cleanup — always runs")
```

- `except` handles a failure · `else` runs when none occurred ·
  `finally` always runs (cleanup).

## Catching the right exception {.dense}

Catch **specific** exceptions, most specific first. A bare `except:` hides bugs.

```python
try:
    risky()
except (ValueError, TypeError) as e:   # several in one clause
    log(e)
```

The hierarchy (excerpt): everything derives from `BaseException`; you normally
catch subclasses of **`Exception`**.

```text
BaseException
 ├── SystemExit, KeyboardInterrupt      (don't swallow these)
 └── Exception
      ├── ArithmeticError → ZeroDivisionError
      ├── LookupError → KeyError, IndexError
      ├── OSError → FileNotFoundError, PermissionError
      └── ValueError, TypeError, ...
```

::: warn
`except Exception:` is broad but acceptable at a boundary; bare `except:` also
catches `KeyboardInterrupt`/`SystemExit` and is almost always wrong.
:::

## `raise` — signaling an error {.code}

Modern syntax calls the exception class like a function (Python 2's
`raise ValueError, "msg"` is gone).

```python
def check(x: float) -> None:
    if not 0.0 <= x <= 1.0:
        raise ValueError(f"x={x} is not in [0, 1]")
```

```python
try:
    check(2.0)
except ValueError:
    raise                 # bare raise: re-raise the current exception
```

```python
try:
    int("oops")
except ValueError as err:
    raise RuntimeError("parsing failed") from err   # chaining
```

## Custom exceptions {.code}

Define your own by subclassing `Exception` — this gives callers a precise type
to catch.

```python
class ConfigError(Exception):
    """Raised when configuration is invalid."""


class MissingKeyError(ConfigError):
    def __init__(self, key: str) -> None:
        super().__init__(f"missing config key: {key!r}")
        self.key = key


try:
    raise MissingKeyError("timeout")
except ConfigError as e:          # base class catches the subclass
    print(e)                      # missing config key: 'timeout'
```

## Context managers — `with` {.code}

`with` guarantees cleanup even if an exception fires — it replaces the manual
`try` / `finally` around a resource.

```python
# old style (source, 2012):            # modern, idiomatic:
f = open("data.txt")                    with open("data.txt") as f:
try:                                         process(f)
    process(f)                          # file is closed automatically,
finally:                                # even on error
    f.close()
```

Several resources at once:

```python
with open("in.txt") as src, open("out.txt", "w") as dst:
    dst.write(src.read())
```

## Writing your own context manager {.code}

Two ways: a class with `__enter__` / `__exit__`, or the
`contextlib.contextmanager` decorator.

```python
from contextlib import contextmanager
import time

@contextmanager
def timer(label: str):
    start = time.perf_counter()
    try:
        yield                      # the "with" body runs here
    finally:
        dt = time.perf_counter() - start
        print(f"{label}: {dt:.3f}s")

with timer("load"):
    data = expensive_load()
```
