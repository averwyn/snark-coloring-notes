# What the index-six argument depends on

| Paper | Proof obligation | Implementation or independent check |
| --- | --- | --- |
| §§1–2 | A maximum cut of an index-six counterexample has a matching of six missed edges. The crossing edges on their ends are also a matching. The side split is 6 + 0 or 3 + 3. | Degree count and switching argument in [the paper](ThroughSix.pdf). |
| §2 | Small bipartite pieces can be represented by the listed boundary types in a minimum-order counterexample at this index. | [Companion proof](Dependencies/SmallPorts/SmallPorts.pdf) and [its verifier](Dependencies/SmallPorts/Verify.py). |
| §3 | Every initial state occurs after quotienting by symmetries and assigning parity bits. | [Generator](Code/gen.cpp), [orbit check](Code/orbits.cpp), [pure](Recorded/orbit-p.out) and [balanced](Recorded/orbit-b.out) records. |
| §4 | A candidate is tested on all visible incidences. The small-piece tables include shared contacts. | [Local plans](Code/cover6/local.hpp), [finite table check](Code/armcheck.py), [separate table implementation](Code/replay/Table.hpp). |
| §§5–6 | A failure in a large piece exposes a shared contact, adjacency or bond. The proof either fills that piece or checks every required child. Homogeneous changes preserve the comparisons on the other pieces. | [First checker](Code/cover6/cover.cpp), [linear changes](Code/cover6/free.hpp), [second checker](Code/replay/Replay.hpp), [separate linear test](Code/replay/Linear.hpp). |
| §7 | A cut improvement, bridge or proper three-edge coloring can exclude a state. | [Color test](Code/cover6/tait.hpp), [structural checks](Code/replay/Structural.hpp), [alternative color check](Code/replay/Colors.hpp). |
| §8 | Only completed positives may be shared, and no required child may be skipped. Every root must close. | [Symmetry checks](Code/replay/Symmetry.hpp), [first run](Reproduction.txt), [partial second run](SecondStatus.txt). |

The proof at six uses the first implementation. [The alternative implementation](Code/replay/Replay.cpp) shares [witness proposals](Code/replay/Advice.hpp). It has separate acceptance tests. Its unfinished execution supplies partial corroboration. Both implementations rely on the mathematical reductions, the C++ toolchain and ordinary machine execution.

The hashes, transfer audit, finite tables and proposal sample test different claims. None alone implies that the entire tree of derivations was checked. A complete computational reproduction uses the full command in [README](README.md).
