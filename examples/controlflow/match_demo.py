"""Structural pattern matching (match/case, PEP 634, Python 3.10+)."""
from __future__ import annotations


def describe(command: object) -> str:
    match command:
        case "quit":
            return "exit"
        case ("move", int(dx), int(dy)):
            return f"move by ({dx}, {dy})"
        case {"action": action, "target": target}:
            return f"{action} -> {target}"
        case [first, *rest]:
            return f"list head={first} tail={rest}"
        case _:
            return "unknown"


if __name__ == "__main__":
    print(describe("quit"))
    print(describe(("move", 3, -2)))
    print(describe({"action": "open", "target": "door"}))
    print(describe([1, 2, 3]))
