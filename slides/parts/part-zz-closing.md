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
