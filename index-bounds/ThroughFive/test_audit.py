# SPDX-License-Identifier: MIT
"""Optional mutation tests for the separately compiled check_layouts executable."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys


def check(binary, filename):
    rows = filename.read_text(encoding="ascii").splitlines()
    if not rows:
        raise ValueError("empty layout list")

    with TemporaryDirectory() as temp:
        path = Path(temp) / "audit.txt"

        def trial(tag, data, message=""):
            path.write_text("\n".join(data) + "\n", encoding="ascii")
            process = run([str(binary), str(path)], capture_output=True, text=True)
            if message:
                if process.returncode == 0 or message not in process.stderr:
                    raise RuntimeError((tag, process.returncode, process.stderr))
            elif process.returncode or "Verified 15398 layout orbits and 189770 root masks." not in process.stdout:
                raise RuntimeError((tag, process.returncode, process.stdout, process.stderr))
            print(tag, "OK")

        trial("complete list", rows)
        trial("reversed representatives", list(reversed(rows)))
        trial("omitted orbit", rows[1:], "orbit expansion differs")
        base = next(line for line in rows if line.startswith("- "))
        _, *words = base.split()
        twin = "- " + " ".join("".join(sorted(word.translate(str.maketrans("01", "10"))))
                               for word in reversed(words))
        trial("repeated orbit after relabeling", [base, twin] + rows, "input repeats an orbit")
        trial("nonmatching crossing", ["0809 012"] + rows, "wrong crossing representative")
        trial("repeated label on triple", ["- 002 134 6789 1234556789"] + rows, "triple test")
        trial("suppressible two-piece", ["- 08 011223344556677899"] + rows, "suppressible")
        trial("disconnected boundary", ["- 001122334455 66778899"] + rows,
              "fails a switch or cut test")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python test_audit.py CHECK_LAYOUTS_BINARY LAYOUTS_FILE")
    check(Path(sys.argv[1]).resolve(strict=True), Path(sys.argv[2]).resolve(strict=True))
