# XVIII. Debugging and profiling

## Beyond `print()` {.dense}

`print()`-debugging works for a quick look, but it does not scale: you edit
code, re-run, read scattered output, then delete the prints. Real tools let you
**stop time** and inspect a running program, or **measure** where it spends it.

::: columns
::: column
### Two questions, two toolboxes
- **"Why is it wrong?"** → a debugger (`pdb`), `logging`, tracebacks
- **"Why is it slow?"** → a profiler (`timeit`, `cProfile`, `py-spy`)
:::
::: column
### The one builtin to remember
```python
def risky(data: list[int]) -> int:
    breakpoint()        # drops into pdb here
    return sum(data) // len(data)
```
`breakpoint()` (Python 3.7+) honors the `PYTHONBREAKPOINT` env var — set it to
`0` to disable every breakpoint in production.
:::
:::

::: tip
Reach for `breakpoint()` instead of `import pdb; pdb.set_trace()` — it is shorter
and configurable.
:::

## The debugger: `pdb` {.dense}

Start a session three ways: `breakpoint()` in the code, `python -m pdb
script.py` to run under the debugger, or **post-mortem** after a crash.

::: columns
::: column
| Command | Action |
|---|---|
| `n` / `next` | run line, step **over** calls |
| `s` / `step` | step **into** a call |
| `c` / `continue` | run until next breakpoint |
| `l` / `list` | show source around the line |
| `p` / `pp` | print / pretty-print an expression |
:::
::: column
| Command | Action |
|---|---|
| `w` / `where` | show the call stack |
| `b <line>` | set a breakpoint |
| `until` | run until a later line |
| `!<stmt>` | execute Python in this frame |
| `q` / `quit` | abort |
:::
:::

```python
import pdb
try:
    main()
except Exception:
    pdb.pm()          # post-mortem: inspect the frame that raised
```

## Diagnostics: the `logging` module {.dense}

`print()` is for program output; **`logging`** is for diagnostics you can filter,
route and silence without editing code.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(name)s %(levelname)s %(message)s",
)
log = logging.getLogger(__name__)      # one logger per module

def charge(amount: float) -> None:
    log.debug("charging %.2f", amount)   # hidden at INFO level
    if amount < 0:
        log.error("negative amount: %.2f", amount)
```

::: columns
::: column
Levels: **DEBUG < INFO < WARNING < ERROR < CRITICAL**. `basicConfig(level=…)`
sets the threshold.
:::
::: column
Why it beats `print`: per-module loggers, levels, timestamps, and output routed
to files/syslog/the network — all configured outside the code.
:::
:::

## Reading errors: tracebacks & friends {.dense}

A **traceback** reads top-to-bottom = outermost → innermost call; the **last**
line is the exception and the line that raised it. Read it bottom-up first.

::: columns
::: column
- `traceback` module — format/print exceptions programmatically
  (`traceback.print_exc()`)
- `faulthandler` — dumps a traceback on a hard crash or hang
  (`python -X faulthandler`)
- `warnings` — non-fatal diagnostics (`warnings.warn(...)`)
:::
::: column
- `assert cond, "msg"` — check invariants during development (stripped by
  `python -O`)
- IDE debuggers — **VS Code** and **PyCharm** wrap `pdb`/`debugpy` with
  breakpoints, watches and variable views
:::
:::

::: tip
Run with **development mode** — `python -X dev` — to surface resource warnings,
extra checks and better diagnostics while you debug.
:::

## Nicer debugging output {.dense}

A few third-party tools make inspection far more readable:

::: columns
::: column
### `rich`
Colorized tracebacks, pretty-printing, tables and a better `repr`:
```python
from rich import print, inspect
print({"user": "ada", "roles": [1, 2]})
inspect(obj, methods=True)
```
:::
::: column
### `icecream`
`ic()` prints the expression **and** its value — no more
`print("x =", x)`:
```python
from icecream import ic
ic(x)             # ic| x: 42
ic(compute(x))    # ic| compute(x): 99
```
:::
:::

::: warn
These are development dependencies — keep them out of production code paths (and
out of your `[project.dependencies]`; put them in a dev group).
:::

## Profiling: measure, don't guess {.dense}

The first rule of optimization is to **find the real hot path** before touching
anything. Start with micro-timing.

::: columns
::: column
### `timeit` — stable micro-benchmarks
```sh
python -m timeit -s "s=list(range(1000))" \
    "sum(s)"
```
It runs the snippet many times and reports the best per-loop time, avoiding
one-shot noise.
:::
::: column
### `time.perf_counter()` — ad hoc
```python
from time import perf_counter

t0 = perf_counter()
result = heavy()
print(f"{perf_counter() - t0:.3f}s")
```
Use the monotonic `perf_counter`, not `time.time()`.
:::
:::

## `cProfile` — the deterministic profiler {.dense}

`cProfile` records every call. Run a whole program and sort by cumulative time:

```sh
python -m cProfile -s cumtime script.py
```

```python
import cProfile, pstats

cProfile.run("main()", "out.prof")
stats = pstats.Stats("out.prof")
stats.sort_stats("tottime").print_stats(10)   # top 10 by own time
```

::: columns
::: column
Key columns: **ncalls**, **tottime** (time *in* the function itself),
**cumtime** (incl. callees).
:::
::: column
Visualize interactively with **snakeviz** (`snakeviz out.prof`) or a flame graph.
:::
:::

## Line & memory profiling {.dense}

When `cProfile` points at a function, zoom in line by line, or chase memory.

::: columns
::: column
### Line timing — `line_profiler`
```python
@profile                 # added by kernprof
def hot(xs: list[int]) -> int:
    return sum(x * x for x in xs)
```
```sh
kernprof -l -v script.py
```
:::
::: column
### Memory
- `tracemalloc` (stdlib) — snapshot and diff allocations
- `memory_profiler` — `@profile` for per-line memory
```python
import tracemalloc
tracemalloc.start()
# ... work ...
print(tracemalloc.get_traced_memory())
```
:::
:::

## Sampling profilers in production {.dense}

Deterministic profilers add overhead and need to *launch* the program. A
**sampling** profiler periodically snapshots the stack — cheap enough to attach
to a live process.

::: columns
::: column
### `py-spy`
```sh
py-spy top --pid 12345        # live, like top
py-spy record -o flame.svg \
    --pid 12345               # flame graph
```
No code changes, no restart; written in Rust, very low overhead.
:::
::: column
### Deterministic vs sampling
- **Deterministic** (`cProfile`): exact call counts, higher overhead, dev use
- **Sampling** (`py-spy`, `scalene`): statistical, tiny overhead, safe in
  production
:::
:::

## The optimization mindset {.dense}

1. **Profile first** — intuition about hot spots is usually wrong.
2. **Fix the hot path** — the function with the real `tottime`, not every
   function.
3. **Algorithm before micro-tweaks** — an $O(n\log n)$ sort beats a hand-tuned
   $O(n^2)$ loop every time.
4. **Lean on fast building blocks** — stdlib C code, `dict`/`set` lookups,
   vectorized **NumPy**, or a compiled extension for true hot loops.
5. **Re-measure** — confirm the change actually helped.

::: tip
"Premature optimization is the root of all evil." Make it correct and clear
first; optimize only what a profiler proves is slow.
:::
