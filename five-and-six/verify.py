# SPDX-License-Identifier: MIT
"""Check the archive manifest and run finite tests. Only --sat uses python-sat."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = ("Examples.py", "Switch.py", "Local.py", "Audit.py")


def hashes():
    names = set()
    for row in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = row.split("  ", 1)
        assert Path(name).name == name and name not in names
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name
        names.add(name)
    assert set(SCRIPTS) | {"FiveAndSix.pdf", "FiveAndSix.tex", "Affine.py", "Cycles.py", "Six.py",
                           "Witness120.txt", "Packing120.txt", "Reproduction.txt", "Proof-map.md",
                           "Progress.md", "README.md", "verify.py", "LICENSE-MIT", "LICENSE.md",
                           "CITATION.cff", "Local16.txt", "Sat.txt"} <= names
    print("File checks passed:", len(names), flush=True)


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--hashes-only", action="store_true")
    options.add_argument("--tests-only", action="store_true")
    parser.add_argument("--sat", action="store_true", help="run the optional SAT audit")
    parser.add_argument("--full", action="store_true", help="test local orders through 16 instead of 14")
    args = parser.parse_args()
    if not args.tests_only:
        hashes()
    if not args.hashes_only:
        for script in SCRIPTS:
            more = []
            if script == "Local.py" and args.full:
                more += ["--order", "16"]
            if script == "Audit.py" and args.sat:
                more += ["--sat"]
            print("\n==", script, *more, "==", flush=True)
            subprocess.run([sys.executable, "-B", script] + more, cwd=HERE, check=True)
        print("All requested finite checks passed.")

