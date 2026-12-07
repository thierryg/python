# III. Language basics

## Comments {.dense}

Source code is written for humans first. Comment anything non-trivial; keep the
*why*, not the obvious *what*.

```python
# ------------------------------------------------
# A comment: from the '#' to the end of the line
# ------------------------------------------------
total = 5 * 4          # an inline comment
```

- A comment runs from `#` to the end of the line.
- There is **no block-comment syntax**. Comment each line, or (for API docs) use
  a *docstring* — a string literal just under a `def`/`class`/module (see the
  style section).

::: tip
Editors insert `#` on a selection with one keystroke. A triple-quoted string on
its own is **not** a comment — it is a real string object (and, in the right
place, a docstring).
:::

## Booleans and comparisons {.dense}

Two values: `True` and `False` (capitalized — they are the only values of type
`bool`).

```python
1 > 5            # False
9 <= 15 < 20     # True  -- comparisons can be chained
3 == 3.0         # True  -- equal value across numeric types
"a" != "b"       # True
```

::: columns
::: column
Comparison operators:
`==`, `!=`, `<`, `<=`, `>`, `>=`
:::
::: column
Chaining `9 <= 15 < 20` means
`(9 <= 15) and (15 < 20)` — each operand
is evaluated once.
:::
:::

## Logical operators {.dense}

`and`, `or`, `not` — evaluated with **short-circuit** semantics.

```python
(9 == 9) or (10 > 100)     # True  -- stops at the first True operand
(6 > 9) and (4 == 4)       # False -- stops at the first False operand
not (3 > 2)                # False
```

- `and` / `or` return **one of the operands**, not necessarily a `bool`:
  `0 or "fallback"` → `"fallback"`, `"" or "default"` → `"default"`.
- Falsy values: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `()`, `set()`.

## Integers — arithmetic {.dense}

```python
20 + 3     # 23
20 - 3     # 17
20 * 3     # 60
20 ** 3    # 8000      (power)
20 / 3     # 6.666...  (TRUE division -> always a float)
20 // 3    # 6         (floor division)
20 % 3     # 2         (modulo)
divmod(20, 3)   # (6, 2)
```

::: warn
In **Python 3**, `/` is *true division* and always returns a `float`
(`20 / 3 == 6.666…`). Floor division is the separate `//` operator. (In the old
Python 2, `/` between ints truncated — that is no longer the case.)
:::

## Integers — big numbers and bases {.dense}

Python integers have **arbitrary precision** — limited only by memory, with no
`long` type and no `L` suffix.

```python
2 ** 80          # 1208925819614629174706176   (just works)

0b10110          # 22   binary literal
0o27             # 23   octal literal
0xA              # 10   hex literal
int("10110", 2)  # 22   parse a string in a given base
int("10110", 3)  # 93

bin(22)          # '0b10110'
oct(10)          # '0o12'
hex(10)          # '0xa'
1_000_000        # underscores allowed as digit separators
```

## Floats {.dense}

```python
1.368
5e9              # 5000000000.0   exponential notation
3.59871e-10

22 / 3           # 7.333333333333333
22 // 3          # 7.0  (floor division keeps the float type)

import math
math.cos(math.pi / 4)   # 0.7071067811865476
math.sqrt(2)            # 1.4142135623730951
```

::: warn
Floats are IEEE-754 binary, so `0.1 + 0.2 == 0.30000000000000004`. Compare with
`math.isclose(a, b)`, and use the `decimal` or `fractions` modules when exactness
matters (money, accounting).
:::

## Complex numbers {.dense}

Written in Cartesian form; the imaginary part is suffixed with `j`. Both parts
are floats.

```python
1j
(5 + 3j) + (6 - 8j)     # (11-5j)
(5 + 3j).real           # 5.0
(5 + 3j).imag           # 3.0
abs(3 + 4j)             # 5.0   (magnitude)

import cmath
cmath.sqrt(-1)          # 1j
```

## Variables and naming {.dense}

A variable is a **name bound to an object** (a reference), created on first
assignment.

```python
x = 2            # 'x' now refers to the int object 2
x = "hello"      # names are dynamically typed: 'x' now refers to a str
```

::: columns
::: column
**Rules**
- start with a letter or `_`
- then letters, digits, `_`
- case-sensitive (`age` ≠ `Age`)
- cannot be a reserved word
:::
::: column
**Convention (PEP 8)**
- `snake_case` for variables/functions
- `UPPER_CASE` for constants
- `CapWords` for classes
:::
:::

```python
import keyword
keyword.kwlist   # ['False', 'None', 'True', 'and', 'as', 'assert', ...]
```

## Assignment forms {.dense}

```python
x = 2            # basic binding
x += 2           # augmented: same as x = x + 2  (also -= *= /= //= **= %=)
x = y = 5        # chained: both names bind to 5
x, y = 3.5, 8.7  # tuple unpacking by position
x, y = [3.5, 8.7]  # works from any iterable
x, y = y, x      # swap — no temporary needed
first, *rest = [1, 2, 3, 4]   # first=1, rest=[2, 3, 4]  (extended unpacking)
```

::: tip
**Walrus operator `:=`** (assignment expression, PEP 572) binds *and* returns a
value inside an expression:
`while (line := f.readline()): process(line)`.
:::

## Input and output {.dense}

```python
name = input("Your name: ")        # input() ALWAYS returns a str
age  = int(input("Your age: "))    # convert explicitly
temp = float(input("Temp: "))

x, y = 5, 3
print(x)                     # 5
print("sum:", x + y)         # sum: 8   (default separator is a space)
print("a", "b", sep="-", end="!\n")   # a-b!
```

::: warn
There is **no** `raw_input` in Python 3, and `input()` does **not** evaluate its
input — it returns text. Always convert: `int(...)`, `float(...)`. `print` is a
**function**, so `print "x"` is a syntax error; write `print("x")`.
:::

## String formatting — f-strings {.dense}

**f-strings** (PEP 498) are the modern, preferred way to format. Prefix with `f`
and put expressions in `{}`.

```python
x, name = 25, "Bruno"
f"{name} is {x} years old"       # 'Bruno is 25 years old'
f"{x} in hex: {x:#x}"            # '25 in hex: 0x19'

import math
f"{math.pi:.2f}"                 # '3.14'    (2 decimals)
f"{math.pi:10.4e}"               # '3.1416e+00' right-aligned in 10 cols
f"{42:>7}"                       # '     42'  (align right, width 7)
f"{42:07d}"                      # '0000042'  (zero-padded)
f"{x = }"                        # 'x = 25'   (self-documenting, debug)
```

## String formatting — the three styles {.tight}

| Style | Example | Use |
|---|---|---|
| **f-string** (PEP 498) | `f"{x:.2f}"` | **default — prefer this** |
| `str.format()` | `"{:.2f}".format(x)` | when the template is built dynamically |
| `%` operator (legacy) | `"%.2f" % x` | old code; avoid in new code |

Common format-spec conversions reused by all three: `d` integer, `b/o/x` binary/
octal/hex, `f` fixed float, `e` exponential, `g` "general" float, `s` string,
`%` percent. Width/precision: `"{:7.2f}"` → 7 columns, 2 decimals.

::: tip
f-strings are evaluated at runtime and are the fastest of the three; they also
support `=` for debugging (`f"{value=}"`) and nested format specs (`f"{v:{width}}"`).
:::
