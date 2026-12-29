# Distance from maximum cuts in triangle-free snarks

[Manuscript](ParityDistance.pdf) · [LaTeX](ParityDistance.tex) · [Checks](DistanceChecks.txt) · [Example on 78 vertices](Witness78.txt)

For every even k at least two, the graph has order 8k+14 and bipartite index k+3. For **every** maximum cut, its minimum Hamming distance from the parity vector of a valid binary edge weighting is exactly k. The deviation count can include any vertices. Equality is attainable with all deviations on uncut edges. The family uses a two-edge cut and contains four-cycles. The result shows a limitation of strategies that try to repair a maximum cut by changing a bounded number of target parities. It gives valid weightings on the family and leaves the full conjecture open.

## Reproduction

Use standard Python 3.10 or later with assertions enabled. Run in this directory.

```sh
python -B VerifyDistance.py
python -B AuditDistance.py
```

The first program enumerates the cuts of the Petersen graph and its 14-vertex expansion. It also enumerates the cuts after removing each possible internal edge f. There are twelve oriented optimum cuts on each punctured graph. Ten of these extend across f with its endpoints on opposite sides. The proof explains why only these ten occur after joining the parts. For each of nine k values the script checks all six choices of f, two pairings and ten oriented maximum cuts, giving 1,080 construction tests. It checks simplicity, cubicity, connectivity, absence of triangles and bridges, the odd cycles, the cut sizes and all comparisons and deviations. Use `python -B VerifyDistance.py --k 8 100` for a shorter list or additional even values.

The second program reads only the edge list, bits and prescribed sides from the example. It recomputes the minimum number of uncut edges by variable elimination and keeps all optimal assignments. It tests proper three-edge-colorability using the six permutations at each vertex and computes the minimum distance for each optimal side assignment using all eight local bit triples. An edge requires equal bits at its two ends and unequal sums. Elimination minimizes over each local state, retaining the cost for each assignment on the remaining neighbors. This calculation uses no block structure, distance formula, or imported graph generator.

## Proof dependencies

1. Section 2 forces the cyclic part by two odd cycles through each distinguished edge. Counting incidences proves optimality and uniqueness of its uncut set.
2. The Petersen expansion supplies the obstruction to proper three-edge-colorability. Its punctured version gives the second cut bound. Equality for the sum of the two bounds makes both joining edges crossing and allows f to be restored.
3. Section 3 uses only unequal sums at the distinguished edges, parity on each intact block, and the parity of the total number of deviations. This proves the lower bound without restricting the positions of the deviations.
4. Section 4 lifts every maximum cut of the small part and chooses the alternating phase on the cyclic part to match its edge bit. This proves the upper bound. The computation is supplementary and is not needed to deduce the all-orders statement.

The example file begins with the bit string for the sides of vertices 0 through 77. Each data row gives the two zero-based endpoints and the edge bit. The scripts are covered by the [MIT License](LICENSE-MIT). Other material has separate [terms](LICENSE.md). This draft awaits external review.
