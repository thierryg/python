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
