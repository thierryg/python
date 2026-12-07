---
title: "Python 3 — a technical introduction"
subtitle: "From the language basics to OOP, regular expressions, concurrency, GUIs and modern tooling — translated to US technical English and updated to Python 3.12+"
author: "Thierry GAYET — after the original course by Bruno NORMAND"
date: "Original training (2012), revised and modernized edition"
---

# I. Introduction to Python

## Agenda {.xdense}

::: columns
::: column
1. **Introduction** — what Python is, history, how it runs
2. **Installation & tooling** — `venv`, `pip`, Poetry, the PEPs
3. **Language basics** — numbers, variables, I/O, f-strings
4. **Data structures** — str, list, tuple, dict, set, comprehensions
5. **Control flow** — `if`/`while`/`for`, `match`/`case`
6. **Exceptions** — `try`/`except`/`finally`, context managers
7. **Functions** — `*args`/`**kwargs`, type hints, decorators
8. **Scope** — the LEGB rule, `global`, `nonlocal`
9. **Modules & packages** — `import`, `__main__`, packaging
10. **Files & I/O** — `open`, `with`, `pathlib`, JSON/CSV
:::
::: column
11. **Object-oriented programming** — classes, dunders, dataclasses
12. **Design patterns** — the GoF patterns, pythonic style
13. **Regular expressions** — the `re` module
14. **Subprocesses & concurrency** — threads, `asyncio`, the GIL
15. **User interfaces** — Tkinter, Qt, GTK, curses/TUI, `cmd2`
16. **Style, typing & tooling** — PEP 8, `ruff`, `mypy`, the Zen
17. **Documentation & testing** — docstrings, Sphinx, `pytest`
18. **Debugging & profiling** — `pdb`, `logging`, `cProfile`
19. **Compiling, obfuscation & reversing** — freezing, `.pyc`, `dis`
:::
:::

::: credit
Original course *"Formation Python"* by Bruno NORMAND (2012, Python 2.7 / 3.2 era).
This edition translates it into US technical English and updates every example to
**Python 3.12+**, replacing Python 2 idioms (`print` statement, `raw_input`,
`xrange`, `has_key`, …) with current practice.
:::


## What is Python? {.dense}

**Python** is a high-level, general-purpose programming language created by
**Guido van Rossum**. Its design goals are readability and productivity.

- **High-level** — memory management, data structures and much of the standard
  library are built in ("batteries included").
- **Dynamically typed** — a variable is just a name bound to an object; types are
  checked at run time, not declared.
- **Interpreted to bytecode** — source is compiled to a portable bytecode, then
  executed by a virtual machine (no separate link step).
- **Multi-paradigm** — procedural, object-oriented and functional styles.
- **Portable** — the same source runs on Linux, Windows and macOS.

::: tip
Readability counts: Python uses **indentation** (not braces) to delimit blocks,
which forces a consistent, legible layout.
:::

## A short history {.image}

![](diagrams/py-history.svg)

## A short history — the story {.dense}

- **1989–1991** — Guido van Rossum starts Python as a successor to the ABC
  language; version **0.9.0** is released in 1991, **1.0** in 1994.
- **2000** — Python **2.0** (list comprehensions, cycle-detecting garbage
  collector).
- **2008** — Python **3.0** ("Py3k"): a deliberately **backwards-incompatible**
  cleanup (text vs. bytes, `print()` as a function, true division).
- **2020** — Python **2 reaches end of life** (January 1, 2020). New code is
  Python 3 only.
- **Today** — the current series is **3.13** (2024), with major performance work
  since 3.11 and experimental free-threading (no-GIL) and JIT.

::: warn
Any Python 2 idiom you still see online (`print x`, `raw_input`, `xrange`,
`dict.has_key`) is obsolete. This edition updates every example to Python 3.12+.
:::

## How Python runs — production techniques {.dense}

How is source code turned into something a machine runs? Three classic
approaches:

- **Compilation** — translate the whole source to machine (object) code, then
  link it into an executable. *Fast to run; must recompile after every change.*
- **Interpretation** — read and execute each source line directly. *No object
  code or link step; slower, re-parsed every run.*
- **Mixed technique** — translate the source to an intermediate **bytecode**,
  then execute that bytecode. *Faster than pure interpretation, and the bytecode
  is portable.*

::: tip
Python uses the **mixed technique**: it compiles to bytecode, which runs on any
machine that has a Python virtual machine.
:::

## How Python runs — the pipeline {.image}

![](diagrams/py-bytecode.svg)

## How Python runs — CPython {.dense}

- The reference interpreter, **CPython** (written in C), compiles each module to
  **bytecode**.
- The bytecode is cached on disk as `.pyc` files under a `__pycache__/`
  directory, so unchanged modules need not be recompiled.
- The bytecode is then executed by the **Python Virtual Machine (PVM)** — the
  evaluation loop at the heart of CPython.
- This is why there is **no explicit compile/link step**: you just run the
  source, and caching makes repeated imports fast.

```text
$ python3 script.py      # compile (if needed) → bytecode → run on the PVM
```

## Python implementations {.dense}

Python the *language* has several *implementations*:

- **CPython** — the reference implementation from python.org; what you get by
  default. When people say "Python," they usually mean CPython.
- **PyPy** — an alternative with a **just-in-time (JIT) compiler**; often much
  faster for long-running pure-Python code.
- **MicroPython** / **CircuitPython** — tiny implementations for
  microcontrollers and embedded boards.
- **Jython** (on the JVM) and **IronPython** (on .NET) — historically used to
  bridge Python with Java/.NET; now largely **legacy** and behind on versions.

## Where Python shines {.dense}

- **Scripting & automation** — glue code, system administration, build tooling.
- **Data science & machine learning** — NumPy, pandas, scikit-learn, PyTorch,
  TensorFlow; the de-facto language of the field.
- **Web back-ends** — Django, Flask, FastAPI.
- **Scientific & numerical computing** — SciPy, Matplotlib, Jupyter notebooks.
- **Testing, DevOps & tooling** — Ansible, pytest, countless CLIs.
- **Teaching** — a common first language, thanks to its readable syntax.


# II. Installation and tooling

## Installing Python {.dense}

Python runs on Linux, Windows and macOS. For each platform there are ready-made
packages.

- **Official site** — <https://python.org>. Windows and macOS installers (32-bit
  and 64-bit) are provided; the current series is **3.13**.
- **Linux** — use the system package manager, e.g.:

```sh
sudo apt install python3 python3-venv python3-pip   # Debian/Ubuntu
sudo dnf install python3                             # Fedora/RHEL
```

- **macOS** — the python.org installer, or `brew install python`.
- **Windows** — the installer offers an **"Add python.exe to PATH"** checkbox;
  tick it so `python` is reachable from any terminal.

```sh
python3 --version      # verify the installation, e.g. "Python 3.13.1"
```

## Managing several Python versions {.dense}

A machine often needs more than one Python version (per project or per client).

- **pyenv** (Linux/macOS) installs and switches between versions per shell or per
  directory:

```sh
pyenv install 3.13.1
pyenv local 3.13.1     # pin this directory to 3.13.1
```

- **Windows** ships the **`py` launcher**: `py -3.13 script.py` selects a
  specific interpreter.

