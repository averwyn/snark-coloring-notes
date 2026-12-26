# Five additional framed pieces

The five lines in profiles.txt whose second fields begin with a left bracket specify additional two-terminal pieces. In an expression [L](Q), decode L as graph6. Vertices 0,1,2,3 have degree two and all other vertices have degree three. Attach the two terminals of Q respectively to 2,3 by new edges. Keep 0,1 as the new terminals. Different copies are disjoint.

The program reconstructs the following exact input types from the five expression names. The following three abbreviations denote the building blocks in this document.

| Piece | graph6 code with terminals 0,1 |
|---|---|
| B | OqG___GA?H?a?g?a?IOAI |
| C | MSP@@?QCOS@C@Q@D? |
| Q | QqKoOKA?O@?C?C?C?@O?Q?@c?D_ |

| Frame L | Child | Exterior cardinality | Tait flag |
|---|---|---:|---:|
| M?qA@o_C?H?a?h?e? | S(C,C) | 370 | 0 |
| EGuo | B | 392 | 1 |
| EOto | B | 392 | 1 |
| G?iRIo | D(X(S(B,S(Q,B)))) | 410 | 0 |
| EQow | S(B,S(Q,B)) | 412 | 0 |

The child expressions are evaluated recursively from actual graphs, with both their intrinsic and exterior relations. Each frame is checked to be simple, connected and triangle-free with the prescribed degrees. For every deleted edge the auxiliary links 01 and 23 restore connectivity. All child bridges separate the child terminals. Consequently the resulting piece has no bridge that fails to separate 0 and 1. No new triangle crosses the two linking edges because the two attachment vertices and the two child terminals are distinct. A proper three-edge-coloring of the child forces its two boundary colors equal, and that common color can be prescribed. Thus the resulting Tait flag is the conjunction of the child flag and the flag of the frame with an added edge between 2 and 3. This extra edge may be parallel to an existing edge in the auxiliary colorability test.

Use the capacity criterion of basic.md. For a fixed assignment to the edges and half-edges of a frame, the four exposed terminal capacities can be obtained path by path. A free incidence on an interior vertex of a mixed path has zero capacity. At one free end of a path of order t, the maximal exposed capacity is 5−t. When both path ends are exposed, all splits of 5−t between them must be tested. The code enumerates these splits independently for distinct paths. In the length convention of frames.hpp, a mixed capacity a is stored as 5−a. A saturated incidence has stored length zero. Thus the two recorded lengths for a split sum to 5+t.

For each of these terminal quadruples, retain the pair at 0,1 precisely when the child exterior relation admits the pair at 2,3. Restore both complements after normalizing the first terminal bit to zero. This reconstructs a maximal intrinsic relation sufficient for all future operations. Multiplying it on both sides by the direct edge relation gives the exact exterior matrix. Both its Tait flag and all entries of the matrix must match the supplied row. This is a separate calculation for the five named pieces and uses no assumption that arbitrary frames are covered.

## Combining with an exhaustive frame check

Suppose a further verifier checks that application of every permitted four-terminal frame to each of the same 131 exterior representatives gives an exterior relation containing a representative with the resulting flag. Frame substitution is monotone in the child's exterior relation by the quadruple calculation above. Exterior inclusion is also preserved by all operations in diamond.md and basic.md. An induction on the expression tree therefore covers any interleaving of the two operation lists, without a depth bound. The ring test continues to apply at the final two children. The five concrete framed inputs above are themselves obtained by allowed frames whenever frames of the specified types through order fourteen are permitted.
