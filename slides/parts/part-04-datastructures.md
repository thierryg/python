# IV. Data structures

## Sequences: an overview {.dense}

A **sequence** is an ordered container whose elements are indexed by an integer,
starting at `0`. Python ships several built-in sequence types:

::: columns
::: column
- **`str`** — text, immutable, Unicode
- **`bytes`** — raw 8-bit data, immutable
- **`list`** — mutable, heterogeneous
:::
::: column
- **`tuple`** — immutable, heterogeneous
- **`range`** — lazy arithmetic progression
:::
:::

All of them support indexing `s[i]`, slicing `s[i:j]`, `len(s)`, iteration with
`for`, membership `x in s`, concatenation `+` and repetition `*`.

::: tip
Dictionaries and sets are **collections** too, but they are *not* sequences:
they are not indexed by position (a `dict` is keyed; a `set` is unordered).
:::

## Strings — notations {.dense}

```python
c1 = "a string with an 'apostrophe'"
c2 = 'a string with "quotes"'
c3 = """a multi-line string:
  -h : help
  -q : quit"""

r1 = r"a raw string: \n and \t are NOT interpreted"
b1 = b"raw bytes, not text"
```

::: tip
In Python 3 every `str` is **Unicode** by default — there is no separate text
type. The old `u"..."` prefix is accepted but legacy; raw strings (`r"..."`) are
still essential for regular expressions and Windows paths.
:::

## Strings — operations and slicing {.code}

```python
c1 = "abcdef"
len(c1)            # 6

c2 = "ghijkl"
c1 + c2            # 'abcdefghijkl'   (concatenation)
"help! " * 3       # 'help! help! help! '   (repetition)

# Indexing and slicing (start:stop:step), stop is excluded
c1[0]              # 'a'
c1[-1]             # 'f'   (last character)
c1[1:4]            # 'bcd'
c1[::-1]           # 'fedcba'  (reversed)
```

Strings are **immutable**: `c1[0] = "z"` raises `TypeError`.

## Strings — methods {.code}

```python
"one line to split".split()        # ['one', 'line', 'to', 'split']
"-".join(["that", "is", "it"])     # 'that-is-it'
"abracadabra".find("bra")          # 1   (index, -1 if absent)
"abracadabra".count("bra")         # 2
"abracadabra".replace("a", "o")    # 'obrocodobro'
"   too many spaces   ".strip()    # 'too many spaces'

"UPPER".lower()                    # 'upper'
"lower".upper()                    # 'LOWER'
"bruno".capitalize()               # 'Bruno'
"this is a title".title()          # 'This Is A Title'
"fRANK".swapcase()                 # 'Frank'
```

## Strings — formatting with f-strings {.code}

```python
x, pi = 25, 3.14159265358979

f"{x} in base 8: {x:o}"     # '25 in base 8: 31'
f"{x} in base 16: {x:x}"    # '25 in base 16: 19'
f"{x:#x}"                   # '0x19'
f"{pi:.2f}"                 # '3.14'      (fixed, 2 decimals)
f"{pi:10.4f}"              # '    3.1416' (width 10)
f"{pi:.3e}"                # '3.142e+00'  (scientific)
f"{1234567:,}"             # '1,234,567'  (thousands separator)
f"{'left':<8}|{'right':>8}"  # 'left    |   right'
```

::: tip
**f-strings** (PEP 498) are the modern default. The older `"%d" % x` and
`"{}".format(x)` still work and appear in legacy code.
:::

## Strings — text vs bytes {.code}

```python
text = "café"
data = text.encode("utf-8")    # b'caf\xc3\xa9'  (str -> bytes)
back = data.decode("utf-8")    # 'café'          (bytes -> str)

len(text)   # 4 characters
len(data)   # 5 bytes
```

::: warn
`str` and `bytes` are different types and do **not** mix implicitly. Decode bytes
to `str` as early as possible, encode back to `bytes` only at I/O boundaries.
:::

## Lists — create and access {.code}

```python
colors = ["red", "green", "blue", "yellow"]
colors[1]          # 'green'
colors[1] = 7      # lists are mutable and heterogeneous
# colors -> ['red', 7, 'blue', 'yellow']

nested = [[1, 2, 5.0], ["a", "b", "c"]]   # a list of lists
nested[1][0]       # 'a'

# A type hint documents intent:
names: list[str] = ["alice", "bob"]
```