::: tip
Never rely on the exact version being "the one on PATH." Pin it per project, and
record it (for example in `pyproject.toml` or a `.python-version` file).
:::

## The REPL and running scripts {.dense}

- Launch the **interactive interpreter** (REPL) to try things out:

```sh
python3                # then type expressions; exit() or Ctrl-D to leave
```

- Run a script file:

```sh
python3 script.py
```

- Run a library **module** as a program with `-m`:

```sh
python3 -m http.server      # ships a quick web server
python3 -m pip ...          # the reliable way to call pip
```

- **IDLE** is the simple editor/REPL bundled with the python.org installers;
  any editor or IDE (VS Code, PyCharm) works too.

## Virtual environments — why {.dense}

A **virtual environment** is an isolated Python with its own `site-packages`, so
each project's dependencies cannot clash with another's (or with the OS Python).

- Different projects can pin **different, incompatible versions** of the same
  library.
- Nothing is installed system-wide, so you never need `sudo` to add a package.
- The environment is **disposable** — delete the folder and recreate it from
  `requirements.txt` (or a lockfile).

::: warn
Do **not** `sudo pip install` into the system Python — it can break OS tools that
depend on specific versions. Always install into a virtual environment (or use
`pipx` for standalone CLI apps).
:::

## Virtual environments — how {.dense}

The standard-library **`venv`** module creates one; "activating" it puts its
interpreter and `pip` first on your `PATH`.

```sh
python3 -m venv .venv            # create the env in ./.venv
source .venv/bin/activate        # activate — Linux/macOS
.venv\Scripts\activate           # activate — Windows (PowerShell/cmd)

python -m pip install requests   # lands in .venv/lib/.../site-packages
python script.py                 # runs against the env's packages
deactivate                       # leave the env (PATH restored)
```

- Packages install **into `.venv/`**, never system-wide.
- Add the env to **`.gitignore`** (`.venv/`): never commit it — recreate it from
  `requirements.txt` instead.

::: tip
**One virtual environment per project** is standard Python practice. Create it
first thing, before installing anything.
:::

## Dependency management with Poetry {.dense}

**Poetry** manages dependencies, the virtualenv, and packaging from a single
`pyproject.toml` (PEP 621). It **creates and manages the venv for you**.

```sh
poetry new myproj        # scaffold a new project (or: poetry init here)
poetry add requests      # add a runtime dependency
poetry add --group dev pytest ruff   # add dev-only dependencies
poetry install           # install everything into Poetry's managed venv
poetry run python app.py # run inside that env (or: poetry shell)
```

- **`poetry.lock`** pins the *exact* resolved versions so every machine installs
  the identical set — **reproducible** builds.
- **`poetry build`** then **`poetry publish`** package the project and upload it
  to PyPI.

::: tip
`venv`+`pip` is the no-dependency baseline; **Poetry** adds locking and
publishing; **uv** does similar work and is much faster. Pick one per project.
:::

## Installing packages with pip {.dense}

**pip** is the standard package installer; it fetches from the Python Package
Index (**PyPI**).

```sh
python -m pip install requests           # install a package
python -m pip install "requests>=2.31"   # with a version constraint
python -m pip install -r requirements.txt  # install a pinned list
python -m pip freeze > requirements.txt  # record exact versions
python -m pip list                       # what's installed
```

- A **`requirements.txt`** file lists a project's dependencies so anyone can
  recreate the same environment.

## Modern project tooling {.dense}

The 2012 way was a `setup.py` plus `python setup.py install`. Today a project is
described declaratively in **`pyproject.toml`**:

```sh
pip install .            # build & install the current project (still works)
pip install -e .         # editable/development install
```

Higher-level tools build on this:

- **uv** — a very fast installer and resolver; manages venvs and versions.
- **poetry** — dependency management, locking and publishing.
- **pipx** — installs Python **CLI applications** into isolated environments.

::: tip
For a new project, `python3 -m venv` + `pip` is enough to learn on; reach for
`uv` or `poetry` when dependency management grows.
:::

## Python Enhancement Proposals (PEPs) {.dense}

A **PEP** is the design document and **process by which Python evolves**: it
proposes a feature or convention, gathers discussion, and records the decision.
PEPs live at <https://peps.python.org>.

- **Standards Track** — a new language or library feature.
- **Informational** — guidelines and design notes.
- **Process** — how the project itself is run.

::: tip
Several PEPs recur throughout this deck — PEP 8 (style), PEP 20 (the Zen),
PEP 484 (type hints), PEP 572 (the walrus `:=`).
:::

## Landmark PEPs {.tight}

| PEP | What it defines |
|---|---|
| **1** | The PEP purpose and process |
| **8** | Style guide for Python code |
| **20** | The Zen of Python |
| **257** | Docstring conventions |
| **484** | Type hints |
| **557** | Data classes (`@dataclass`) |
| **572** | Assignment expressions — the walrus operator `:=` |
| **621** | Project metadata in `pyproject.toml` |
| **3000** | "Py3k" — the move to Python 3 |

## Packaging and freezing an application {.dense}

To ship a program to users who do not have Python installed, bundle it into a
self-contained executable.

- **PyInstaller** — packages a script and its dependencies into one executable
  for Windows, macOS or Linux:

```sh
pip install pyinstaller
pyinstaller --onefile myapp.py     # produces dist/myapp(.exe)
```

::: warn
The old 2012 tools are obsolete: **py2exe** (Windows-only) is legacy, **epydoc**
(API docs) has been superseded by **Sphinx**, and **win32com** is only needed for
Windows COM automation. Prefer PyInstaller and Sphinx today.
:::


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


# IX. Modules and packages

## What is a module? {.dense}

A **module** is simply a `.py` file. Any Python file can be imported by another,
which lets you split a program into reusable pieces.

Modules give you:

- **Code reuse** — write once, import everywhere
- **Namespacing** — each module is its own namespace, so `math.pi` and
  `statistics.pi` never collide
- **Shared services and data** — constants, functions, classes
- **Built-in documentation and tests** — docstrings and a `__main__` guard live
  next to the code they describe

::: tip
The module's name is the file name without `.py`. A file `geometry.py` is
imported as `import geometry`.
:::

## Importing a module {.code}

```python
# 1. Import the whole module — access members through the module name
import math
print(math.pi)          # 3.141592653589793
print(math.cos(0))      # 1.0

# 2. Import specific names into the current namespace
from math import pi, sin, cos
print(sin(pi / 2))      # 1.0

# 3. Alias a long or conventional name
import numpy as np
import pandas as pd

# 4. Avoid: pulls everything in, hides where names come from
from math import *       # discouraged — namespace pollution
```

::: tip
Prefer `import module` or `from module import specific_name`. `import *` makes it
impossible to tell at a glance where a name was defined.
:::

## The `__main__` guard {.dense}

Every file is a module **and** can be run directly. Python sets the special
variable `__name__` to `"__main__"` when the file is executed, and to the module
name when it is imported.

```python
def main() -> None:
    print("This program was run directly")

if __name__ == "__main__":
    main()
else:
    print("I was imported by another module")
```

::: warn
The classic beginner bug is writing `if __main__ == "__main__":`. The variable is
**`__name__`**, not `__main__`. The guard lets a file expose functions for import
*and* offer a command-line entry point.
:::

