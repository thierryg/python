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
