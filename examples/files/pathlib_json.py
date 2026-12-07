"""pathlib + json: the modern way to read and write files."""
from __future__ import annotations
import json
import tempfile
from pathlib import Path

data = {"name": "python", "version": 3.12, "tags": ["clear", "fast"]}

tmp = Path(tempfile.mkdtemp()) / "config.json"
tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")

loaded = json.loads(tmp.read_text(encoding="utf-8"))
print(loaded["tags"])
print("exists:", tmp.exists(), "| size:", tmp.stat().st_size, "bytes")