## Packages {.dense}

A **package** is a directory of modules. Importing uses dotted paths.

```text
myapp/
├── __init__.py          # marks a regular package (can be empty)
├── core.py
└── io/
    ├── __init__.py
    └── readers.py
```

```python
from myapp.core import run
from myapp.io.readers import load_csv
import myapp.io.readers as readers
```

- `__init__.py` runs when the package is first imported (good for exposing a
  public API).
- **Namespace packages** (PEP 420) let a package span directories without an
  `__init__.py` — useful for plugins.

## Running modules and packages {.code}

```sh
# Run a script file directly
python3 script.py

# Run a module by its import name (uses sys.path, no .py, no path)
python3 -m http.server 8000
python3 -m venv .venv
python3 -m pytest

# Run a package: Python executes its __main__.py
python3 -m myapp
```

A package becomes runnable by adding a `__main__.py` next to its `__init__.py`.
`python3 -m` is the robust way to run tools and your own packages, because it
resolves them through the import system instead of a file path.

## The standard library — "batteries included" {.tight .dense}

Python ships a large standard library. A few modules you will reach for often:

| Module | What it gives you |
|---|---|
| `os`, `sys` | OS interface, environment, arguments, interpreter state |
| `pathlib` | Object-oriented filesystem paths (the modern path API) |
| `json`, `csv` | Read/write JSON and CSV data |
| `datetime` | Dates, times, durations, time zones |
| `collections` | `defaultdict`, `Counter`, `deque`, `namedtuple` |
| `itertools`, `functools` | Iterator building blocks, `reduce`, `lru_cache`, `wraps` |
| `re` | Regular expressions |
| `subprocess` | Run external programs |
| `logging` | Structured, configurable logging |
| `argparse` | Command-line argument parsing |

## Third-party packages {.dense}

