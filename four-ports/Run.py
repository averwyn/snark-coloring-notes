# SPDX-License-Identifier: MIT
"""Recheck the companion results, four-position table proof, and two examples."""
from pathlib import Path
import sys
import subprocess

if not __debug__:
    raise RuntimeError("Run without -O")

here=Path(__file__).resolve().parent

def execute(script,folder=here):
    print("Running", (folder / script).relative_to(here).as_posix(), flush=True)
    subprocess.run([sys.executable,"-B","-S","-X","utf8",script],cwd=folder,check=True)

if __name__=="__main__":
    execute("Hashes.py",here/"SmallPorts")
    execute("Verify.py",here/"SmallPorts")
    for program in ("Narrow.py","Bridge.py","Verify.py","Examples.py"):
        execute(program)
    print("all checks passed")

