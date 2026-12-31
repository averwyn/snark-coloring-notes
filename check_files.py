"""Check the byte-level manifests for the archived supplements."""
from hashlib import sha256
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
FOLDERS = (
    "independent-sets", "short-paths", "five-vertex-families",
    "capacities", "mixed-edges", "joint-extension", "prescribed-exits",
    "exit-states", "exit-capacities", "double-saturation", "one-odd-edge",
    "repeated-contacts", "fixed-contacts", "after-exit", "index-bounds",
    "beyond-endpoints", "interior-exceptions", "unified-selection",
    "through-six", "mixed-leaves", "three-changes", "five-and-six",
    "small-ports", "four-ports", "four-ports/SmallPorts",
)

def check_folder(folder):
    entries = (folder / "SHA256SUMS").read_text(encoding="utf-8-sig").splitlines()
    seen = set()
    for entry in entries:
        digest, name = entry.split("  ", 1)
        path = (folder / PurePosixPath(name)).resolve()
        if path in seen or folder not in path.parents:
            raise ValueError(f"Invalid entry in {folder.name}: {name}")
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum mismatch: {folder.name}/{name}")
        seen.add(path)
    print(f"{folder.name}: {len(seen)} files checked")
    return len(seen)

if __name__ == "__main__":
    count = sum(check_folder(ROOT / name) for name in FOLDERS)
    print(f"Verified {count} files across {len(FOLDERS)} manifests.")
