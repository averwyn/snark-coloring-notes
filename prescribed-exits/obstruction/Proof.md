# A counterexample to prescribed exit 7

## Statement

Let a graph have two ports, meaning degree-two vertices with one free incidence each. All other vertices have degree three. As in the rooted test of the companion note, index the incidence states \((b,d,h)\) in lexicographic order starting at zero. Here \(b=0,1\) is the edge bit, \(b\le d\le b+2\) is the incident sum, and the capacity \(h\) is zero for a saturated sum \(d=0,3\), and ranges from 0 to 4 for a mixed sum \(d=1,2\).

The three states at a vertex have the same sum \(d\), equal to the sum of the three bits. At a mixed vertex the capacities sum to 4 with minimum zero. Write \(M\) for the direct relation. Two states meeting across an edge must have equal bits, different sums and, when both are mixed, capacities with sum at least 5. A mask is the sum of \(2^i\) over the included state indices.

**Proposition.** The connected simple bridgeless triangle-free graph \(G\) below has ports 0 and 59. When port 0 is restricted to \(P=3995577\), the set of possible states at port 59 is exactly
\[
        D=\{1,2,3,4,6,7,\ldots,19\}.
\]
Consequently, with 59 as the root, the three tests have the following outcomes.

| Prescribed exterior index \(i\) | \(M[i]\) | \(D\cap M[i]\) |
|---:|---|---|
| 0 | \(1,\ldots,10\) | \(1,2,3,4,6,7,8,9,10\) |
| 3 | \(0,9,10\) | \(9,10\) |
| 7 | \(0,5\) | empty |

Thus the universal prescribed-exit assertion fails even with exactly two ports. The exterior offer at 59 is \(M[D]=4122429\), which we denote by \(N\). The exterior relation of \(G\), oriented from 0 to 59, is
\[
       R=(\{0,10,15,21\}\times\Omega)\ \cup\ (\Omega\times N),
       \qquad \Omega=\{0,\ldots,21\}.
\]
This relation has 376 pairs.

The graph obtained by adding the edge \(0\,59\) is a triangle-free snark admitting \(\mathcal P_4\). Even the two simultaneous restrictions \(P,P\) on the open graph are feasible. The failure concerns one prescribed exterior state.

## Construction

The three small ingredients are given in graph6 notation. The port order is the graph6 vertex order.

| Name | graph6 | Order | Ports |
|---|---|---:|---|
| \(C\) | `MSP@@?QCOS@C@Q@D?` | 14 | 0, 1 |
| \(F\) | `G?iRIo` | 8 | 0, 1, 2, 3 |
| \(O\) | `OqG___GA?H?a?g?a?IOAI` | 16 | 0, 1 |

Take copies of \(C\) at offsets 1 and 15, \(F\) at offset 33 and \(O\) at offset 41. Add vertices \(0,29,30,31,32,57,58,59\) and the following edges.
~~~text
2-15    0-29   0-30    1-29    16-30
29-31  30-32  31-32   31-35    32-36
33-57  34-58  41-57   42-58    57-59   58-59
~~~

The complete sorted edge list is `G60.txt`. The verifier reconstructs it, checks all degrees and simplicity, checks the absence of triangles, and checks connectivity after deleting each of the 89 edges.

## Exact local calculation

The verification is independent of previously generated profile tables or SAT encodings. Enumerate the eight candidate bit triples at successive vertices of each small ingredient, discarding disagreement on a completed edge and equality of its endpoint sums. The free incidences are included in the sums.

In the graph on mixed vertices, at most two mixed neighbors are possible because one capacity must be zero. Any connected mixed component of order \(p\) and size \(e\) satisfies \(5e\le4p\), so it is a path of order at most five. Reject all other mixed components. On a retained path the internal edges leave at most \(4p-5(p-1)=5-p\) capacity units for other incidences. If a port vertex is internal to the path its free capacity is zero. A single port at a path endpoint can receive \(5-p\). At two port endpoints include every split of \(5-p\) between them. Indeed at the \(j\)-th vertex along the path use capacities
\[
       j-1+t,\qquad 5-j-t,\qquad 0
\]
in the preceding, following and third directions, where \(0\le t\le5-p\). Use a spare incidence at a missing neighbor. Thus every feasible terminal budget is dominated by one of the recorded choices. Compatibility and membership in \(P\) are monotone in capacity for fixed bit and sum. The enumeration keeps 12 distinct terminal tuples for \(C\), 72 for \(F\) and 32 for \(O\). These counts include all generated maximal budgets for each fixed bit assignment, before any dominance reduction across different assignments.

All products below are Boolean. Let \(I_C,I_O\) be the two internal relations just computed. Write \(E(I)=MIM\) for an exterior relation and \(W\) for the 74 vertex words. Define
\[
 B(X)=\{(i,j):\exists k\in X,\ (i,j,k)\in W\},
\qquad
 L(A,B)=\{(k,z): (i,j,k),(u,v,z)\in W,\ (i,u)\in A,\ (j,v)\in B\},
\]
where repeated local indices are existentially quantified. In \(L\) the two new vertices carry the two input relations on their first two incidences, and their third incidences are free. Define \(F[Y]\) by retaining port pairs 0, 1 from the enumerated four-tuples of \(F\) for which the entries on 2, 3 form a pair in \(Y\).

For the input mask \(X\) at 0, compute the following internal relations in the displayed vertex order.
\[
\begin{aligned}
 I_{29,30}&=L(E(B(X)), E(I_C M I_C)),\\
 I_{31,32}&=L(E(I_{29,30}), M),\\
 I_{33,34}&=F[E(I_{31,32})],\\
 I_{57,58}&=L(E(I_{33,34}), E(I_O)).
\end{aligned}
\]
The answer at 59 is exactly the set of third entries of words whose first two entries form a pair in \(E(I_{57,58})\). The calculation is exact since each quantified choice concerns disjoint internal vertices, and the shared incidences are joined by \(M\). The maximal budgets suffice on the small ingredients. With \(X=P\) this yields \(D\), proving the failure for \(i=7\). Repeating with \(X=M[i]\) for all 22 exterior states and taking the direct image of the resulting answer yields the stated relation \(R\).

## The closed graph

In a proper three-edge-coloring the two edges leaving an even set of cubic vertices across a two-edge cut must have the same color. This follows by counting the incidences of each color modulo two. Consequently the vertices \(1,\ldots,28\) and \(41,\ldots,56\) could be removed and the two color pairs replaced by edges \(29\,30\) and \(57\,58\). Even before filling the free incidences at 0 and 59, the resulting 16-vertex graph with 23 edges has no proper three-edge-coloring. The verifier exhaustively tries one of the three unused colors at each successive edge.

Adding edge \(0\,59\) to \(G\) preserves simplicity, bridgelessness and the absence of triangles. The following bits on the edges of `G60.txt` in file order, followed by the new edge, certify \(\mathcal P_4\).
~~~text
110001110110011000011011010110111000000111010010000111110100001011110100100111000111000100
~~~
The verifier checks unequal neighboring sums and the orders of all mixed paths directly.

## Reproduction

Run `python -B check.py` in this directory. Only the Python 3.10+ standard library and `G60.txt` are used. The recorded output is `verified.txt`. No minimality claim is made.

