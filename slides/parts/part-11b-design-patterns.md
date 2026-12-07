# XII. Design patterns

## What design patterns are {.dense}

Design patterns are **named, reusable solutions** to recurring design problems —
a shared vocabulary from the "Gang of Four" (Gamma, Helm, Johnson, Vlissides,
1994). They fall into three families:

::: columns
::: column
- **Creational** — how objects are made
  (Singleton, Factory, Builder, Prototype)
- **Structural** — how objects are composed
  (Adapter, Decorator, Facade, Proxy)
:::
::: column
- **Behavioral** — how objects interact
  (Strategy, Observer, Iterator, State, Command)
:::
:::

::: tip
Most GoF patterns were written for languages without first-class functions.
In Python, **functions are objects**, duck typing removes interface boilerplate,
modules are singletons, and generators are iterators — so many patterns shrink to
a few lines or vanish entirely. Reach for the language feature first.
:::

## Creational — Singleton {.code}

A **module** is already a singleton: it is imported once and cached in
`sys.modules`. When you truly need one object, that is usually enough.

```python
# config.py  — import it anywhere; the same object is returned every time
settings: dict[str, str] = {"env": "prod"}
```

If you insist on a class with a single instance, override `__new__`:

```python
class Logger:
    _instance: "Logger | None" = None

    def __new__(cls) -> "Logger":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

assert Logger() is Logger()   # same object
```

::: warn
Singletons are global mutable state — hard to test and to reason about. Prefer a
module-level value or **dependency injection** (pass the object in).
:::

## Creational — Factory {.code}

Centralize construction behind a function, and pick the class from data — a
**registry dict** instead of a long `if/elif`.

```python
from typing import Protocol

class Shape(Protocol):
    def area(self) -> float: ...

class Circle:
    def __init__(self, r: float) -> None: self.r = r
    def area(self) -> float: return 3.14159 * self.r ** 2

class Square:
    def __init__(self, s: float) -> None: self.s = s
    def area(self) -> float: return self.s ** 2

_REGISTRY: dict[str, type[Shape]] = {"circle": Circle, "square": Square}

def create(kind: str, *args: float) -> Shape:
    return _REGISTRY[kind](*args)      # Circle / Square, chosen at runtime
```

## Creational — Builder {.code}

Assemble a complex object step by step. A **fluent** builder returns `self` so
calls chain:

```python
from dataclasses import dataclass, field

@dataclass
class Query:
    table: str = ""
    filters: list[str] = field(default_factory=list)

class QueryBuilder:
    def __init__(self) -> None: self._q = Query()
    def table(self, name: str) -> "QueryBuilder": self._q.table = name; return self
    def where(self, cond: str) -> "QueryBuilder": self._q.filters.append(cond); return self
    def build(self) -> Query: return self._q

q = QueryBuilder().table("users").where("age > 18").build()
```

::: tip
In Python, a `@dataclass` with **keyword arguments and defaults** often replaces
the Builder outright: `Query(table="users", filters=["age > 18"])`.
:::

## Structural — Adapter {.code}

Make an incompatible interface fit the one your code expects. Duck typing keeps
the adapter thin — no shared base class required.

```python
class FahrenheitSensor:
    def read_f(self) -> float: return 98.6

class CelsiusAdapter:
    """Adapts a Fahrenheit sensor to a .read_c() interface."""
    def __init__(self, sensor: FahrenheitSensor) -> None:
        self._sensor = sensor

    def read_c(self) -> float:
        return (self._sensor.read_f() - 32) * 5 / 9

print(f"{CelsiusAdapter(FahrenheitSensor()).read_c():.1f}")   # 37.0
```

## Structural — Decorator (pattern vs syntax) {.code}

Wrap an object/function to add behavior without changing it. Python's `@`
**decorator syntax** is the same idea applied to functions.

```python
import functools, time
from typing import Callable

def timed(fn: Callable[..., int]) -> Callable[..., int]:
    @functools.wraps(fn)
    def wrapper(*args: int, **kwargs: int) -> int:
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        print(f"{fn.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

@timed                      # <- decorator syntax
def work(n: int) -> int:
    return sum(range(n))
```

## Structural — Facade {.code}

Offer one simple entry point over a messy set of subsystems.

