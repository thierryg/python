# VIII. Scope — the LEGB rule

## Names and binding {.dense}

- A name (variable) is created on its **first assignment**.
- Its **scope** — where it is visible — depends on *where* it is assigned.
- Python resolves a name by searching four namespaces in a fixed order.

```python
x = 99                      # bound at module level -> Global

def f(y):                   # y is a parameter -> Local to f
    z = x + y               # z assigned in f -> Local; x found in Global
    return z

print(f(1))                 # 100
```

::: tip
Assignment **binds** a name in the current scope; merely **reading** a name
searches outward through the enclosing scopes.
:::

## The LEGB rule {.image}

![](diagrams/py-legb.svg)

## LEGB, explained {.dense}

A name is looked up in this order — the first match wins:

- **L — Local**: names assigned inside the current function.
- **E — Enclosing**: names in any enclosing function (closures).
- **G — Global**: names at the top level of the module.
- **B — Built-in**: names Python predefines (`len`, `print`, `open`, `range`, …).

```python
len = 5          # shadows the built-in len in Global — avoid this!
# len("abc")     # TypeError: 'int' object is not callable
del len          # restores access to the built-in
```

::: warn
Shadowing a built-in (`list`, `dict`, `sum`, `id`, …) with your own variable is a
classic bug. Choose different names.
:::

## The `global` keyword {.dense}

By default a function can **read** a global but assigning creates a **local**.
Three variants of the same function make this precise:

```python
x = 99

def read(y):             # reads the global x
    return x + y         # read(1) -> 100

def shadow(y):           # a new LOCAL x hides the global
    x = 5
    return x + y         # shadow(1) -> 6  (global x still 99)

def modify(y):           # global x -> rebind the module-level x
    global x
    x += 5
    return x + y         # modify(1) -> 105, and x is now 104
```

## `nonlocal` and closures {.dense}

A **closure** is a nested function that captures names from its enclosing scope.
`nonlocal` lets the inner function rebind an enclosing (not global) variable:

```python
def make_counter():
    count = 0                 # Enclosing scope
    def increment() -> int:
        nonlocal count        # rebind the enclosing count
        count += 1
        return count
    return increment

c = make_counter()
print(c(), c(), c())          # 1 2 3  — state kept in the closure
```

::: tip
Without `nonlocal`, `count += 1` would try to create a *local* `count` and raise
`UnboundLocalError`. `nonlocal` targets the nearest enclosing scope; `global`
targets the module.
:::

## Inspecting namespaces {.dense}

Two built-ins expose the current namespaces as dictionaries:

```python
value = 42

def demo(a):
    b = a + 1
    print(locals())     # {'a': 1, 'b': 2} — local names
    return b

demo(1)
print("value" in globals())   # True — module-level names
```

- `globals()` — the module's global namespace.
- `locals()` — the local namespace of the current function.

::: tip
These are mainly for **introspection and debugging**; don't rely on mutating the
dict returned by `locals()`.
:::
