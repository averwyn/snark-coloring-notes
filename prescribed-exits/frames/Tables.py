"""Check optional two-terminal lower relations against the ordinary rows."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
basis = []
for line in Path(__file__).with_name("basis.txt").read_text().splitlines():
    tag, size, *row = map(int, line.split())
    if tag == 13:
        basis.append(row)
assert len(basis) == 74
assert len(sys.argv)>1, "Pass paths to one or more two-terminal tables"
for path in sys.argv[1:]:
    lines = Path(path).read_text().splitlines()
    assert lines
    for line in lines:
        flag, name, size, *cols = line.split()
        r = list(map(int, cols))
        assert len(r) == 22 and all(0 <= x < 2**22 for x in r)
        assert sum(x.bit_count() for x in r) == int(size)
        assert any(all(not (x & ~y) for x, y in zip(v,r)) for v in basis), name
    print(Path(path).name, len(lines), "covered")
