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
