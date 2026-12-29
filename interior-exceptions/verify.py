# SPDX-License-Identifier: MIT
"""Verify the supplied manifest, then run the finite checks in new processes."""
from pathlib import Path
from hashlib import sha256
from argparse import ArgumentParser
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = ("Centers.py", "Exact.py", "Assembly.py", "ShallowTwo.py", "CheckFive.py", "CheckDeep.py",
           "HardFive.py", "RingSnarks.py", "Cube36.py", "ObstructionCheck.py",
           "R32.py", "Remainder.py", "Twisted.py", "Joint.py", "Frontier.py")


def hashes():
    rows = (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    seen = set()
    for line in rows:
        digest, name = line.split("  ", 1)
        assert name not in seen and Path(name).name == name
        seen.add(name)
        assert sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    assert set(SCRIPTS) | {"Witness194.txt", "InteriorExceptions.pdf", "InteriorExceptions.tex",
                               "Five166.txt", "Twisted290.txt", "Cube36.txt", "Ring162.txt", "Joint398.txt","CoreWords.txt","Sharp398.txt"} <= seen
    print("File checks passed:", len(seen), flush=True)


if __name__ == "__main__":
    if not __debug__ or sys.version_info < (3,10):
        raise SystemExit("Use Python 3.10+ with assertions enabled.")
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--hashes-only", action="store_true")
    group.add_argument("--tests-only", action="store_true", help="skip the file manifest on an edited copy")
    parser.add_argument("--full", action="store_true", help="extend the five-contact enumeration through order 21")
    args = parser.parse_args()
    if not args.tests_only:
        hashes()
    if not args.hashes_only:
        for script in SCRIPTS:
            print("\n==", script, "==", flush=True)
            more = ["--last","10"] if args.full and script=="CheckFive.py" else []
            subprocess.run([sys.executable, "-B", script]+more, cwd=HERE, check=True)
        print("All finite checks passed.")
