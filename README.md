# Python 3 — a technical introduction

The *"Formation Python"* course by **Bruno NORMAND** (2012, Python 2.7 / 3.2 era),
**translated into US technical English** and **modernized to Python 3.12+**: a
slide deck written in Markdown, a script that builds it into a 16:9 PDF, the
diagrams, and a set of runnable example scripts.

What was updated from the original:

- every slide **translated into US technical English**;
- **every example updated to Python 3.12+** — the Python 2 idioms are gone
  (`print` statement → `print()`, `raw_input` → `input`, `xrange` → `range`,
  `dict.has_key` → `k in d`, `long`/`L`, old-style `class C(object)`,
  `%`-formatting → **f-strings**, `raise X, "msg"` → `raise X("msg")`);
- added coverage the 2012 course predates: **type hints & static typing**
  (`mypy`), **virtual environments**, **Poetry** and modern packaging, the
  **PEPs**, **dataclasses**, **`match`/`case`**, `asyncio`, `pathlib`,
  `concurrent.futures`, and today's tooling (`ruff`, `black`, `pytest`);
- **Graphviz diagrams** rendered at build time — the bytecode pipeline, the
  version history, the LEGB scope rule, the MRO/`super()` diamond, the object
  model, and the exception-handling flow;
- a **glossary** and **references** section, and runnable scripts under
  `examples/`.

## Contents

| Path | What it is |
|---|---|
| `slides/python-slides.md` | **Source** of the deck (pandoc Markdown) |
| `slides/python-slides.pdf` | Built deck (16:9) |
| `slides/parts/` | The deck split into sections (assembled into the source above) |
| `slides/build-slides.sh` | Markdown → HTML → PDF build script (pandoc + Chrome) |
| `slides/theme.css` | Slide layout and styles |
| `slides/diagrams/*.dot` | Graphviz diagrams, rendered to SVG at build time |
| `examples/` | Runnable Python 3 example scripts, grouped by topic |
| `fr/` | The original French PDF, kept for reference |

## Outline

1. **Introduction** — what Python is, history, how it runs (bytecode, CPython)
2. **Installation & tooling** — interpreter, `venv`, `pip`, Poetry, the PEPs
3. **Language basics** — comments, numbers, variables, I/O, f-strings
4. **Data structures** — str, list, tuple, dict, set, comprehensions
5. **Control flow** — `if`/`while`/`for`, `match`/`case`, comprehensions
6. **Exception handling** — `try`/`except`/`else`/`finally`, context managers
7. **Functions** — arguments, `*args`/`**kwargs`, type hints, decorators
8. **Scope** — the LEGB rule, `global`, `nonlocal`
9. **Modules & packages** — `import`, `__main__`, packaging
10. **Files & I/O** — `open`, `with`, `pathlib`, JSON/CSV
11. **Object-oriented programming** — classes, dunders, inheritance, dataclasses
12. **Regular expressions** — the `re` module
13. **Subprocesses & concurrency** — `subprocess`, threads, `asyncio`, the GIL
14. **Graphical user interfaces** — Tkinter, Qt, the modern landscape
15. **Style, typing & tooling** — PEP 8, `ruff`, `mypy`, `pytest`, the Zen of Python

## Building the slides

Requirements: `pandoc` (≥ 2.9), `graphviz` (`dot`), `fonts-dejavu`, and Google
Chrome / Chromium.

```sh
sudo apt install pandoc graphviz fonts-dejavu chromium   # Debian/Ubuntu
make                 # -> slides/python-slides.pdf
```

`make` runs `slides/build-slides.sh`, which renders the Graphviz diagrams, builds
the PDF, and reports every slide whose content does not fit the page. Slide syntax
(`## Title {.dense}`, `::: columns`, `::: tip`, …) is documented at the top of
`slides/build-slides.sh`.

## Running the examples

The example scripts need only a recent **Python 3** (3.10+ for `match`/`case`):

```sh
python3 examples/basics/fstrings.py
```

Each `examples/<topic>/` directory groups short, self-contained scripts that
mirror the deck. See `examples/README.md` for the index.

## Credits and license

- Original course *"Formation Python"* © **Bruno NORMAND** (2012).
- This edition translates it into US technical English and modernizes every
  example to Python 3.12+. See the closing slides for details.
