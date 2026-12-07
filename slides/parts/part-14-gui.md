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
