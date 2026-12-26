# Reproducing the results

Run commands from the repository root with Python 3.10 or later and assertions enabled. Use `python3` if that is your Python 3 executable. The certificate and full modes also need a GNU-compatible C++20 compiler supporting threads and unsigned 128-bit integers. The driver uses g++ unless CXX names another compiler. Binaries are built in temporary directories.

| Scope | Command | Expected evidence |
|---|---|---|
| Integrity of all seven supplements | `python -B check_files.py` | 394 files across seven manifests |
| First obstruction | `python -B prescribed-exits/obstruction/check.py` | Empty intersection for trial 7 and a coloring after closure |
| Repeated construction | `python -B prescribed-exits/obstruction/series.py` | Checks the transfer identity at the two path bounds |
| Exit certificate checks | `python -B prescribed-exits/verify.py --cert` | Python checks pass, 7,853 RUP additions reach the empty clause, final width-four run has 134 end tests |
| Exit including long enumerations | `python -B prescribed-exits/verify.py --full --jobs 2` | All C++ checks pass, including the order-18 enumeration and independent count |

The first three commands need only the Python standard library. The last command can take tens of minutes. See [recorded output](prescribed-exits/verified.txt) and [the proof map](docs/proof-map.md).

## Continuous integration

[Verify research artifacts](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml) runs the integrity and Exit certificate checks on pushes to main and on pull requests. To run all finite checks in Exit, select **Run workflow**, choose the branch and enable **Recompute the long enumerations in Exit**. The full mode includes the certificate checks.

A green check covers the selected computations. Checking file hashes does not rerun earlier papers. Their individual instructions are in the [reading guide](README.md#reading-guide). The mathematical reduction to finite tests and the deduction for every member of the family require reading the paper.

## Auditing the negative result

1. Inspect [the block](prescribed-exits/obstruction/G60.txt) and the [boundary conventions](prescribed-exits/obstruction/Proof.md). Distinguish the exterior state from the state at vertex 59.
2. Compare the exact relation with the independent [formula reconstruction](prescribed-exits/obstruction/clauses.py). Check that the clauses model the stated trial.
3. Inspect the [RUP checker](prescribed-exits/obstruction/rup.cpp). Its conclusion concerns the supplied formula. The induction for larger blocks is a separate argument in [Theorem 2](prescribed-exits/Exit.pdf).

For a reproducibility issue, include the commit or tag, command, operating system, tool versions and first failing check. For a proof issue, give the paper, theorem and disputed step.
