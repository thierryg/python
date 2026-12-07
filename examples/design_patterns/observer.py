"""Observer pattern with plain callbacks."""
from __future__ import annotations
from collections.abc import Callable

Observer = Callable[[str], None]


class Subject:
    def __init__(self) -> None:
        self._observers: list[Observer] = []

    def subscribe(self, obs: Observer) -> None:
        self._observers.append(obs)

    def notify(self, event: str) -> None:
        for obs in self._observers:
            obs(event)


if __name__ == "__main__":
    s = Subject()
    s.subscribe(lambda e: print(f"logger: {e}"))
    s.subscribe(lambda e: print(f"mailer: {e}"))
    s.notify("user signed up")
