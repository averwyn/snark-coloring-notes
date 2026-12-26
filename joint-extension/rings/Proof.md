# Arbitrary substitutions on the obstructed rings

The conventions for states, offers and \(\mathcal P_5\) are those of the rooted block note. The two-terminal pieces \(K,C\) have free incidences at vertices 0 and 1 in graph6 numbering.

| Piece | graph6 | Vertices | Internal edges |
|---|---|---:|---:|
| \(K\) | `KSP@P?UCOQ?b` | 12 | 17 |
| \(C\) | `MSP@@?QCOS@C@Q@D?` | 14 | 20 |

Use at least two pieces in arbitrary cyclic order, joining the right terminal of each to the left terminal of the next by a seam edge. Either orientation of each piece is allowed. An additional permitted kind of piece is any two-terminal graph whose exterior relation contains a row of the companion tables `profiles.txt`, `seed218.txt` or `a14.txt`. Use mutually disjoint pieces.

**Theorem.** Replace any nonempty set of seam edges and internal edges of the \(K,C\) pieces by fresh disjoint two-terminal pieces whose exterior relations contain \(P\times P\), with \(P=3995577\). Keep the other edges, including the interiors of the additional table pieces, unchanged. The resulting graph has \(\mathcal P_5\).

In particular, in an odd homogeneous ring of either \(K\) or \(C\), which has no locally irregular two-edge-coloring before substitution by the odd-ring obstruction, every nonempty permitted set of replacements gives \(\mathcal P_5\). A non-Tait eligible replacement makes this a triangle-free snark when the original ring uses only \(K,C\). Indeed the original pieces are connected, bridgeless and triangle-free. Every seam belongs to a cycle winding around the ring, and any triangle would have to be internal to a piece. A bridge of a replacement separating its terminals lies on a cycle using the rest of the old cycle through that edge. In a proper three-edge-coloring of a cubic graph the two edges to a replacement would have the same color by parity, contradicting its non-Tait condition.

## Two terminal types

At each terminal mark the state on its own free incidence by type 0 for saturated and type 1 for mixed. Call a type pair supported if it is realized by a solution within the piece, including prescribed independent masks for internal splits. Call it free if all four choices of the two free bits are possible. Complementing all bits preserves the saturated or mixed type and the capacity, so testing both second bits with the first fixed at zero suffices.

Only join opposite types across a direct seam. Such a join always works when the bits agree, since one end is saturated. This convention gives a sufficient test without needing any further capacity information at the seam.

**Composition lemma.** Suppose every two-terminal piece in a ring supports a permutation of the two types. Either of the following suffices for \(\mathcal P_5\).

* Some piece has at least three free pairs.
* Some piece has at least three supported pairs, and a different piece has a permutation consisting of free pairs.

Indeed, keep the three pairs at the distinguished piece and one permutation at every other piece, using the specified free permutation in the second case. Each seam is the transposition of the types. The composition is a binary relation with at least three pairs because composition with permutations only permutes rows and columns. It has a diagonal pair and hence a consistent cyclic choice of types. Cut the cycle at the piece whose selected pair is free. Around the remaining chain use simultaneous complementation of each successive solution to agree with the bit just received. The free pair accommodates both resulting end bits, so the ring closes.

This lemma can also be used without any substitution. In particular, a two-edge cut with a piece having three free type pairs on one side and a piece supporting a permutation on the other suffices, with no order bound.

## The tests for individual pieces

The independent program `rings.cpp` checks each subset of split internal edges of \(K\) or \(C\) by the following reduction. If a nonterminal vertex has exactly one remaining direct edge, split that edge as well. The independent offers \(P,P\) at the vertex from its original two splits can supply every state at its remaining neighbor, since \(M[O(P,P)]\) is full. Thus a solution after the extra split lifts to a solution before that split preserving both terminal states. Repeat to reach a normalized set. The empty set already qualifies, and a nonempty set stays nonempty.

The program goes through all bit masks of the internal edges and tests all normalized sets. At a vertex the domain is a subset of the 74 legal words. Restrict the domain on every split incidence to \(P\) and on the terminal incidences to the condition under test. For each successive word choice intersect all unassigned direct neighbors' domains with the corresponding direct relations and backtrack on failure. This procedure is exhaustive. The terminal incidences are indexed last at vertices 0 and 1.

For an unchanged \(K\) or \(C\), the program verifies that both equal type pairs are supported. For a nonempty normalized subset the following counts give the free pairs. The signature uses bit \(2i+j\) for the pair \((i,j)\).

| Piece | All subsets | Normalized subsets | Signature counts |
|---|---:|---:|---|
| \(K\) | 131,072 | 2,225 | \(0\) once, \(14\) thirteen times, \(15\) 2,211 times |
| \(C\) | 1,048,576 | 8,050 | \(9\) once, \(11\) four times, \(13\) four times, \(15\) 8,041 times |

The single signatures \(0\) for \(K\) and \(9\) for \(C\) come from the empty subset. Every modified piece thus has at least three free pairs, and in particular supports a permutation. The verifier also checks two open conditions in both orientations for every normalized subset, including the empty one.

1. Both terminal incidences may be required to lie in \(P\) simultaneously.
2. With one terminal required to lie in \(P\), the other may be given either type with either bit.

For an additional table piece the exterior indices 1 and 11 force interior type 0 with bit 0 and 1 respectively, and indices 0 and 21 force type 1 with bit 0 and 1 respectively. Checking these entries suffices to certify the following lower bounds. Counts are for oriented rows.

| Table | Rows supporting a permutation | Three supported pairs | Free permutation | Three free pairs |
|---|---:|---:|---:|---:|
| `profiles.txt` | 131 | 124 | 53 | 31 |
| `seed218.txt` | 218 | 214 | 188 | 154 |
| `a14.txt` | 134 | 130 | 108 | 78 |

The program `ringrows.py` also verifies propagation of \(P\) through each table piece in both directions as in the rooted block note. In detail, \(S=\{i:M[i]\subseteq P\}=2063358\) satisfies \(R[S]\supseteq P\) for every listed row \(R\). Thus requiring \(P\) on one terminal allows every exterior state from \(P\) at the opposite end.

## Proof of the theorem

If all seams remain direct, at least one \(K\) or \(C\) has a nonempty internal substitution set. Use the first case of the composition lemma.

Otherwise split the chosen seams into independent \(P\) offers. The pieces now form paths, possibly with one piece. Remove initial and final runs of additional table pieces by propagating \(P\) toward the middle. A path made wholly of table pieces closes because one may propagate through to the last piece, then use \(R[S]\supseteq P\) and \(S\cap P\ne\varnothing\) there. A single remaining \(K\) or \(C\) uses open condition 1.

For a longer remaining path choose a supported type permutation in each internal piece. At the leftmost piece use open condition 2 to choose the type and bit toward the rest. Transfer along the internal pieces, alternating types at the direct seams and complementing a solution at each piece as necessary to agree on its incoming bit. The rightmost piece uses open condition 2 to accommodate the last seam and its own \(P\) requirement. Restore all splits independently. This proves the theorem.

## Reproduction

Compile and run the following from this directory.

~~~text
g++ -O3 -std=c++20 -march=native rings.cpp -o rings
./rings
python -B ringrows.py
~~~

The first calculation needs a GNU-compatible C++20 compiler supporting unsigned 128-bit integers with assertions enabled. It uses no tables. The last command needs Python 3.10 or later and the three tables from the rooted block supplement in the same directory or a sibling directory named `blocks` or `release`. The completed checks are recorded in `log.txt`.