```python
class _Cpu:
    def freeze(self) -> None: ...
class _Memory:
    def load(self, addr: int) -> None: ...
class _Disk:
    def read(self, sector: int) -> bytes: return b""

class Computer:
    """Facade: hides the start-up dance behind one method."""
    def __init__(self) -> None:
        self._cpu, self._mem, self._disk = _Cpu(), _Memory(), _Disk()

    def start(self) -> None:
        self._cpu.freeze()
        self._mem.load(0)
        self._disk.read(0)

Computer().start()
```

## Structural — Proxy {.code}

Stand in for another object to add laziness, caching, or access control.
`__getattr__` forwards everything you do not override.

```python
from typing import Any

class LazyImage:
    def __init__(self, path: str) -> None:
        self._path = path
        self._real: "Image | None" = None

    def __getattr__(self, name: str) -> Any:
        if self._real is None:
            self._real = Image(self._path)   # load on first real use
        return getattr(self._real, name)
```

## Behavioral — Strategy {.code}

Swap an algorithm at run time. In Python the strategy is just a **function** —
no class hierarchy needed.

```python
from typing import Callable

Discount = Callable[[float], float]

def no_discount(total: float) -> float:   return total
def black_friday(total: float) -> float:  return total * 0.5

def checkout(total: float, strategy: Discount = no_discount) -> float:
    return strategy(total)

print(checkout(100, black_friday))   # 50.0
```

::: tip
The class-based form (a `Strategy` base with `execute()`) still works, but passing
a function is lighter and more idiomatic.
:::

## Behavioral — Observer {.code}

Let interested parties subscribe to events; the subject notifies them via
callbacks.

```python
from typing import Callable

class Button:
    def __init__(self) -> None:
        self._subscribers: list[Callable[[], None]] = []

    def subscribe(self, fn: Callable[[], None]) -> None:
        self._subscribers.append(fn)

    def click(self) -> None:
        for fn in self._subscribers:
            fn()                      # notify every observer

b = Button()
b.subscribe(lambda: print("saved!"))
b.click()                             # -> saved!
```

## Behavioral — Iterator {.code}

Python has the Iterator pattern **built in**: implement `__iter__`/`__next__`, or
just write a generator with `yield`.

```python
from typing import Iterator

class Countdown:
    def __init__(self, n: int) -> None: self.n = n
    def __iter__(self) -> Iterator[int]:
        while self.n > 0:
            yield self.n             # generator = iterator, for free
            self.n -= 1

print(list(Countdown(3)))            # [3, 2, 1]

def countdown(n: int) -> Iterator[int]:
    yield from range(n, 0, -1)       # even shorter
```

## Behavioral — Command & State {.code}

**Command** = package a request as an object; in Python, a **callable** is already
one. **State** = change behavior by swapping the object's strategy/state.

```python
from typing import Callable

# Command: a queue of callables (undo stack, task queue, ...)
history: list[Callable[[], None]] = []
def do(cmd: Callable[[], None]) -> None:
    cmd(); history.append(cmd)

do(lambda: print("turn light on"))

# State: swap the handler that reacts to input
class Door:
    def __init__(self) -> None: self.state = "closed"
    def push(self) -> None:
        self.state = "open" if self.state == "closed" else "closed"
```

## Patterns → Python features {.tight}

| GoF pattern | Idiomatic Python |
|---|---|
| Singleton | a **module** (imported once); rarely `__new__`/metaclass |
| Factory | a **registry `dict`** `name → class`; `__init_subclass__` to auto-register |
| Builder | `@dataclass` + keyword args / defaults |
| Adapter | a thin wrapper class (duck typing — no base class) |
| Decorator | the **`@decorator`** syntax; `functools.wraps` |
| Facade | a plain function or small class over subsystems |
| Proxy | `__getattr__` forwarding; `functools.cached_property` |
| Strategy | pass a **function** (first-class) |
| Observer | a list of **callbacks** |
| Iterator | **generators** (`yield`) / `__iter__` |
| Command | any **callable**; `functools.partial` |

::: tip
Patterns are a vocabulary, not a goal. Favor the simplest code that reads well;
let **SOLID** principles and Python's features guide you before you reach for a
named pattern.
:::
