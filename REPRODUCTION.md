# Reproducing the results

Run commands from the repository root with Python 3.10 or later and assertions enabled. Use `python3` if that is your Python 3 executable. The certificate and full modes also need a GNU-compatible C++20 compiler supporting threads and unsigned 128-bit integers. The driver uses g++ unless CXX names another compiler. Binaries are built in temporary directories.

| Scope | Command | Expected evidence |
|---|---|---|
| Integrity of the collection | `python -B check_files.py` | 1,165 entries across 24 top-level manifests and one nested manifest |
| First obstruction | `python -B prescribed-exits/obstruction/check.py` | Empty intersection for trial 7 and a coloring after closure |
| Repeated construction | `python -B prescribed-exits/obstruction/series.py` | Checks the transfer identity at the two path bounds |
| Exit certificate checks | `python -B prescribed-exits/verify.py --cert` | Python checks pass, 7,853 RUP additions reach the empty clause, final width-four run has 134 end tests |
| Exit including long enumerations | `python -B prescribed-exits/verify.py --full --jobs 2` | All C++ checks pass, including the order-18 enumeration and independent count |

The first three commands need only the Python standard library. The last command can take tens of minutes. See [recorded output](prescribed-exits/verified.txt) and [the proof map](docs/proof-map.md).

## Index six

