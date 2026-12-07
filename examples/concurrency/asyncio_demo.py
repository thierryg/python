"""asyncio: cooperative concurrency with async/await (PEP 492)."""
from __future__ import annotations
import asyncio


async def worker(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done in {delay}s"


async def main() -> None:
    results = await asyncio.gather(
        worker("a", 0.1),
        worker("b", 0.05),
        worker("c", 0.08),
    )
    for r in results:
        print(r)


if __name__ == "__main__":
    asyncio.run(main())
