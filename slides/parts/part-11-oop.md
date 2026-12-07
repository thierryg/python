# XI. Object-oriented programming

## Everything is an object {.dense}

Python is procedural **and** object-oriented. In Python, **everything is an
object** — not just class instances:

```python
isinstance(42, object)        # True  — ints are objects
isinstance("hi", object)      # True  — strings are objects
isinstance(len, object)       # True  — functions are objects
isinstance(int, object)       # True  — even classes are objects

(42).bit_length()             # 6     — methods on an int literal
type(len)                     # <class 'builtin_function_or_method'>
```

::: tip
An object has an **identity** (`id()`), a **type** (`type()`), and a **value**.
You define new object types with the `class` keyword.
:::

## Defining a class {.dense}

A class has a **header** (name + optional base classes + docstring) and an
indented **body**. By PEP 8, class names use **CapWords**.

```python
class BankAccount:
    """A minimal bank account."""
    currency = "EUR"          # class attribute, shared by all instances
```

::: tip
In Python 3 every class implicitly inherits from `object`, so you write
`class BankAccount:` — the old `class BankAccount(object):` and the legacy
"`C`-prefix" naming convention (`CMaClasse`) are no longer used.
:::

## Instantiation {.dense}

You create an **instance** by calling the class like a function:

```python
acct = BankAccount()          # acct is an instance of BankAccount
type(acct)                    # <class '__main__.BankAccount'>
isinstance(acct, BankAccount) # True

acct.currency                 # 'EUR'  — found on the class
id(acct)                      # a unique identity for this object
dir(acct)                     # list of attributes and methods
```

Each call to `BankAccount()` produces a **distinct** object with its own
identity.

## Class vs. instance attributes {.dense}

A **class attribute** is shared; an **instance attribute** belongs to one object
and shadows the class attribute of the same name.

```python
class Counter:
    total = 0                 # class attribute (shared)

a = Counter()
b = Counter()
a.total                       # 0  — read from the class
a.total = 10                  # creates an INSTANCE attribute on a
Counter.total                 # 0  — class attribute unchanged
b.total                       # 0  — b still sees the class attribute
```

::: warn
Assigning through an instance (`a.total = 10`) never mutates the class
attribute — it creates a new per-instance name. Mutable class attributes
(lists, dicts) shared across instances are a classic bug.
:::

## Namespaces {.dense}

Namespaces are implemented as dictionaries, for modules, classes **and**
instances.

```python
class Point:
    kind = "2D"

p = Point()
p.x = 3
Point.__dict__["kind"]        # '2D'      — the class namespace
p.__dict__                    # {'x': 3}  — the instance namespace
vars(p)                       # {'x': 3}  — same thing
dir(p)                        # every accessible name (class + instance + object)
```

Attribute lookup checks the **instance** first, then its **class**, then the
base classes along the MRO.

## Methods and `self` {.dense}

A **method** is a function defined in the class body. Its first parameter is the
instance it is called on — by convention named `self`.

```python
class Greeter:
    def __init__(self, name: str) -> None:
        self.name = name                 # instance attribute

    def greet(self) -> str:
        return f"Hello, {self.name}!"

g = Greeter("Ada")
g.greet()                                # 'Hello, Ada!'
# g.greet() is sugar for Greeter.greet(g)
```

`self` is passed automatically — you never pass it explicitly at the call site.

## The initializer: `__init__` {.dense}

`__init__` runs right after a new instance is created, to set up its state.
Type-hint the parameters.

```python
class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

r = Rectangle(3.0, 4.0)
r.area()                                  # 12.0
```

::: tip
`__init__` **initializes** an already-created object; the lower-level creator is
`__new__`, which you rarely override.
:::

## Special ("dunder") methods {.dense .tight}

Names wrapped in double underscores let your objects work with built-in syntax
and functions:

| Method | Enables |
|---|---|
| `__init__` | construction: `T(...)` |
| `__repr__` | `repr(obj)`, the debugger / REPL echo |
| `__str__` | `str(obj)`, `print(obj)` |
| `__len__` | `len(obj)` |
| `__eq__` | `obj == other` |
| `__iter__`/`__next__` | `for x in obj` |
| `__call__` | `obj(...)` (callable instances) |
| `__enter__`/`__exit__` | `with obj:` (context manager) |
| `__add__`, `__mul__`, … | operators `+`, `*`, … |

## `__str__` vs. `__repr__` {.dense}

Two ways to turn an object into text, for two audiences:

```python
class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    def __repr__(self) -> str:            # unambiguous, for developers
        return f"Temperature(celsius={self.celsius!r})"

    def __str__(self) -> str:             # readable, for end users
        return f"{self.celsius} °C"

t = Temperature(21.5)
print(t)                                  # 21.5 °C        -> __str__
t                                         # Temperature(celsius=21.5)  -> __repr__
```