The [v0.3.0 release](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.3.0) provides [Snark-Checkpoint.zip](https://github.com/averwyn/snark-coloring-notes/releases/download/v0.3.0/Snark-Checkpoint.zip) and six individual packages. Verify your downloads against [SHA256SUMS.txt](https://github.com/averwyn/snark-coloring-notes/releases/download/v0.3.0/SHA256SUMS.txt). For the combined archive, extract it, enter `Snark-Checkpoint` and run `python -B VerifyArchive.py`. It checks the 96 manifest entries, both sets of reports and selected examples without launching a new index search. Its folders use the paper names. The following commands use the **repository root**.

| Purpose | Command | Expected result |
|---|---|---|
| First run accounting | `python -B through-six/Audit.py --engine first` | 206 batches, 19,493,767 roots, 842,717,973 calls across all passes and zero open roots |
| Second run accounting | `python -B through-six/Partial.py` | PARTIAL ONLY, 14,634,069 distinct roots closed and 4,859,698 still to be checked |
| Rebuild lists and sample both engines | `python -B through-six/Reproduce.py --sample --jobs 2` | 85,470 and 939,398 layouts, two 25-layout samples per engine, six diagnostics per engine |
| Repeat the complete primary computation | `python -B through-six/Reproduce.py --full --engine first --jobs 4` | All derivations close in a fresh run directory |
| Run the supplementary implementation from scratch | `python -B through-six/Reproduce.py --full --engine second --jobs 4` | Produces a fresh run, independent of the partial log. No complete second result is archived |

The first two commands use only Python. The other three require GNU g++ with C++20, libstdc++ and OpenMP. The full commands may take many hours. The sample and full modes create separate directories. The second checker shares search advice with the first. See the [proof map](through-six/Proof-map.md) and [reproduction guide](through-six/README.md) for the precise limits of each check.

## Other papers in v0.3.0

| Command | What to inspect |
|---|---|
| `python -B small-ports/Verify.py` | 9,374 assignments and 36 incidence plans |
| `python -B four-ports/Run.py` | Nested companion checks, 144 comparisons, 8,836 joins and the 10- and 12-vertex core examples |
| `python -B three-changes/Verify.py` | One-sided family, 1,106 single-exception locations and 186 three-exception assignments |
| `python -B mixed-leaves/Verify.py` | Seven examples, 1,318 single-exception locations and 222 three-exception assignments |
| `python -B five-and-six/verify.py` | Component, switching and local checks. Add `--full` to extend the local enumeration through order 16 |

These five commands use the standard library. With python-sat installed, the optional checks are `python -B mixed-leaves/CheckSAT.py`, `python -B three-changes/CheckSAT.py` and `python -B five-and-six/Audit.py --sat`. Each reads the supplied graph data. See the individual guides for the solvers used.

## New papers in v0.2.0

All paths below start at the repository root. On Windows use a 64-bit GNU toolchain with C++20 and OpenMP for the full index check. The drivers use temporary directories. The default commands for the three parity papers use only the Python standard library.

| Scope | Command | What to inspect |
|---|---|---|
| Index 3 alone | `python -B index-bounds/ThroughFive/verify.py --index 3 --jobs 2` | 1,360 initial states |
| All index checks and the three related supplements | `python -B index-bounds/reproduce.py --jobs 4` | [197,299 initial states covered](index-bounds/ThroughFive/Reproduction.txt), one case reserved for Section 8, distance, flow and one-side checks |
| Supplementary checks without enumeration | `python -B index-bounds/reproduce.py --supplements` | Distance examples, flow witnesses, leaf blocks and rank |
| Combined exit theorem | `python -B after-exit/verify.py` | 21 local test records and three audits. Add `--full` for larger bounds |
| Unrestricted terminal changes | `python -B beyond-endpoints/verify.py` | [Family and local checks](beyond-endpoints/README.md) |
| Interior exceptions | `python -B interior-exceptions/verify.py` | [Local, affine and family checks](interior-exceptions/README.md). Add `--full` to extend the five-contact enumeration |
| Joint choices and all optimal triples | `python -B unified-selection/verify.py` | [Component, affine and local-construction tests](unified-selection/Reproduction.txt) |
| Include the two-terminal computation | `python -B unified-selection/verify.py --with-poles` | [Two C++ passes](unified-selection/EdgeReplay.txt) |
| Reconstruct the successful plans | `python -B unified-selection/ReviewEdge.py` | [1,921 normalized roots and two additional roots](unified-selection/EdgeAudit.txt). Uses the same input generator and a separate Python traversal |

For the intermediate exit manuscripts run `python -B verify.py` inside each of [exit-states](exit-states/README.md), [exit-capacities](exit-capacities/README.md), [double-saturation](double-saturation/README.md), [one-odd-edge](one-odd-edge/README.md), [repeated-contacts](repeated-contacts/README.md) and [fixed-contacts](fixed-contacts/README.md). See the individual guides for optional exhaustive modes.

Reconstruct [Ring160.txt](unified-selection/Ring160.txt) with `python -B unified-selection/Optimal.py 3 0 2 2`. The arguments give the size parameter, cut index, terminal count and contact count. The output records the cut and one bit per edge. The [proof map](unified-selection/Proof-map.md) separates the finite seed checks from the argument for all positive size parameters.

## Continuous integration

[Verify research artifacts](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml) runs on pushes to main and pull requests. It checks the manifests, both saved index-six reports, the five other v0.3.0 packages, the Exit certificate, the joint-selection examples, the two-terminal passes and the index-three slice.

In **Run workflow**, the optional **full** input also runs the full Exit and index 3 to 5 enumerations, the other v0.2.0 drivers, the separate two-terminal audit and the index-six sample. Both full index-six searches and the optional SAT checks are separate local commands.

A green check covers the selected computations. Checking file hashes does not rerun earlier papers. Their individual instructions are in the [reading guide](README.md#reading-guide). The mathematical reduction to finite tests and the deduction for every member of the family require reading the paper.

## Auditing the negative result

1. Inspect [the block](prescribed-exits/obstruction/G60.txt) and the [boundary conventions](prescribed-exits/obstruction/Proof.md). Distinguish the exterior state from the state at vertex 59.
2. Compare the exact relation with the independent [formula reconstruction](prescribed-exits/obstruction/clauses.py). Check that the clauses model the stated trial.
3. Inspect the [RUP checker](prescribed-exits/obstruction/rup.cpp). Its conclusion concerns the supplied formula. The induction for larger blocks is a separate argument in [Theorem 2](prescribed-exits/Exit.pdf).

For a reproducibility issue, include the commit or tag, command, operating system, tool versions and first failing check. For a proof issue, give the paper, theorem and disputed step.
