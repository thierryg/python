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
