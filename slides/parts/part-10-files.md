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
