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
