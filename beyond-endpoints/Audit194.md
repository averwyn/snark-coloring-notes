# Independent elimination check for Witness194.txt

Run `python -B Audit194.py` with `Witness194.txt` alongside it. Python 3.10 or later with assertions enabled
suffices. The script uses only the standard library and the supplied
weighted edge list. The vertex numbering in the file begins at zero.

## Scope

The checked graph has 194 vertices and 291 edges. The script verifies
connectedness after each single-edge deletion, cubic degrees, simplicity,
triangle-freeness and inequality of adjacent sums for the displayed
assignment. The bipartite index is 21. There are ten oriented maximum
cuts, or five up to complementation. Each of the ten has an induced
matching of uncut edges, remainder minimum degree two and **minimum
remainder deviation exactly one**. The witness attains that minimum at
its declared cut, with vertex 4 its only deviation in the remainder.
There is no proper three-edge-coloring.
On each of the ten cuts we also form the component rows of the
contact matrix independently and enumerate all their binary sums.
There are 14 rows with 16 distinct sums, giving rank four.

## Three finite optimization problems

Build the list of neighbors of each vertex from the lexicographic edge
list. In each problem the variables are the vertices. An edge contributes
one factor involving its two endpoints. Failure of any required test
means that factor entry is absent.

* For cuts the domain is two colors. Charge one for each edge whose
  endpoint colors agree. Every assignment is permitted. Keep all
  minimizing predecessor states during elimination and recover every
  minimizing cut by reversing the elimination order.
* For a proper three-edge-coloring the state at a vertex is one of the
  six permutations of three colors on its three incidences. Across each
  edge the local colors must agree. All permitted entries have cost
  zero. An empty factor certifies infeasibility.
* For binary edge weights the state at a vertex is the three-bit vector
  of incident weights. Across an edge require agreement of the two bits
  assigned to that edge and different population counts at the two
  ends. For a fixed cut let \(H\) be the graph remaining after removal
  of all endpoints of its uncut edges. At a vertex of \(H\) charge one
  if its population count has the wrong parity. At all other vertices
  charge zero.

In the last two problems local incidence assignments satisfying all
edge tests correspond exactly to global edge assignments. Complementing
the edge bits replaces every vertex sum \(s\) by \(3-s\). This gives a
bijection preserving the remainder objective between complementary
cuts. It therefore suffices to optimize over the five cuts with vertex
zero on side zero. The other five are also checked for the structural
conditions.

## Exact elimination

The order selects the vertex requiring the fewest fill edges when
its current neighbors are made a clique. Ties use current degree,
\(13v\bmod n\), then \(v\). Its observed width is six. Only the
running time depends on this choice.

A table stores the minimum accumulated cost on its recorded scope,
with impossible rows omitted. To remove a vertex, join all tables
whose scopes contain it by agreement on their common variables and
add their costs. Add the unary cost of the removed vertex once. For
each assignment to the other variables minimize over the removed
state, retaining all ties in cut mode. Place the result in the bucket
of its earliest remaining variable or add a constant if its scope is
empty.

All factors involving the removed vertex have been included, so the
choice of its state has no effect on any other live factor once the
boundary assignment is fixed. This proves by induction that each step
preserves the true minimum and that reverse traversal in cut mode
recovers every minimizer. The check uses no structural decomposition,
heuristic feasibility search, or assumption on the allowed number of
parity changes.
