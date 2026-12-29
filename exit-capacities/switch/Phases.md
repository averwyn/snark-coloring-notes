# Optimal exit witnesses can be far apart

Use the direct relation \(M\), the 74 words and the internal state indices of the two-set question. The vertices of a block where the three bits agree form its saturated set. At the free incidence of a mixed exit the *type* is whether its bit occurs once (minority) or twice (majority).

**Theorem.** For every integer \(j\ge0\) there is a connected simple bridgeless triangle-free block \(H_j\) of order \(60+28j\), with two ports \(t,r\), satisfying the following statements on input \(P\) at \(t\).

* The exit \(r\) cannot be saturated. Its maximum minority capacity is four and its maximum majority capacity is three. Its exterior offer is exactly \(N\).
* For **any** witnesses of minority capacity four and majority capacity at least three, the saturated sets differ on at least \(7(2j+1)\) vertices, and the edge bits differ on at least \(5(2j+1)\) edges. At least one differing saturation status occurs at distance \(6j+3\) from the exit.
* Every sequence of feasible assignments joining such a pair has a single step with all three lower bounds simultaneously. Intermediate exit words can be arbitrary.

These bounds allow global complementation of either labeling. In fact the first witness need only have a minority bit at the exit, with any capacity. Thus a bounded number of local changes per feasible step cannot always produce the two types from each other. This does not exclude a construction that recolors large regions at once or permits infeasible intermediate configurations.

## Construction

The two pieces \(C,F\), with terminals at the first two and first four labels respectively, have graph6 strings
~~~text
C   MSP@@?QCOS@C@Q@D?
F   G?iRIo
~~~
Write \(C^k\) for a chain of \(k\) copies of \(C\), joining consecutive terminals by one edge. Write \(U\parallel V\) for two new vertices each with one free terminal incidence, joined by branches \(U,V\). Each branch is either a direct edge \(e\), or a two-terminal piece with one attachment edge to each new vertex. The singleton \(T_t\) has two attachment positions and a free incidence \(t\). Form
\[
 a=T_t\parallel C^2,\qquad b=a\parallel e,\qquad
 f=F[b],\qquad o_j=C^{2j+1}\parallel e,\qquad g_j=f\parallel o_j.
\]
Here \(F[b]\) attaches \(b\) to positions 2 and 3 of \(F\), with positions 0 and 1 left as terminals. Join both terminals of \(g_j\) to a new vertex \(r\), leaving its third incidence free.

Equivalently, start with the earlier 60-vertex example, with \(t=0,r=59\). Replace the copy of \(C\) on vertices 43 through 56 by \(C^{2j+1}\). Keep the chain through vertices 1 to 28 at length two. Thus the repetition is in a different location from the earlier 60-vertex example's obstruction family. The edge list with fixed labels is constructed by the function graph(j) in phase.py.

The initial graph \(H_0\) and \(C\) are simple, bridgeless and triangle-free, as checked by deleting each edge and testing adjacency and connectivity. Lengthening the chain preserves these properties. Every internal edge of a copy has a bypass. Each link between copies has a return via the direct edge between vertices 41 and 42, and every old cycle meeting the former copy in a path can use a path through the longer chain. The link edges create no triangles since the copies are disjoint and have distinct terminals. The distance between the terminals of \(C\) is five. Both outer terminals of the chain are at distance three from \(r\), and the chain has no further attachments. Both terminals of its middle copy are therefore at distance \(3+6j\).

## Two possible terminal types on a copy

Exhaustive bit enumeration on the 14 vertices of \(C\) gives precisely these 12 terminal pairs under maximal endpoint allocations.

1. Both terminals saturated, with either bit independently.
2. Both terminals mixed, with their attachment bits majority bits, independently zero or one. The capacity pair is \((1,3)\) or \((3,1)\).

Details of the enumeration are given below. In the second case every possible terminal pair is dominated by one of the displayed allocations, with bit and sum unchanged. In particular this list determines saturation status without any maximality assumption.

Two adjacent copies in series must alternate between cases 1 and 2. A saturated pair facing each other would have equal sums for equal bits. Two mixed majority attachments with equal bits would also have equal sums. Thus the entire odd chain has two possibilities, denoted phase 0 when its first copy is saturated at both terminals, and phase 1 when its first copy is mixed at both terminals.