Anything not in the standard library comes from the **Python Package Index**
(PyPI, <https://pypi.org>).

```sh
# Inside an activated virtual environment (see section II)
pip install requests
pip install "django>=5.0"
pip freeze > requirements.txt     # record exact versions
```

```python
import requests
resp = requests.get("https://api.github.com")
print(resp.status_code)           # 200
```

::: tip
Always install into a **virtual environment**, never the system Python. Record
dependencies in `requirements.txt` or, better, in `pyproject.toml` managed by
Poetry/uv (section II) for reproducible installs.
:::


# X. Files and I/O

## Opening files {.dense}

The built-in `open()` returns a file object. The **mode** says how to open it;
the default is text, read-only.

| Mode | Meaning |
|---|---|
| `"r"` | Read (default); error if the file is missing |
| `"w"` | Write; **truncates** an existing file |
| `"a"` | Append to the end |
| `"x"` | Create; error if the file already exists |
| `"b"` / `"t"` | Binary / text (combine, e.g. `"rb"`, `"wb"`) |
| `"+"` | Read and write (e.g. `"r+"`) |

```python
f = open("data.txt", "r", encoding="utf-8")
# ... work with f ...
f.close()           # must not be forgotten — see the next slide
```

::: warn
In text mode, always pass `encoding="utf-8"`. Relying on the platform default
encoding is a classic source of "works on my machine" bugs.
:::

## Always use `with` {.dense}

Opening a file by hand means you must remember to `close()` it — even when an
exception is raised. A **context manager** (`with`) closes the file
automatically, guaranteed.

```python
# Idiomatic: the file is closed when the block ends, even on error
with open("data.txt", encoding="utf-8") as f:
    contents = f.read()

# Multiple files in one statement
with (
    open("in.txt", encoding="utf-8") as src,
    open("out.txt", "w", encoding="utf-8") as dst,
):
    dst.write(src.read())
```

::: tip
Prefer `with open(...) as f:` over a manual `open`/`close`. It is shorter, and it
cannot leak a file handle if something fails in the middle.
:::

## Reading files {.code}

```python
with open("poem.txt", encoding="utf-8") as f:
    whole = f.read()          # entire file as one string
    # f.read(80)              # at most 80 characters

with open("poem.txt", encoding="utf-8") as f:
    first = f.readline()      # next line, including "\n"
    rest = f.readlines()      # remaining lines as a list[str]

# Best for large files: iterate line by line, lazily
with open("huge.log", encoding="utf-8") as f:
    for line in f:            # does not load the whole file into memory
        if "ERROR" in line:
            print(line.rstrip())
```

## Writing files {.code}

```python
lines = ["first\n", "second\n", "third\n"]

with open("out.txt", "w", encoding="utf-8") as f:
    f.write("a single string\n")
    f.writelines(lines)              # no newlines are added for you
    print("appended via print", file=f)   # print() can target a file

# Append instead of truncate
with open("out.txt", "a", encoding="utf-8") as f:
    f.write("one more line\n")
```

::: tip
`print(..., file=f)` replaces the Python 2 `print >> f, ...` syntax and adds the
newline for you; `f.write(...)` does not.
:::

## `pathlib` — the modern path API {.dense}

`pathlib.Path` represents a filesystem path as an object. It replaces most of
`os.path` and the manual `open`/read/write dance for simple cases.

```python
from pathlib import Path

config = Path.home() / ".config" / "app.toml"   # the / operator joins paths
print(config.exists(), config.suffix)           # True .toml

# One-shot read / write (opens, uses UTF-8, closes for you)
text = Path("notes.md").read_text(encoding="utf-8")
Path("out.txt").write_text("hello\n", encoding="utf-8")

Path("build").mkdir(parents=True, exist_ok=True)
for py in Path("src").glob("**/*.py"):           # recursive search
    print(py, py.stat().st_size)
```

## Structured data: JSON {.code}

```python
import json
from pathlib import Path

data = {"name": "Ada", "langs": ["Python", "Ada"], "active": True}

# Write a dict to a file as JSON
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

# Read it back into a dict
with open("user.json", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded["langs"][0])        # Python
print(json.dumps(data))          # dict -> JSON string
```

## Structured data: CSV {.code}

```python
import csv

# Write rows
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])
    writer.writerow(["Grace", 85])

# Read rows as dictionaries, keyed by the header row
with open("people.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], int(row["age"]))
```

::: tip
Open CSV files with `newline=""` so the `csv` module controls line endings on
every platform.
:::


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


# XIII. Regular expressions

## What is a regular expression? {.dense}

A **regular expression** (regex) is a compact pattern describing a *set of
strings*. You use it to **search**, **match**, **extract**, **split** and
**replace** text.

- Python's standard library exposes them through the **`re`** module.
- Alphanumeric characters match themselves; some punctuation has special meaning
  (metacharacters) and must be escaped with a backslash to be taken literally.
- Because regex patterns are full of backslashes, always write them as
  **raw strings** `r"..."` so Python does not interpret the escapes itself.

```python
import re

text = "Order 4521 shipped on 2026-12-07"
m = re.search(r"\d{4}-\d{2}-\d{2}", text)
print(m.group())        # 2026-12-07
```

::: tip
`r"\d"` is the raw string `\d` (two characters). Without the `r`, you would have
to write `"\\d"`. Rule of thumb: **every** regex pattern is a raw string.
:::

## Metacharacters and character classes {.tight .dense}

| Pattern | Matches |
|---|---|
| `.` | any character except newline |
| `^` / `$` | start / end of the string (or line with `re.MULTILINE`) |
| `*` / `+` / `?` | 0+ / 1+ / 0 or 1 repetitions (greedy) |
| `*?` `+?` `??` | the same, but **lazy** (as few as possible) |
| `{m}` / `{m,n}` | exactly `m` / between `m` and `n` repetitions |
| `[abc]` / `[^abc]` | one char in / **not** in the set |
| `[a-z0-9]` | a range inside a class |
| <code>a&#124;b</code> | alternation: `a` or `b` |
| `(...)` | a capturing group |
| `\d` / `\D` | a digit / a non-digit |
| `\w` / `\W` | word char `[A-Za-z0-9_]` / non-word |
| `\s` / `\S` | whitespace / non-whitespace |
| `\b` / `\B` | word boundary / non-boundary |

## Compiling a pattern {.dense}

A pattern can be used directly through module-level functions, or **compiled
once** into a reusable pattern object — useful when the same pattern runs many
times (e.g. in a loop).

```python
import re

# Module-level: convenient for one-off use (results are cached internally)
re.findall(r"\w+", "one two three")        # ['one', 'two', 'three']

# Compiled: explicit, reusable, slightly faster in hot loops
word = re.compile(r"\w+")
word.findall("one two three")              # ['one', 'two', 'three']
```

A compiled object exposes the same operations as methods: `word.match(s)`,
`word.search(s)`, `word.findall(s)`, `word.sub(repl, s)`, `word.split(s)`.

## Searching: match, search, findall, finditer {.dense}

```python
import re

s = "price: 42 EUR, tax: 8 EUR"

re.match(r"price", s)      # matches only at the START of the string -> Match
re.search(r"\d+", s)       # first match ANYWHERE -> Match('42')
re.fullmatch(r".+EUR", s)  # the WHOLE string must match -> None here

re.findall(r"\d+", s)      # list of all matches -> ['42', '8']

for m in re.finditer(r"\d+", s):   # iterator of Match objects (with positions)
    print(m.group(), m.start(), m.end())
```

::: tip
`match()` is anchored at the beginning; `search()` scans the whole string. A
`Match` object is **truthy**, so `if re.search(...):` is the idiomatic test.
:::

## Groups and named groups {.dense}

Parentheses **capture** sub-strings; `?P<name>` gives a group a name.

```python
import re

s = "Bruno Normand, consultant"

m = re.match(r"(\w+) (\w+)", s)
m.group()      # 'Bruno Normand'   (the whole match)
m.group(1)     # 'Bruno'
m.group(2)     # 'Normand'
m.groups()     # ('Bruno', 'Normand')

m = re.match(r"(?P<first>\w+) (?P<last>\w+)", s)
m.group("first")    # 'Bruno'
m.groupdict()       # {'first': 'Bruno', 'last': 'Normand'}
```

## Replacing, splitting, and flags {.dense}

```python
import re

re.sub(r"\s+", "_", "too   many   spaces")     # 'too_many_spaces'
re.subn(r"a", "o", "banana")                   # ('bonono', 3)  -> (text, count)
re.split(r"[,;]\s*", "a, b; c,d")              # ['a', 'b', 'c', 'd']
```

Flags change how a pattern is interpreted (pass one, or combine with `|`):

| Flag | Effect |
|---|---|
| `re.IGNORECASE` (`re.I`) | case-insensitive |
| `re.MULTILINE` (`re.M`) | `^`/`$` match at every line |
| `re.DOTALL` (`re.S`) | `.` also matches newlines |
| `re.VERBOSE` (`re.X`) | ignore whitespace/comments in the pattern |

## A practical example {.dense}

Extract and validate fields, then clean a string:

```python
import re

# Pull structured data out of a log line
line = "2026-12-07 10:42:13 ERROR disk full"
m = re.match(r"(?P<date>\S+) (?P<time>\S+) (?P<level>\w+) (?P<msg>.*)", line)
print(m.groupdict())
# {'date': '2026-12-07', 'time': '10:42:13', 'level': 'ERROR', 'msg': 'disk full'}

# Remove an injected marker from an address
email = "tony@tiremove_thisger.net"
clean = re.sub(r"remove_this", "", email)
print(clean)        # tony@tiger.net
```

::: warn
Regex is the wrong tool for deeply nested formats (HTML, JSON). Use a real
parser (`html.parser`, `json`, `lxml`) instead.
:::


# XIV. Subprocesses and concurrency

## Running external programs {.dense}

The modern, high-level API is **`subprocess.run()`**. Pass the command as a
**list of arguments** (no shell parsing, no injection risk).

```python
import subprocess

result = subprocess.run(
    ["ls", "-l", "/tmp"],
    capture_output=True,   # grab stdout/stderr
    text=True,             # decode bytes -> str (was universal_newlines)
    check=True,            # raise CalledProcessError on non-zero exit
)
print(result.returncode)   # 0
print(result.stdout)       # the captured output
```

::: tip
Prefer a list over a string. Use `shell=True` only when you truly need shell
features — and never with untrusted input.
:::

## Streaming with Popen {.dense}

`subprocess.run()` waits for the process to finish. For **streaming** or
interacting with a long-running process, use `Popen` directly.

```python
from subprocess import Popen, PIPE

cmd = ["diff", "new_dir", "old_dir"]
with Popen(cmd, stdout=PIPE, stderr=PIPE, text=True) as proc:
    out, err = proc.communicate()   # read both streams to completion
    print(out)
    if err:
        print("stderr:", err)
```

This replaces the 2012-era pattern that opened a file descriptor and called
`Popen(...).communicate()[1]` manually.

## The Global Interpreter Lock (GIL) {.dense}

CPython protects its internals with a **GIL**: only **one thread runs Python
bytecode at a time**.

- **CPU-bound** work (number crunching) does **not** speed up with threads —
  they take turns on the one lock. Use **processes** instead.
- **I/O-bound** work (network, disk) *does* benefit: a thread releases the GIL
  while it waits, letting others run.

::: tip
**Python 3.13** ships an experimental **free-threaded** (no-GIL) build. It is
opt-in and still maturing; the GIL model above remains the default.
:::

::: warn
Rule of thumb: **threads for I/O-bound, processes (or `asyncio`) for the rest.**
:::

## Threads {.dense}

A thread runs a function "in parallel" with the main program. Create one with
`threading.Thread`, then `start()` it and `join()` to wait.

```python
import threading

def worker(name: str, n: int) -> None:
    total = sum(i * i for i in range(n))
    print(f"{name}: {total}")

t = threading.Thread(target=worker, args=("sq", 1000))
t.start()      # runs worker() in a new thread
t.join()       # block until it finishes
```

## Threads: protecting shared state {.dense}

Shared mutable state needs a **lock**, or updates race and corrupt each other.

```python
import threading

counter = 0
lock = threading.Lock()

def bump(times: int) -> None:
    global counter
    for _ in range(times):
        with lock:          # only one thread in this block at a time
            counter += 1

threads = [threading.Thread(target=bump, args=(100_000,)) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print(counter)              # 400000, reliably — without the lock, it varies
```

## Thread-safe patterns {.xdense}

The GIL does **not** make `counter += 1` atomic — it is a read-modify-write, so
threads lose updates. Make shared state safe, or don't share it.

::: columns
::: column
**Guard it with a lock**
```python
lock = threading.Lock()
with lock:
    shared.value += 1   # critical section
# threading.RLock = reentrant lock
```
**Share by messaging — `queue.Queue`**
```python
q: queue.Queue[int] = queue.Queue()
q.put(item)             # producer
item = q.get()          # consumer
q.task_done()           # Queue is internally locked
```
:::
::: column
**Other primitives** (`threading`)
```python
threading.Event()       # one-shot flag
threading.Semaphore(n)  # limit N users
threading.Condition()   # wait/notify
threading.Barrier(n)    # rendezvous
threading.local()       # per-thread data
```
:::
:::

::: tip
Easiest safety: avoid shared mutable state. Prefer **immutable** data, a
**`Queue`** for hand-off, or **`ProcessPoolExecutor`** (separate memory). Full
runnable demo of the race and the fix: `examples/concurrency/threadsafe.py`.
:::

## High-level: concurrent.futures {.dense}

`concurrent.futures` hides thread/process management behind one API. Pick the
pool to match the workload.

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

urls = ["https://a", "https://b", "https://c"]

# I/O-bound: threads
with ThreadPoolExecutor(max_workers=8) as pool:
    pages = list(pool.map(fetch, urls))

# CPU-bound: separate processes sidestep the GIL
with ProcessPoolExecutor() as pool:
    results = list(pool.map(heavy_compute, data))
```

`submit()` returns a `Future`; `map()` keeps input order and collects results.

## Multiprocessing {.dense}

For CPU-bound work, `multiprocessing` runs code in **separate interpreters**
(each with its own GIL) — true parallelism across cores.

```python
from multiprocessing import Pool

def square(x: int) -> int:
    return x * x

if __name__ == "__main__":          # required guard on Windows/macOS spawn
    with Pool(processes=4) as pool:
        print(pool.map(square, range(10)))
        # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

::: tip
Processes don't share memory: arguments and results are **pickled** and copied.
Keep the data passed across the boundary small.
:::

## asyncio — cooperative concurrency {.dense}

`asyncio` runs **thousands of I/O tasks** on a single thread using
`async`/`await` (PEP 492). Tasks yield control at each `await`.

```python
import asyncio

async def fetch(name: str, delay: float) -> str:
    await asyncio.sleep(delay)        # non-blocking wait
    return f"{name} done"

async def main() -> None:
    results = await asyncio.gather(
        fetch("a", 1.0),
        fetch("b", 0.5),
    )
    print(results)        # ['a done', 'b done'] — ~1s total, not 1.5s

asyncio.run(main())
```

::: tip
Use `asyncio` for **many concurrent I/O operations** (web servers, scrapers,
clients). For CPU-bound work it does not help — reach for processes.
:::


# XV. User interfaces — desktop and terminal

## The GUI landscape today {.xdense}

Python has no single "official" GUI, but a handful of mature toolkits cover most
needs — from a quick desktop window to a mobile app or a browser front end.

| Toolkit | Wraps | Best for | Notes |
|---|---|---|---|
| **Tkinter** | Tcl/Tk | small desktop tools, teaching | **ships with Python** (`import tkinter`) |
| **PySide6 / PyQt6** | Qt 6 | rich, native-looking desktop apps | signals/slots, Qt Designer; PySide6 is the official binding (LGPL) |
| **PyGObject (GTK)** | GTK 4 | GNOME/Linux-native apps | `gi` bindings; also GLib, Pango, … |
| **Kivy** | OpenGL | touch, multi-touch, mobile | one codebase for desktop + Android/iOS |
| **wxPython** | wxWidgets | native widgets | still maintained, but less common than Qt |
| **curses / Textual** | ncurses / — | terminal (TUI) apps over SSH | full-screen text UIs; `cmd2` for CLIs |
| **Web / Streamlit** | HTML/JS | reach any device, data & ML demos | Flask/FastAPI, or a UI straight from a script |

::: tip
If you only need a window and a few widgets, reach for **Tkinter** — it is already
installed. For a polished product, **PySide6 (Qt)** is the modern default.
:::

## A minimal Tkinter app {.code}

Tkinter ships with CPython, so this runs with no extra install:

```python
import tkinter as tk


def main() -> None:
    window = tk.Tk()
    window.title("Hello Tkinter")
    clicks = tk.IntVar(value=0)

    label = tk.Label(window, text="Clicks: 0")
    label.pack(padx=20, pady=10)

    def on_click() -> None:
        clicks.set(clicks.get() + 1)
        label.config(text=f"Clicks: {clicks.get()}")

    tk.Button(window, text="Click me", command=on_click).pack(pady=10)
    window.mainloop()  # event loop: blocks until the window closes


if __name__ == "__main__":
    main()
```

## PySide6 / Qt in one breath {.code}

Qt uses **signals and slots**: a widget emits a signal (`clicked`), you connect it
to a callable (slot). UIs can be hand-coded or drawn in **Qt Designer** (`.ui`).

```python
import sys
from PySide6.QtWidgets import QApplication, QPushButton


def main() -> None:
    app = QApplication(sys.argv)
    button = QPushButton("Click me")
    button.clicked.connect(lambda: print("clicked!"))
    button.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

::: tip
Install with `pip install PySide6`. `pyside6-designer` opens the visual form
editor; load the result at run time with `QUiLoader`.
:::

## GTK with PyGObject {.code}

GTK (the GNOME toolkit, written in C) is driven from Python through **PyGObject**
(the `gi` bindings). GTK 4 is current:

```python
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk


class App(Gtk.Application):
    def do_activate(self) -> None:
        win = Gtk.ApplicationWindow(application=self, title="Hello GTK")
        win.set_child(Gtk.Button(label="Click me"))
        win.present()


App().run()
```

::: tip
PyGObject also wraps the wider GNOME stack (GLib, Pango, GdkPixbuf). On Debian:
`sudo apt install python3-gi gir1.2-gtk-4.0`.
:::

## Terminal UIs: curses and beyond {.dense}

For full-screen text interfaces — in a console or over SSH — the standard library
wraps **ncurses** as the `curses` module (Unix; `windows-curses` on Windows):

```python
import curses

def main(stdscr: "curses.window") -> None:
    curses.curs_set(0)
    stdscr.addstr(0, 2, "Hello, curses!  (press any key)")
    stdscr.refresh()
    stdscr.getch()

curses.wrapper(main)        # sets up and restores the terminal safely
```

::: tip
`curses` is low-level. For modern TUIs prefer **Textual** (reactive widgets, CSS
layout) or **Rich** (tables, progress bars, syntax): `pip install textual rich`.
:::

## Interactive CLIs: cmd and cmd2 {.code}

The stdlib **`cmd`** class turns `do_<name>` methods into an interactive command
loop; **`cmd2`** (`pip install cmd2`) adds history, tab-completion, argument
parsing, scripting and help for free:

```python
import cmd2


class Shell(cmd2.Cmd):
    prompt = "(app) "

    def do_greet(self, args: cmd2.Statement) -> None:
        """greet [name] — say hello."""
        self.poutput(f"Hello, {args or 'world'}!")


if __name__ == "__main__":
    Shell().cmdloop()
```

::: tip
`cmd2` is ideal for REPL-style admin tools: you get `help`, `history`, `quit`,
command scripts and completion on top of the stdlib `cmd` API.
:::

## Shipping a GUI app {.dense}

A GUI app is still just Python — to hand it to someone without a Python install,
freeze it into a single executable:

```sh
pip install pyinstaller
pyinstaller --onefile --windowed app.py   # -> dist/app(.exe)
```

- `--windowed` suppresses the console window on Windows/macOS.
- Alternatives: **briefcase** (BeeWare, mobile-friendly), **cx_Freeze**.

::: warn
The 2012-era tools for this — **py2exe** — are legacy and Windows-only. Prefer
**PyInstaller**, which is cross-platform and actively maintained.
:::

## Editors and IDEs today {.dense}

::: columns
::: column
### General-purpose
- **VS Code** + the Python & **Pylance** extensions — type-aware completion,
  debugging, notebooks; the most common choice today
- **PyCharm** (JetBrains) — full IDE, refactoring, debugger, test runner
- **IDLE** — the tiny editor bundled with Python; fine for first steps
:::
::: column
### Notebooks & RAD
- **JupyterLab / Jupyter** — interactive notebooks for data and teaching
- **Qt Designer** — visual form designer for Qt/PySide6 UIs
:::
:::

::: warn
The 2012 tooling (PyScripter, SPE, Komodo, Leo; wxGlade / BoaConstructor for
layout) is largely abandoned. The live ecosystem is **VS Code**, **PyCharm**,
**JupyterLab**, and **Qt Designer**.
:::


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


# XVIII. Debugging and profiling

## Beyond `print()` {.dense}

`print()`-debugging works for a quick look, but it does not scale: you edit
code, re-run, read scattered output, then delete the prints. Real tools let you
**stop time** and inspect a running program, or **measure** where it spends it.

::: columns
::: column
### Two questions, two toolboxes
- **"Why is it wrong?"** → a debugger (`pdb`), `logging`, tracebacks
- **"Why is it slow?"** → a profiler (`timeit`, `cProfile`, `py-spy`)
:::
::: column
### The one builtin to remember
```python
def risky(data: list[int]) -> int:
    breakpoint()        # drops into pdb here
    return sum(data) // len(data)
```
`breakpoint()` (Python 3.7+) honors the `PYTHONBREAKPOINT` env var — set it to
`0` to disable every breakpoint in production.
:::
:::

::: tip
Reach for `breakpoint()` instead of `import pdb; pdb.set_trace()` — it is shorter
and configurable.
:::

## The debugger: `pdb` {.dense}

Start a session three ways: `breakpoint()` in the code, `python -m pdb
script.py` to run under the debugger, or **post-mortem** after a crash.

::: columns
::: column
| Command | Action |
|---|---|
| `n` / `next` | run line, step **over** calls |
| `s` / `step` | step **into** a call |
| `c` / `continue` | run until next breakpoint |
| `l` / `list` | show source around the line |
| `p` / `pp` | print / pretty-print an expression |
:::
::: column
| Command | Action |
|---|---|
| `w` / `where` | show the call stack |
| `b <line>` | set a breakpoint |
| `until` | run until a later line |
| `!<stmt>` | execute Python in this frame |
| `q` / `quit` | abort |
:::
:::

```python
import pdb
try:
    main()
except Exception:
    pdb.pm()          # post-mortem: inspect the frame that raised
```

## Diagnostics: the `logging` module {.dense}

`print()` is for program output; **`logging`** is for diagnostics you can filter,
route and silence without editing code.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(name)s %(levelname)s %(message)s",
)
log = logging.getLogger(__name__)      # one logger per module

def charge(amount: float) -> None:
    log.debug("charging %.2f", amount)   # hidden at INFO level
    if amount < 0:
        log.error("negative amount: %.2f", amount)
```

::: columns
::: column
Levels: **DEBUG < INFO < WARNING < ERROR < CRITICAL**. `basicConfig(level=…)`
sets the threshold.
:::
::: column
Why it beats `print`: per-module loggers, levels, timestamps, and output routed
to files/syslog/the network — all configured outside the code.
:::
:::

## Reading errors: tracebacks & friends {.dense}

A **traceback** reads top-to-bottom = outermost → innermost call; the **last**
line is the exception and the line that raised it. Read it bottom-up first.

::: columns
::: column
- `traceback` module — format/print exceptions programmatically
  (`traceback.print_exc()`)
- `faulthandler` — dumps a traceback on a hard crash or hang
  (`python -X faulthandler`)
- `warnings` — non-fatal diagnostics (`warnings.warn(...)`)
:::
::: column
- `assert cond, "msg"` — check invariants during development (stripped by
  `python -O`)
- IDE debuggers — **VS Code** and **PyCharm** wrap `pdb`/`debugpy` with
  breakpoints, watches and variable views
:::
:::

::: tip
Run with **development mode** — `python -X dev` — to surface resource warnings,
extra checks and better diagnostics while you debug.
:::

## Nicer debugging output {.dense}

A few third-party tools make inspection far more readable:

::: columns
::: column
### `rich`
Colorized tracebacks, pretty-printing, tables and a better `repr`:
```python
from rich import print, inspect
print({"user": "ada", "roles": [1, 2]})
inspect(obj, methods=True)
```
:::
::: column
### `icecream`
`ic()` prints the expression **and** its value — no more
`print("x =", x)`:
```python
from icecream import ic
ic(x)             # ic| x: 42
ic(compute(x))    # ic| compute(x): 99
```
:::
:::

::: warn
These are development dependencies — keep them out of production code paths (and
out of your `[project.dependencies]`; put them in a dev group).
:::

## Profiling: measure, don't guess {.dense}

The first rule of optimization is to **find the real hot path** before touching
anything. Start with micro-timing.

::: columns
::: column
### `timeit` — stable micro-benchmarks
```sh
python -m timeit -s "s=list(range(1000))" \
    "sum(s)"
```
It runs the snippet many times and reports the best per-loop time, avoiding
one-shot noise.
:::
::: column
### `time.perf_counter()` — ad hoc
```python
from time import perf_counter

t0 = perf_counter()
result = heavy()
print(f"{perf_counter() - t0:.3f}s")
```
Use the monotonic `perf_counter`, not `time.time()`.
:::
:::

## `cProfile` — the deterministic profiler {.dense}

`cProfile` records every call. Run a whole program and sort by cumulative time:

```sh
python -m cProfile -s cumtime script.py
```

```python
import cProfile, pstats

cProfile.run("main()", "out.prof")
stats = pstats.Stats("out.prof")
stats.sort_stats("tottime").print_stats(10)   # top 10 by own time
```

::: columns
::: column
Key columns: **ncalls**, **tottime** (time *in* the function itself),
**cumtime** (incl. callees).
:::
::: column
Visualize interactively with **snakeviz** (`snakeviz out.prof`) or a flame graph.
:::
:::

## Line & memory profiling {.dense}

When `cProfile` points at a function, zoom in line by line, or chase memory.

::: columns
::: column
### Line timing — `line_profiler`
```python
@profile                 # added by kernprof
def hot(xs: list[int]) -> int:
    return sum(x * x for x in xs)
```
```sh
kernprof -l -v script.py
```
:::
::: column
### Memory
- `tracemalloc` (stdlib) — snapshot and diff allocations
- `memory_profiler` — `@profile` for per-line memory
```python
import tracemalloc
tracemalloc.start()
# ... work ...
print(tracemalloc.get_traced_memory())
```
:::
:::

## Sampling profilers in production {.dense}

Deterministic profilers add overhead and need to *launch* the program. A
**sampling** profiler periodically snapshots the stack — cheap enough to attach
to a live process.

::: columns
::: column
### `py-spy`
```sh
py-spy top --pid 12345        # live, like top
py-spy record -o flame.svg \
    --pid 12345               # flame graph
```
No code changes, no restart; written in Rust, very low overhead.
:::
::: column
### Deterministic vs sampling
- **Deterministic** (`cProfile`): exact call counts, higher overhead, dev use
- **Sampling** (`py-spy`, `scalene`): statistical, tiny overhead, safe in
  production
:::
:::

## The optimization mindset {.dense}

1. **Profile first** — intuition about hot spots is usually wrong.
2. **Fix the hot path** — the function with the real `tottime`, not every
   function.
3. **Algorithm before micro-tweaks** — an $O(n\log n)$ sort beats a hand-tuned
   $O(n^2)$ loop every time.
4. **Lean on fast building blocks** — stdlib C code, `dict`/`set` lookups,
   vectorized **NumPy**, or a compiled extension for true hot loops.
5. **Re-measure** — confirm the change actually helped.

::: tip
"Premature optimization is the root of all evil." Make it correct and clear
first; optimize only what a profiler proves is slow.
:::


# XIX. Compiling, obfuscation and reverse engineering

## Python is already "compiled" — to bytecode {.dense}

Every time CPython runs a module it compiles the source to **bytecode** and
caches it as a `.pyc` file under `__pycache__/`.

```sh
python -m py_compile mymodule.py          # one file  -> __pycache__/mymodule.cpython-312.pyc
python -m compileall .                     # a whole tree
```

- A `.pyc` starts with a 4-byte **magic number** tied to the exact CPython
  version, then a bit field, a timestamp (or source hash), and the marshalled
  code object.
- This bytecode is **portable across OSes** but **version-locked**: a 3.12
  `.pyc` will not load on 3.11 or 3.13.

::: warn
Bytecode is **not native code and not a secret**. Shipping `.pyc` files (or a
"compiled" bundle) hides nothing on its own — the next slides show why.
:::

## Freezing to a self-contained executable {.dense}

"Freezers" bundle the **interpreter + standard library + your `.pyc`** into one
distributable, so end users need no Python install.

::: columns
::: column
- **PyInstaller** — the most common; `--onefile` for a single binary
- **cx_Freeze** — cross-platform, `setup.py`-driven
- **py2app** (macOS), **py2exe** (Windows, legacy)
:::
::: column
```sh
pip install pyinstaller
pyinstaller --onefile app.py
# -> dist/app  (or dist/app.exe)
```
:::
:::

::: warn
A frozen app still contains your **bytecode**, just packed inside the archive.
Tools like `pyinstxtractor` unpack it back to `.pyc`, which then feeds a
decompiler. Freezing is for **distribution**, not protection.
:::

## True compilation to native code {.dense}

To get real speed-ups — and genuinely harder-to-reverse binaries — compile
Python down to C / machine code.

| Tool | What it does | Output |
|---|---|---|
| **Nuitka** | whole-program compiler, source → C → native | standalone binary |
| **Cython** | typed superset of Python → C extension | `.so` / `.pyd` |
| **mypyc** | compiles type-annotated modules (used by `mypy`, `black`) | C extension |

```sh
pip install nuitka
python -m nuitka --onefile app.py        # native executable, no .pyc inside
```

::: tip
Native compilation is the only option here that both **speeds up** the code and
removes the easily-decompiled bytecode — at the cost of longer builds and some
compatibility caveats (C toolchain, dynamic features).
:::

## Obfuscation — tools and techniques {.dense}

Obfuscation transforms working code into an equivalent form that is harder to
read, while still running on a stock interpreter.

- **PyArmor** — the de-facto tool: encrypts code objects, wraps functions, binds
  to a machine/expiry, and loads via a small runtime.
- Common transforms: **renaming** locals/identifiers, **string / constant
  encryption**, stripping **docstrings** and comments, marshalling or encrypting
  the `.pyc`, control-flow mangling.

```sh
pip install pyarmor
pyarmor gen app.py          # -> dist/app.py + pyarmor_runtime/
```

::: tip
Legitimate uses: raise the effort for casual copying, enforce a license window,
protect an embedded key *long enough to rotate it* — not forever.
:::

## Obfuscation — the honest limitation {.dense}

::: warn
Obfuscation **raises the bar; it does not protect code.** Anything that runs on a
machine you do not control can be recovered: the interpreter must ultimately see
plaintext bytecode to execute it, and that moment can be captured.
:::

If you genuinely must protect logic or secrets, the real options are:

::: columns
::: column
- **Server-side execution** — keep the valuable logic behind an **API**; ship
  only a thin client. The only reliable answer.
- **Licensing / signing** — legal + technical deterrents, not secrecy.
:::
::: column
- **Native compilation** — **Nuitka** / **Cython** removes the trivially
  decompiled bytecode (still reversible by a skilled analyst, just far harder).
- **Hardware / enclave** signing for high-value cases.
:::
:::

## Reverse engineering — the `dis` module {.code}

The standard library disassembles Python to bytecode — the first tool for
understanding (or reversing) behavior.

```python
import dis

def add_tax(price: float, rate: float) -> float:
    return price * (1 + rate)

dis.dis(add_tax)
```

```text
  LOAD_FAST                price
  LOAD_CONST               1
  LOAD_FAST                rate
  BINARY_OP                0 (+)
  BINARY_OP                5 (*)
  RETURN_VALUE
```

Each function carries a **code object** (`add_tax.__code__`) with `co_code`
(raw bytes), `co_consts`, `co_varnames`, `co_names` — everything a decompiler
needs to reconstruct logic.

## Reverse engineering — decompilers (.pyc → .py) {.dense}

A decompiler rebuilds readable `.py` source from bytecode.

| Tool | Language | Coverage |
|---|---|---|
| **uncompyle6** | Python | solid up to ~3.8 |
| **decompyle3** | Python | 3.7–3.8 |
| **pycdc** (Decompyle++) | C++ | broad, incl. newer versions, less perfect |

```sh
pip install uncompyle6
uncompyle6 __pycache__/mymodule.cpython-38.pyc > recovered.py
```

::: tip
Newer CPython is **harder** to decompile: opcodes change every release, and
**3.11+ adaptive specialization / inlined caches** reshaped the bytecode, so
mature decompilers lag the latest versions — often only partial recovery.
:::

## Takeaways and ethics {.dense}

::: columns
::: column
**What actually happens**

- Shipped Python is **recoverable by design** — `.pyc` → decompiler → `.py`.
- Freezing and obfuscation slow an attacker; they do not stop one.
- Native compilation and server-side logic are the only strong options.
:::
::: column
**The recovery workflow**

1. Extract `.pyc` (from the app bundle / `__pycache__`)
2. Run a decompiler (uncompyle6, pycdc)
3. Read the `dis` output where decompilation fails
:::
:::

::: warn
Reverse-engineer only **your own code**, code you are **authorized** to analyze,
or where the **license and law** permit it. Respect software licenses and local
regulations.
:::


# Glossary

## Glossary 1/5 {.tight}

| Term | Meaning |
|---|---|
| Interpreter | Reads and executes Python, compiling source to bytecode then running it |
| Bytecode | Portable low-level instructions (`.pyc` in `__pycache__`) run by the VM |
| CPython | The reference implementation of Python, written in C |
| PyPy | Alternative implementation with a JIT, often much faster for pure Python |
| PVM | Python Virtual Machine — the CPython loop that executes bytecode |
| REPL | Read–Eval–Print Loop: the interactive prompt (`python3`) |
| PEP | Python Enhancement Proposal — a design document for the language |
| PyPI | The Python Package Index (pypi.org) of third-party packages |
| pip | The standard package installer (`pip install …`) |

## Glossary 2/5 {.tight}

| Term | Meaning |
|---|---|
| venv | Stdlib tool creating an isolated per-project virtual environment |
| Virtual environment | A self-contained Python + packages dir, isolated from the system |
| Poetry | Dependency & packaging manager using `pyproject.toml` + a lockfile |
| Module | A single `.py` file importable as a namespace |
| Package | A directory of modules (`__init__.py`, or a namespace package) |
| Namespace | A mapping from names to objects (module/class/instance `__dict__`) |
| LEGB rule | Name-lookup order: Local → Enclosing → Global → Built-in |
| Duck typing | Behavior matters, not the declared type |
| Type hint | Optional type annotation (PEP 484), checked by tools not at runtime |

## Glossary 3/5 {.tight}

| Term | Meaning |
|---|---|
| mypy | A static type checker that verifies hints without running the code |
| Dataclass | `@dataclass` auto-generates `__init__`/`__repr__`/`__eq__` |
| Decorator | A callable wrapping another function/class, applied with `@name` |
| Generator | A `yield` function that produces values lazily, one at a time |
| Iterator | An object with `__next__`; produced from an iterable by `iter()` |
| Iterable | Anything you can loop over (has `__iter__`): list, str, dict… |
| Comprehension | Compact expression building a list/dict/set from an iterable |
| Closure | A nested function capturing variables from its enclosing scope |
| GIL | Global Interpreter Lock: one thread runs Python bytecode at a time |

## Glossary 4/5 {.tight}

| Term | Meaning |
|---|---|
| Thread | A unit of concurrent execution in a process (`threading.Thread`) |
| Coroutine | A function defined with `async def`, suspended/resumed with `await` |
| async / await | Syntax for cooperative, single-threaded concurrency via `asyncio` |
| Context manager | `with`-usable object guaranteeing cleanup (`__enter__`/`__exit__`) |
| Dunder / magic method | A double-underscore method: `__init__`, `__str__`, `__add__` |
| MRO | Method Resolution Order — the C3 order `super()` follows |
| Metaclass | The class of a class; controls class creation (`type` by default) |
| Docstring | String documenting a module/class/function (PEP 257), via `__doc__` |
| f-string | Formatted string literal: `f"{value:.2f}"` (PEP 498) |

## Glossary 5/5 {.tight}

| Term | Meaning |
|---|---|
| Walrus operator | `:=`, assignment inside an expression (PEP 572) |
| Slicing | Extracting a sub-sequence: `seq[start:stop:step]` |
| Mutable vs immutable | Changeable in place (list/dict/set) vs not (int/str/tuple) |
| list / dict / set / tuple | Sequence / key–value map / unique set / immutable record |
| lambda | A small anonymous function: `lambda x: x + 1` |
| `*args` / `**kwargs` | Collect extra positional / keyword arguments (tuple / dict) |
| Truthiness | Implicit bool of an object (`0`, `""`, `[]`, `None` are falsy) |
| EAFP | "Easier to Ask Forgiveness than Permission" — try/except over pre-checks |

# References

## Further reading 1/2 — official & tools {.dense}

::: columns
::: column
### Official documentation
- Python docs — <https://docs.python.org/3/>
- The Tutorial — <https://docs.python.org/3/tutorial/>
- Language & Library Reference — <https://docs.python.org/3/reference/>
- `typing` — <https://docs.python.org/3/library/typing.html>
- PEP index — <https://peps.python.org/>
  - PEP 8 (style), PEP 20 (Zen), PEP 257 (docstrings)
  - PEP 484 (type hints), PEP 557 (dataclasses), PEP 621 (`pyproject`)
:::
::: column
### Tooling
- pip — <https://pip.pypa.io/>
- venv — <https://docs.python.org/3/library/venv.html>
- Poetry — <https://python-poetry.org/>
- uv — <https://docs.astral.sh/uv/>
- ruff — <https://docs.astral.sh/ruff/>
- black — <https://black.readthedocs.io/>
- mypy — <https://mypy-lang.org/> · pyright — <https://microsoft.github.io/pyright/>
- pytest — <https://docs.pytest.org/>
- PyInstaller — <https://pyinstaller.org/>
:::
:::

## Further reading 2/2 — books & learning {.dense}

::: columns
::: column
### Books
- *Fluent Python*, 2nd ed. — Luciano Ramalho
- *Python Crash Course*, 3rd ed. — Eric Matthes
- *Effective Python*, 2nd ed. — Brett Slatkin
- *Automate the Boring Stuff with Python* — Al Sweigart
  (free online: <https://automatetheboringstuff.com/>)
:::
::: column
### Learning online
- Real Python — <https://realpython.com/>
- The official Tutorial — <https://docs.python.org/3/tutorial/>
- PyPI (find packages) — <https://pypi.org/>
- `python.org` community & news — <https://www.python.org/>
:::
:::

::: tip
Keep the official docs and the PEP index one click away: they are the authoritative,
version-accurate source as Python keeps evolving.
:::

## Thank you {.shot}

::: center
**Questions?**

Thierry GAYET — after the original course by Bruno NORMAND

The source of this edition is the Markdown deck in `slides/`.
:::

## License and credits {.dense}

- Original course *"Formation Python"* by **Bruno NORMAND** (2012, Python 2.7 / 3.2 era).
- This edition translates the course into **US technical English** and **modernizes it to
  Python 3.12+**: every Python 2 idiom has been replaced — the `print` statement,
  `raw_input`, `xrange`, `dict.has_key`, old-style `class C(object)` declarations and
  `%`-only string formatting.
- It also **adds coverage** that did not exist (or was marginal) in 2012: **type hints**
  and static checking, **virtual environments**, **Poetry**, the **PEPs**, **dataclasses**,
  **`match`/`case`**, **`asyncio`**, `pathlib`, `subprocess.run`, `concurrent.futures`,
  and modern tooling (`ruff`, `black`, `mypy`, `pytest`, PyInstaller).
- Source of this edition: the Markdown deck in `slides/` and the build script
  `slides/build-slides.sh` (see the repository `README.md`).

::: credit
Original material © Bruno NORMAND. This revised, translated and modernized edition is
distributed for educational use; review the original author's rights before any public
redistribution.
:::
