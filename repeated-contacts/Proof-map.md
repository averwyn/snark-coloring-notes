# Proof map and verification boundary

The reference version is Repeated.pdf. The preceding research manuscript and its unmodified archive are included as OddEdge.pdf and OddEdge.zip.

~~~text
Definitions and the ten positions (Sections 1 and 2)
    +-- Phase and rank lemma, reversal identity, path budgets
    |     +-- Shared parts (3) -----------------> Theorem 1, second assertion
    |     |     +-- Four shared parts (4) ------> Additional sufficient tests
    |     +-- Two pairs (5) --------------------> Theorem 1, first assertion
    |     +-- One pair (6)
    |           +-- A positive product ---------> Theorem 1, first assertion
    |           +-- Forced negative product (7)
    |                 +-- Crossing and tails ---> Theorem 1, first assertion
    |                 +-- Parallel (8) ---------> Theorem 1, first assertion
    +-- Two crossed pairs at the defect (9) ----> Exterior tests (10)
    +-- Adjacent defect (11) -------------------> Separate sufficient tests
    +-- Full-word examples (12) ----------------> Check the constructions
~~~

| Pages | Proof obligations | Evidence and limits |
|---|---|---|
| 1–5 | From the original states to mixed paths, nonconstant triples, phase contraction and the boundary probability law | OneEdge.py includes the previous path checks. The count identity and the independent-row lemma are proved in Section 2. |
| 5–9 | Match away from two roots. Classify the possible rank failures. Handle the split with a sign-locked pair | Shared.py checks the two-root contradiction and multiplicity vectors. The case with all four defect positions on one side of a two-edge region invokes OddEdge.pdf, Section 9. |
| 9–12 | Reverse one piece, or switch two contacts at a common endpoint | Shared.py checks 24 ordered choices, the 18 supplementary cases and 32 simultaneous-switch patterns. Its checks do not establish existence of the forest. |
| 12–18 | Settle two repeated pairs, then one pair admitting a positive sign. Reduce a fixed negative pair to two forms | Zero.py and OnePair.py enumerate support patterns and local paths. Counts of partitions are not counts of graphs. OddEdge.pdf, Section 9, is used in the region exclusion. |
| 18–24 | Outside extension, the equal-count injection, two prescribed switches and the exceptional tails | Residual.py checks 70 local sign and mark cases. The bipartite reductions use BipartiteTails.md, EvenTail.md, EvenOneInside.md, EvenOneOutside.md and EvenDoubleMark.md in OddEdge.zip. |
| 24–27 | End the parallel case by flipping one phase and obtaining three negative pairs | Shared.py covers 80 local tests. Stars.py checks the last two assignments on the six central vertices using the full word relation, including four rejected choices with adjacent saturated vertices. ParallelExample.py checks both constructions on two entire blocks. |
| 27–35 | Crossed defect regions transmit two arbitrary spins at mixed contacts. Exterior compatibility is still required | Cross.py separates 99,235 unordered pairs of possible abstract supports into three branches. It checks 220 assignments on 55 explicit regions with 12 to 116 vertices. Audit.md explains why no prescribed capacity is implied. |
| 35–44 | Special geometry when a terminal is adjacent to the defect. Its lists use different labels | Adjacent.py includes 256 local choices. Four need the separate exclusion argument (B). This section uses the one-edge and incident-terminal reductions in OddEdge.pdf, Sections 4 and 5. |
| 44–45 | Full examples and outstanding cases | Witness.py checks 25 and 37 vertices. ParallelExample.py checks two blocks of order 101. In all four examples the initial orientation fails and all four input strings admit witnesses with the exit saturated. |

The main theorem does not depend on the finite graph examples. The checks for Sections 9–11 are logically separate from the main theorem. The role of finite cases in each local argument is stated in the manuscript. No program in this package certifies arbitrary-order structural steps.
