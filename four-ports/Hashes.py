# SPDX-License-Identifier: MIT
from hashlib import sha256
from pathlib import Path

here = Path(__file__).resolve().parent
rows = (here/"SHA256SUMS").read_text(encoding="ascii").splitlines()
for row in rows:
    digest, name = row.split("  ")
    if (Path(name).name != name and name != "SmallPorts/SHA256SUMS") or sha256((here/name).read_bytes()).hexdigest() != digest:
        raise SystemExit("checksum mismatch for "+name)
print(len(rows), "files verified")

