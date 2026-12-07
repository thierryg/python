# VII. Functions

## Defining a function {.dense}

A function groups statements under a name and runs them on demand.

```python
def square(x: int) -> int:
    """Return the square of x."""
    return x * x

print(square(4))   # 16
```

- The body is **mandatory** and **indented** (4 spaces). If it does nothing yet,
  use `pass`.
- `return` sends a value back; with no `return`, a function returns `None`.
- The first line can be a **docstring** (`"""..."""`) describing the function.

::: tip
Annotations like `x: int` and `-> int` are **type hints** (PEP 484). They
document intent and are checked by tools such as `mypy`/`pyright` — see the
dedicated slide ahead.
:::

## Parameters and arguments {.dense}

Each argument in a call maps, **in order**, to a parameter in the definition.

```python
def my_function(x: int, y: str, z: float) -> None:
    ...

my_function(3, "e", 5.6)        # x=3, y="e", z=5.6  (positional)
```

- Arguments can also be passed **by name** (keyword arguments), in any order:

```python
my_function(3, z=5.6, y="e")    # x=3, y="e", z=5.6
```

- Keyword arguments make calls self-documenting and order-independent.

## Default parameter values {.dense}

A parameter can have a **default**, used when the caller omits it.

```python
def connect(host: str, port: int = 5432, timeout: float = 3.0) -> None:
    ...

connect("db.local")             # port=5432, timeout=3.0
connect("db.local", 6543)       # port=6543
connect("db.local", timeout=10) # pass just the one you want, by name
```

::: warn
**Mutable default gotcha.** A default value is evaluated **once**, at definition
time — a mutable default is shared across every call:

```python
def bad(item, acc=[]):      # BUG: the same list is reused!
    acc.append(item); return acc

bad(1); bad(2)              # -> [1, 2], not [2]
```
:::

## Fixing the mutable default {.dense}

Use `None` as a sentinel and build a fresh object inside the function:

```python
def good(item: int, acc: list[int] | None = None) -> list[int]:
    if acc is None:
        acc = []            # a new list on every call
    acc.append(item)
    return acc

print(good(1))              # [1]
print(good(2))              # [2]
```

::: tip
Rule of thumb: **never** use a mutable object (`[]`, `{}`, `set()`) as a default
parameter value. Default to `None` and create it in the body.
:::

## Variable arguments: *args and **kwargs {.dense}

```python
def total(*args: float) -> float:       # args is a tuple
    result = 0.0
    for x in args:
        result += x
    return result

print(total(5))            # 5
print(total(5, 10, 15))    # 30

def to_dict(**kwargs: int) -> dict[str, int]:   # kwargs is a dict
    return kwargs

print(to_dict(a=5, b=58))  # {'a': 5, 'b': 58}
```

- `*args` collects extra **positional** arguments; `**kwargs` collects extra
  **keyword** arguments.

## Unpacking at the call site {.dense}

The same `*` and `**` **spread** a sequence or mapping into arguments:

```python
def add(a: int, b: int, c: int) -> int:
    return a + b + c

xs = [5, 10, 15]
print(add(*xs))            # 30  — list unpacked into a, b, c

numbers = {"a": 1, "b": 2, "c": 3}
print(add(**numbers))      # 6   — dict unpacked into keyword args
```

::: tip
`*` / `**` mean **"collect"** in a definition and **"spread"** in a call.
:::

## Keyword-only and positional-only parameters {.dense}

Modern Python lets you constrain *how* arguments may be passed.

```python
# Everything after * is KEYWORD-ONLY (PEP 3102)
def make_user(name: str, *, admin: bool = False) -> dict:
    return {"name": name, "admin": admin}

make_user("ada", admin=True)   # OK
# make_user("ada", True)       # TypeError: admin is keyword-only

# Everything before / is POSITIONAL-ONLY (PEP 570)
def dist(x: float, y: float, /) -> float:
    return (x * x + y * y) ** 0.5

dist(3, 4)                     # OK;  dist(x=3, y=4) -> TypeError
```

## Type hints {.dense}

Annotations document the **types** a function expects and returns (PEP 484).

```python
from collections.abc import Callable

def greet(name: str, times: int = 1) -> str:
    return (f"Hi {name}! " * times).strip()

def apply(fn: Callable[[int], int], values: list[int]) -> list[int]:
    return [fn(v) for v in values]

count: dict[str, int] = {}
maybe_name: str | None = None        # "Optional": str or None
```

- Built-in generics: `list[int]`, `dict[str, int]`, `tuple[int, ...]`.
- `X | None` is the modern spelling of `Optional[X]`.

::: warn
Hints are **not enforced at runtime** — Python ignores them. Static checkers
(`mypy`, `pyright`) and editors use them to catch bugs before you run the code.
:::

## lambda and higher-order functions {.dense}

A `lambda` is a small anonymous function (a single expression):

```python
square = lambda x: x * x          # usually: prefer def for clarity
words = ["banana", "fig", "cherry"]

words.sort(key=lambda w: len(w))  # sort by length -> ['fig', 'cherry', 'banana']
print(max(words, key=len))        # 'banana'

nums = [1, 2, 3, 4]
doubled = list(map(lambda n: n * 2, nums))      # [2, 4, 6, 8]
evens   = [n for n in nums if n % 2 == 0]       # prefer a comprehension
```

::: tip
`map`/`filter` work, but a **comprehension** is usually clearer and Pythonic.
:::

## Decorators {.dense}

A decorator wraps a function to add behavior, without changing its body.

```python
import functools, time
from collections.abc import Callable

def timer(fn: Callable) -> Callable:
    @functools.wraps(fn)                  # keep name/docstring of fn
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        print(f"{fn.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

@timer
def slow_add(a: int, b: int) -> int:
    time.sleep(0.1)
    return a + b
```

`@timer` is just `slow_add = timer(slow_add)`.

## Generators {.dense}

A generator produces values **lazily**, one at a time, with `yield`:

```python
def countdown(n: int):
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x)               # 3 2 1

# Generator expression: like a list comprehension, but lazy (no list built)
squares = (i * i for i in range(10))
print(sum(squares))        # 285 — values produced on demand
```

::: tip
Generators are memory-efficient: they never hold the whole sequence at once —
ideal for large or infinite streams.
:::