For a bit labeling of one copy, retain its subset of mixed vertices and its string of bits on the 20 internal edges. The cardinalities of the two projected sets in each phase are as follows.

| Phase | Distinct mixed subsets | Distinct internal bit strings |
|---|---:|---:|
| 0 | 2 | 8 |
| 1 | 8 | 32 |

Taking symmetric differences across phases gives minimum size seven for the subsets and minimum Hamming distance five for the strings. There is no need to match the pairs attaining these separate minima.

## How the exit detects the two phases

For an internal terminal relation \(D\) its exterior relation is \(E(D)=MDM\), in Boolean multiplication. Concatenation gives \(D\mathbin{M}D'\). For exterior branch relations \(R,V\) write
\[
 B(R,V)=\{(k,f):(i,j,k),(x,y,f)\text{ are words},\ (i,x)\in R,\ (j,y)\in V\}.
\]
This is the internal result of a parallel step. The direct edge has exterior relation \(M\). For \(a\), the singleton starts with all pairs \((i,j)\) such that \((i,j,k)\) is a word for some \(k\in P\). For \(f\), keep the first two entries of each of the 72 maximal tuples of \(F\) whose last two entries are in \(E(b)\), using a piece's name also for its internal relation. The sizes of the internal relations for \(C^2,a,b,f\) are respectively \(16,172,60,22\).

Let \(D_0,D_1\) be the lists on \(C\) in the two phases and \(D=D_0\cup D_1\). Adding two copies at the right gives the map \(L(X)=XMDMD\). In both phases \(L(L(D_i))=L(D_i)\) by direct multiplication. Hence the following table handles every \(j\). The final column lists the internal states of free bit zero at \(r\), obtained by testing the first two entries of each word against \(E(g_j)\).

| Phase | Index | Exterior of odd chain | \(o_j\) | \(g_j\) | \(E(g_j)\) | Exit indices |
|---|---|---:|---:|---:|---:|---|
| 0 | all | 400 | 60 | 40 | 410 | 1, 2, 6, 7, 8, 9, 10 |
| 1 | 0 | 48 | 12 | 84 | 402 | 1, 2, 3, 4 |
| 1 | positive | 64 | 12 | 84 | 402 | 1, 2, 3, 4 |

Complementation gives exactly the other half. In phase 0 the minority type reaches capacity four, and majority capacity is at most one. In phase 1 only the majority type is possible and its maximum capacity is three. Neither phase allows saturation. Their combined exterior offer is \(N\).

It follows that every pair of witnesses in the theorem belongs to opposite phases. Every copy on the odd chain consequently changes phase, and the disjoint projections proved above give both linear lower bounds. Each terminal of the middle copy changes its saturation status. Any sequence of feasible assignments between the witnesses must contain a first phase change, giving the same simultaneous bounds on that step. This proves the theorem.

## Reproducing the finite parts

Run the following with Python 3.10 or newer, with assertions enabled. No external data, libraries or solver are needed.

~~~text
python -B phase.py
~~~

The verifier decodes the graph6 strings and recursively chooses the three local bits at each vertex. It rejects bit disagreement and equal sums on any edge with both ends assigned. Once all bits are set, it checks that every mixed component is a path of order at most five. It saves the mixed set and internal bit string before taking any projection to terminal tuples.

For a mixed path of order \(p\), the sum of capacities outside its \(p-1\) edges is at most \(4p-5(p-1)=5-p\). An internal vertex has zero capacity at its third position. At the exposed ends, all splits of the budget are attainable by using \(i-1+s,5-i-s,0\) toward the previous, next and spare positions at the \(i\)-th vertex, for \(0\le s\le 5-p\). If only one endpoint is exposed, it can take the whole budget. An isolated mixed port can take four. Every feasible allocation is dominated on all terminals by one of these maximal allocations, at unchanged sums and bits. The direct condition is monotone in those capacities. Thus the finite tables used in the calculation preserve exactly the realizable exterior tests and do not discard any bit labelings.

The program also checks the first five orders and the terminal distances as examples. The induction on the chain and the argument for arbitrary feasible sequences do not depend on these five examples.