::: tip
Always define `__repr__`; define `__str__` only when a friendlier form helps. If
`__str__` is missing, `print` falls back to `__repr__`.
:::

## Operator overloading {.dense}

Overloading gives an operator a meaning that depends on operand type (`+` adds
ints but concatenates strings). Implement the matching dunder:

```python
class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x, self.y = x, y

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

Vector(2.2, 3.3) + Vector(4.5, 5.8)       # Vector(6.7, 9.1)
```

## Inheritance and polymorphism {.dense}

A subclass reuses and specializes a base class. **Polymorphism**: the same
method name does the right thing per type.

```python
class Shape:
    def area(self) -> float:
        raise NotImplementedError

class Square(Shape):
    def __init__(self, side: float) -> None:
        self.side = side
    def area(self) -> float:              # overrides Shape.area
        return self.side ** 2

shapes: list[Shape] = [Square(2), Square(3)]
[s.area() for s in shapes]                # [4, 9]  — one call site, many types
```

## Method resolution order (MRO) {.image}

![](diagrams/py-mro.svg)

## Cooperative inheritance with `super()` {.dense}

Python linearizes multiple inheritance with the **C3** algorithm. `super()`
follows that order, so each class runs **once**:

```python
class D:
    def method(self) -> None: print("D")
class B(D):
    def method(self) -> None: print("B"); super().method()
class C(D):
    def method(self) -> None: print("C"); super().method()
class A(B, C):
    def method(self) -> None: print("A"); super().method()

A().method()        # A B C D   (order = A.__mro__)
A.__mro__           # A, B, C, D, object
```

::: tip
Modern `super()` takes no arguments — the old `super(B, self)` form is obsolete.
:::

## Encapsulation: there is no `private` {.dense}

Python has no `private`/`protected`/`public` keywords — it relies on convention:

```python
class Account:
    def __init__(self) -> None:
        self.owner = "Ada"     # public
        self._balance = 0      # "protected" — convention only, still accessible
        self.__pin = 1234      # "private"   — name-mangled to _Account__pin

a = Account()
a._balance                     # works, but you promise not to touch it
a.__pin                        # AttributeError
a._Account__pin                # 1234 — mangling, not real hiding
```

A **leading underscore** says "internal"; **two** leading underscores trigger
name-mangling (useful to avoid clashes in subclasses), not security.

## Properties {.dense}

`@property` exposes a method as if it were an attribute — the Pythonic
alternative to Java-style `get_x()`/`set_x()`:

```python
class Circle:
    def __init__(self, radius: float) -> None:
        self._radius = radius

    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        if value < 0:
            raise ValueError("radius must be >= 0")
        self._radius = value

c = Circle(1.0)
c.radius = 2.0        # calls the setter (validates)
c.radius              # 2.0 — calls the getter
```

## `@classmethod` and `@staticmethod` {.dense}

```python
class Date:
    def __init__(self, year: int, month: int, day: int) -> None:
        self.year, self.month, self.day = year, month, day

    @classmethod
    def from_iso(cls, text: str) -> "Date":          # alternative constructor
        y, m, d = map(int, text.split("-"))
        return cls(y, m, d)

    @staticmethod
    def is_leap(year: int) -> bool:                  # no self / cls
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

Date.from_iso("2024-02-29")      # Date instance
Date.is_leap(2024)               # True
```

`classmethod` receives the class (`cls`); `staticmethod` receives neither
instance nor class.

## Dataclasses (PEP 557) {.dense}

`@dataclass` generates `__init__`, `__repr__` and `__eq__` from **typed
fields** — the modern way to write data-holding classes:

```python
from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float = 0.0
    tags: list[str] = field(default_factory=list)   # safe mutable default

p = Product("Book", 29.9)
p                                # Product(name='Book', price=29.9, tags=[])
Product("Book", 29.9) == p       # True — value equality for free
```

::: tip
Use `field(default_factory=list)` for mutable defaults, and `@dataclass(frozen=True)`
for an **immutable**, hashable value object. Type annotations are mandatory —
this is where the deck's data-typing theme meets classes.
:::

## Duck typing, ABCs and Protocols {.dense}

Python favors **duck typing**: "if it walks like a duck…" — an object works
wherever its methods fit, regardless of its class.

::: columns
::: column
**Abstract base classes** declare an interface and refuse incomplete subclasses:

```python
from abc import ABC, abstractmethod

class Serializer(ABC):
    @abstractmethod
    def dump(self) -> str: ...
```
:::
::: column
**`typing.Protocol`** (PEP 544) checks shape *structurally*, no inheritance
needed:

```python
from typing import Protocol

class Sized(Protocol):
    def __len__(self) -> int: ...
```
:::
:::

Both let type checkers (mypy, pyright) verify your objects satisfy an interface.
