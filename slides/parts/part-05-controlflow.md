# V. Control flow

## `if` / `elif` / `else` {.code}

Control an alternative. The body is defined by **indentation** (4 spaces), not
braces; the header line ends with a colon.

```python
x = -7
if x < 0:
    print("x is negative")
elif x % 2 == 0:
    print("x is positive and even")
else:
    print("x is positive and odd")
```

::: tip
`elif` is Python's "else if". There is no `switch` keyword in the classic
sense — but see `match` / `case` at the end of this section.
:::

## Truthiness — what counts as true {.dense}

Any object can be tested directly in a condition; Python asks whether it is
*truthy* or *falsy*.

```python
if x:              # not "if x == True"
    ...
```

**Falsy** values: `False`, `None`, `0`, `0.0`, `""` (empty string),
`[]`, `()`, `{}`, `set()`, and any empty collection.
Everything else is **truthy**.

```python
names: list[str] = []
if not names:
    print("the list is empty")        # idiomatic emptiness check
```

## `while` / `else` {.code}

Repeat a block while a condition holds. The optional `else` runs if the loop
finishes **without** hitting `break`.

```python
x = 100
count = 0
while x > 0:
    x //= 2          # floor division
    count += 1
print(f"approximation of log2(x) is {count}")
```

```python
n = int(input("Enter an integer in [1..10]: "))
while not (1 <= n <= 10):
    n = int(input("Please enter an integer in [1..10]: "))
```

## `for` / `else` {.code}

Iterate over any **iterable** — strings, lists, ranges, files, generators.

```python
for c in "Hello":
    print(c, end=" ")          # H e l l o

for item in [1, "H", 5.269]:
    print(item, end=" ")       # 1 H 5.269
```

The `else` clause runs only if the loop was not interrupted by `break`:

```python
for p in [4, 6, 8, 9]:
    if p % 2:
        print(f"{p} is odd"); break
else:
    print("all values were even")
```

## Iterating like a Pythonista: `enumerate`, `zip` {.code}

Avoid manual index juggling.

```python
colors = ["red", "green", "blue"]

for i, color in enumerate(colors):
    print(i, color)            # 0 red / 1 green / 2 blue

names = ["Ada", "Alan", "Grace"]
scores = [91, 88, 95]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
```

::: tip
`enumerate(seq, start=1)` lets you start the counter at 1.
:::

## `range()` — lazy integer sequences {.code}

In Python 3, `range` is a **lazy** object (not a list); wrap it in `list()` to
materialize it. This replaces Python 2's `xrange`.

```python
range(5)             # 0 1 2 3 4
range(5, 8)          # 5 6 7
range(2, 11, 2)      # 2 4 6 8 10  (start, stop, step)

list(range(5))       # [0, 1, 2, 3, 4]
3 in range(7)        # True
sum(range(1, 101))   # 5050
```

::: warn
`range` is **lazy**: `range(10**12)` costs almost nothing until you iterate it.
`list(range(10**12))` would try to allocate a trillion integers — don't.
:::

## `break` and `continue` {.code}

`break` leaves the loop immediately; `continue` skips to the next iteration.

```python
for x in range(1, 11):
    if x == 5:
        break
    print(x, end=" ")
print(f"\nloop stopped at x = {x}")     # 1 2 3 4 / stopped at 5
```

```python
for x in range(1, 11):
    if x == 5:
        continue
    print(x, end=" ")
print("\nloop skipped the value 5")     # 1 2 3 4 6 7 8 9 10
```

## Comprehensions — build collections in one expression {.code}

A comprehension is a compact `for` loop that builds a collection. It replaces
the append-in-a-loop pattern.

```python
# list comprehension (with an optional filter)
squares = [x * x for x in range(10)]
evens   = [x for x in range(20) if x % 2 == 0]

# dict and set comprehensions
lengths = {w: len(w) for w in ["red", "green"]}
unique  = {c.lower() for c in "Mississippi"}

# generator expression — lazy, memory-friendly
total = sum(x * x for x in range(1_000_000))
```

## `match` / `case` — structural pattern matching {.code}

New in Python 3.10 (**PEP 634**). Far more than a C `switch`: it matches
*structure*, not just values.

```python
def describe(command: str | tuple) -> str:
    match command:
        case "quit" | "exit":          # or-pattern
            return "leaving"
        case ("move", (x, y)):         # capture by structure
            return f"move to {x},{y}"
        case ("move", _):              # wildcard
            return "bad move args"
        case int() | float() as n if n > 0:   # type + guard
            return f"positive number {n}"
        case _:                        # default
            return "unknown"
```
