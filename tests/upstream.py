"""Verify the offline source snapshots against their pinned file manifests."""
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "components/upstream"
repos = json.loads((root / "manifest.json").read_text(encoding="utf8"))
assert len(repos) == 13
for name, spec in repos.items():
    folder = root / name
    assert len(spec["revision"]) == 40 and list(folder.glob("LICENSE*")), name
    rows = (root / f"{name}.sha256").read_text(encoding="utf8").splitlines()
    assert len(rows) == spec["files"]
    for row in rows:
        digest, path = row.split("  ", 1)
        file = folder / path
        assert file.is_file() and sha256(file.read_bytes()).hexdigest() == digest, file
    print(name, len(rows))
