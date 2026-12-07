# Examples

Short, self-contained **Python 3** scripts that mirror the deck, grouped by
topic. They need only a recent interpreter (3.10+ for `match`/`case`); no
third-party package except the testing example.

```sh
python3 examples/basics/fstrings.py
```

| Path | Shows |
|---|---|
| `basics/fstrings.py` | f-string formatting (PEP 498) |
| `basics/numbers.py` | true vs floor division, big ints, bases, complex |
| `basics/dis_bytecode.py` | disassembling to CPython bytecode (`dis`) |
| `datastructures/comprehensions.py` | list/dict/set comprehensions, generator expr |
| `datastructures/collections_demo.py` | `Counter`, `defaultdict`, `deque` |
| `controlflow/match_demo.py` | structural pattern matching (`match`/`case`) |
| `exceptions/context_manager.py` | writing a context manager (`@contextmanager`) |
| `functions/decorators.py` | decorators + `functools.cache`/`wraps` |
| `functions/typing_demo.py` | type hints (PEP 484) |
| `oop/vector.py` | operator overloading via dunder methods |
| `oop/dataclass_demo.py` | dataclasses with typed fields (PEP 557) |
| `oop/inheritance_mro.py` | cooperative `super()` and the C3 MRO |
| `design_patterns/strategy.py` | Strategy as a first-class function |
| `design_patterns/observer.py` | Observer with plain callbacks |
| `regex/regex_demo.py` | `re`: named groups, `findall`, `sub` |
| `concurrency/futures_demo.py` | `ThreadPoolExecutor` for I/O-bound work |
| `concurrency/asyncio_demo.py` | `async`/`await` with `asyncio.gather` |
| `concurrency/threadsafe.py` | thread-safe patterns: the race, `Lock`, `Queue` |
| `files/pathlib_json.py` | `pathlib` + `json` round-trip |
| `testing/mathutils.py` + `testing/test_mathutils.py` | `pytest` tests (`pip install pytest`, then `pytest examples/testing`) |

All scripts except the `pytest` suite are **run-verified** on Python 3 (they
execute cleanly and print their results). The `pytest` suite is syntax-verified;
run it after `pip install pytest`.
