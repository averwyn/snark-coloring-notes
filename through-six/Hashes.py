# SPDX-License-Identifier: MIT
from hashlib import sha256
from pathlib import Path,PurePosixPath

root=Path(__file__).resolve().parent
seen=set()
for line in (root/"SHA256SUMS").read_text(encoding="ascii").splitlines():
    value,name=line.split("  ")
    path=PurePosixPath(name)
    if name in seen or path.is_absolute() or ".." in path.parts or "\\" in name or ":" in name:
        raise SystemExit("Malformed file record")
    target=(root/path).resolve()
    if root not in target.parents or sha256(target.read_bytes()).hexdigest()!=value:
        raise SystemExit(f"Checksum mismatch for {name}")
    seen.add(name)
print(len(seen),"records verified")
