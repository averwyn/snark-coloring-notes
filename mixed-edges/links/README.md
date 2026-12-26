# A three-link extension and an obstruction outside the snark hypothesis

Read ThreeLinks.md for the theorem on joins of two banks of order at most 15 or one such bank and an ordinary vertex. OddRings.md gives a capacity-independent family of counterexamples to a stronger statement that drops the non-Tait requirement.

Run `python -B run.py` with Python 3.10 or later and a C++20 compiler. The default compiler is g++ and CXX can name a compatible executable supporting GNU 128-bit unsigned integers and -march=native. Assertions must remain enabled. The script uses no solver or third-party Python library. It regenerates the banks, checks all cases and places temporary binaries and the intermediate tensor list in a temporary directory. verified.txt records a completed run. Run `python -B odd.py` alone for the smaller obstruction check.

The 131-row profiles.txt is the same as the table in the accompanying five-vertex archive. Its rows are fixed inputs to these tests. The independently defined matrix-inclusion hypotheses need no claims about how pieces are generated. The separate closure and frame checks in the five-vertex archive are needed when applying this result to all members of the corresponding generated class.

The Tait examples do not refute the five-vertex assertion for snarks. No universal extension is claimed for arbitrary direct edges and arbitrary pieces.