## Lists — methods {.code}

```python
numbers = [5, 1, 9, 30, 18]
numbers.sort()        # [1, 5, 9, 18, 30]   (in place)
numbers.append(10)    # [1, 5, 9, 18, 30, 10]
numbers.reverse()     # [10, 30, 18, 9, 5, 1]
numbers.index(18)     # 2
numbers.remove(30)    # [10, 18, 9, 5, 1]
numbers.pop()         # 1   (removes and returns the last)
numbers.extend([7, 8])

sorted(numbers)       # returns a NEW sorted list (original kept)
```

## Lists — slicing and slice assignment {.code}

```python
woods = ["oak", "acacia", "poplar"]
woods[2:2] = ["plane"]       # insert at index 2
# ['oak', 'acacia', 'plane', 'poplar']
woods[1:3] = []              # delete a slice
# ['oak', 'poplar']
woods[1:] = ["chestnut", "pear"]   # replace the tail
# ['oak', 'chestnut', 'pear']

row = [0] * 4                # [0, 0, 0, 0]  — fine for immutables
```

::: warn
`grid = [[0]] * 3` repeats the **same inner list** three times — mutating one
row mutates all. Use a comprehension instead: `[[0] for _ in range(3)]`.
:::

## Comprehensions {.code}

A comprehension builds a collection in one expression — equivalent to a `for`
loop that `append()`s, but more compact and faster.

```python
[x + 1 for x in range(5)]              # [1, 2, 3, 4, 5]
[x for x in range(20) if x % 2 == 0]   # even numbers (with a filter)
[(x, y) for x in "ab" for y in (1, 2)] # nested loops

{w: len(w) for w in ["a", "bb", "ccc"]}  # dict comprehension
{c for c in "abracadabra"}               # set comprehension
(x * x for x in range(1_000_000))        # generator: lazy, no list built
```

## Tuples {.code}

A **tuple** is an ordered, **immutable** collection, written with commas
(parentheses optional). Faster to iterate; ideal for fixed records and as dict
keys.

```python
point = (2.2, 3.3)
x, y = point            # unpacking
a, b = b, a             # swap via tuple packing/unpacking

single = (42,)          # a 1-element tuple needs the trailing comma

# Named fields for readability:
from typing import NamedTuple
class Point(NamedTuple):
    x: float
    y: float
p = Point(2.2, 3.3); p.x   # 2.2
```

## Dictionaries {.code}

A **dict** maps **keys** to **values**, written with braces.

```python
d = {}
d["one"] = "un"
d["two"] = "deux"
del d["one"]

"two" in d             # True   (NOT d.has_key — removed in Python 3)
d.get("x", "default")  # safe lookup, no KeyError
d.setdefault("three", "trois")

for key in d: ...               # iterate keys
for key, val in d.items(): ...  # iterate pairs
list(d.keys()); list(d.values())
```

::: tip
Since Python 3.7 dictionaries **keep insertion order**. Build one with a
comprehension: `{k: v for k, v in pairs}`.
:::

## Sets {.code}

A **set** is an unordered collection of **unique**, hashable elements.

```python
x = set("abcd")        # {'a', 'b', 'c', 'd'}
y = {"b", "d", "x"}    # set literal

"c" in x               # True   (membership)
x - y                  # {'a', 'c'}            difference
x | y                  # {'a','b','c','d','x'} union
x & y                  # {'b', 'd'}            intersection
x ^ y                  # {'a','c','x'}         symmetric difference

frozen = frozenset(x)  # immutable, hashable (usable as a dict key)
{n % 3 for n in range(10)}   # set comprehension
```

## The reference and copy problem {.image}

![](diagrams/py-object-model.svg)

## References vs copies {.code}

Assignment **binds a name to an object** — it never copies. Two names can alias
the same mutable object:

```python
a = [1, 2, 3]
b = a            # b is a REFERENCE to the same list
b.append(4)
a                # [1, 2, 3, 4]  — a changed too!

import copy
c = copy.copy(a)        # shallow copy: new list, shared inner objects
d = copy.deepcopy(a)    # deep copy: fully independent
c.append(5); a          # [1, 2, 3, 4]  — a is untouched
```

::: tip
Immutable objects (`int`, `str`, `tuple`) can't be mutated in place, so aliasing
them is harmless. The copy problem only bites **mutable** objects.
:::
