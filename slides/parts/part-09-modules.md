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
