# A finite capacity test for paths of order at most five

Write \(P_k\) for a bit labelling of the edges of a cubic graph in which the sums \(d(v)\) of incident bits differ across every edge and the vertices of sums 1 or 2 induce a disjoint union of paths of order at most \(k\). We call vertices of sum 1 or 2 mixed and the others saturated. One-vertex paths are allowed.

## Local encoding

**Lemma.** For \(k\ge2\), the condition on the mixed vertices of a fixed labelling is equivalent to the following local conditions. Give each incidence at a mixed vertex a nonnegative integer capacity. At that vertex the three capacities sum to \(k-1\) and at least one is zero. Use capacity zero at every saturated incidence. At every edge with two mixed endpoints the two capacities sum to at least \(k\).

**Proof.** A zero-capacity incidence cannot belong to a mixed-mixed edge, since the opposite capacity is at most \(k-1\). The mixed graph has maximum degree at most two. Summing over a component with \(m\) vertices and \(e\) edges gives \(ke\le(k-1)m\). Thus cycles are impossible and each path satisfies \(m\le k\). Conversely, on a mixed path \(v_1,\ldots,v_m\), use the capacities \(i-1\) on the left and \(k-i\) on the right at \(v_i\), giving the third incidence zero. At the ends take an unused incidence for a missing direction. All path edges attain equality. This includes isolated mixed vertices. \(\square\)

A port state \((c,d,h)\) gives the incidence bit, vertex sum and capacity. In the next computation \(k=5\). In order of increasing \(c\), then \(d\), then \(h\), there are 22 states. For a fixed bit \(c\), the sum can be \(c,c+1,c+2\). The capacity has five choices at a mixed vertex and one at a saturated vertex. There are 74 vertex words on three ordered incidences, consisting of two saturated words and six mixed bit words with twelve capacity triples per word. A direct edge is represented by the symmetric \(22\times22\) Boolean matrix \(C\). Its entry is one if the bits agree, the sums differ and the capacity condition holds.

## The accepted graph family

A piece has two ordered terminals of degree two and all other vertices of degree three. It is simple, connected and triangle-free. It stays connected on deleting any edge and adding a virtual link between the terminals. Each terminal has a free half-edge.

Take as the initial pieces the graphs listed in `seed5.txt` and their reversals. The graph6 field preceding the colon labels the two terminals 0 and 1, and a 1 after the colon reverses them. Equivalently, one may start from any pieces whose exterior matrices contain one of the initial exterior matrices with the same Tait status, in matching port order. This implication allows the independent small-piece enumeration to be used separately.

Use disjoint copies for all operations.

* In series, join the second terminal of the first piece to the first of the second and leave the other two free.
* In parallel, introduce new terminals \(u,v\) and join them respectively to the first and second terminals of both pieces.
* In direct parallel, introduce new terminals \(u,v\), join them by an edge, and also join them respectively to the first and second terminals of one piece.
* In a square extension, form the four-cycle \(a b c d a\). Attach the two old terminals to \(b,d\), respectively, and use \(a,c\) as the new terminals.

Allow reversal at every step. These operations preserve the conditions on pieces. The internal edges already on cycles stay on cycles. In each piece, a bridge separates the two terminals and so lies on a path between them. For a series connection the virtual link closes a cycle through the two terminal paths. For either parallel connection the other arm supplies a return path. For the square extension either two-edge arc of the square supplies the return path. The new free terminals are distinct, and triangle-freeness follows from the use of disjoint pieces and the distinctness of their terminals.

**Theorem (computer assisted).** Form a graph from \(K_4\), \(K_{3,3}\) or the triangular prism by independently retaining any edge directly or replacing it with any of the above generated pieces in either orientation. Replacing an edge \(uv\) means deleting it and joining \(u,v\) to the ordered terminals. Require that each original triangle has at least one replaced edge. If the resulting graph is a snark, it has \(P_5\). A cycle of two or more generated pieces connected in series and closed at the two remaining terminals has the same conclusion if it is a snark.

The triangle requirement is exact in this family. Every path through a substituted edge has length at least three, and any cycle leaving a piece must use both of its external links. The core graphs are bridgeless and internal bridges in a piece are covered by the expanded core cycles. These graphs are therefore simple, connected and bridgeless.

## Tait status and relations

Say that a piece is Tait-colourable if the edges and half-edges admit a proper three-edge-colouring. Its order is even by the degree sum. In a Tait colouring each colour has even multiplicity on its boundary since the internal edges contribute twice. Thus the two half-edges always have equal colours. Conversely a proper colouring on just the full edges extends by assigning the missing colours at the terminals. Permuting colours permits any common exterior colour. A series or parallel operation gives a Tait-colourable result exactly when both children are Tait-colourable. In parallel the two branches can take distinct colours and the free half-edges take the third. Direct parallel preserves the child's status. Square extension also preserves it, by colouring the square alternately in the two colours other than the one on the child. All three cores admit a proper three-edge-colouring. Hence a snark in this family must contain at least one non-Tait piece.

For a piece let \(I\) be its intrinsic relation, the pairs of states on the free half-edges admitted by all local conditions. Its exterior relation \(E=CIC\), with Boolean multiplication, concerns the states at the two core vertices. In a larger graph as above, replacing a piece by another with an exterior relation containing its own preserves any successful choice of states outside it. This is true even when the endpoints of the replacement edge have other incident pieces. All that is used at a common vertex is a single valid vertex word.

Only coordinatewise maximal capacities for fixed terminal bits and sums need to be kept in \(I\). Lower capacities cannot help when joining to the next vertex across an edge. More explicitly, for any mixed path of order \(t\) within an open piece the total capacity left for incidences outside that path is at most \(5-t\). A free port on an internal vertex of the path necessarily has zero capacity. A terminal at a path end can take all \(5-t\) if there is no other terminal at the opposite end. If both ports are the ends of this path, every split of \(5-t\) between them is possible. In the construction of the lemma replace \(i-1,5-i\) by \(i-1+h,5-i-h\), where \(0\le h\le5-t\). On a singleton use the free port for the full budget. Thus enumerating the bit assignments suffices to obtain representative intrinsic matrices with exact exterior matrices.

In series, \(I=I_1 C I_2\). In particular exterior inclusion is preserved on replacing either child by a more permissive one, since
\[
 C I_1 C I_2 C=E_1 I_2 C=C I_1 E_2.
\]
Apply the inclusions one child at a time. In parallel, the two new terminal words must satisfy the two exterior relations, one for each branch. Direct parallel uses \(C\) for the second relation. Square extension checks the child's exterior relation between \(b,d\) and the four direct edges. Reversal just transposes a relation. All these tests are monotone in the input exterior relations. This proves that a family of representative pieces suffices if it covers the seeds and is closed up to inclusion under all operations, with Tait status kept separate.

For completeness, the length-indexed transfer matrix \(R\) in the separate small-piece enumeration also implies this exterior inclusion. Translate an exterior mixed port of capacity \(a\) to incoming length \(5-a\), and a saturated port to length zero. On an opened path of order \(t\), a free mixed port can meet an incoming mixed length \(l\) exactly when \(l+t\le5\), provided it is an endpoint. An internal port can be encoded by length five, forcing the opposite vertex to be saturated. If two open ports are extendible ends of the same mixed path, the minimum outgoing length is \(t+l\). Otherwise the outgoing minimum is independent of the incoming length. Increasing the outgoing length only weakens subsequent compatibility. These are exactly the length updates of \(R\). Appending a direct edge, with lengths adding to at most five in the mixed-mixed case, yields \(E\) after the indicated relabelling. Hence containment of the corresponding \(R\) matrices suffices for containment of \(E\).

## Checks

The program `relay.cpp` starts afresh from the 109 supplied seed rows and their reversals. It checks degrees, triangle-freeness, connectivity with the virtual link after each edge deletion, and Tait status. It enumerates vertex bit words by propagation of edge agreement and comparisons of sums. A forced mixed subgraph containing a cycle, a branch or a component of order exceeding five rules out every extension. Global bit complementation allows fixing one half-edge to zero. The search reconstructs maximal intrinsic capacities at each solution as above.

Keeping inclusion-minimal exterior relations by Tait status leaves 40 representatives initially. The successive list sizes are 61, 64, 71, 74, 77 and 77. The final pass checks every seed, every reversal, both unary operations and both binary operations on all ordered pairs of final representatives. For each pair with at least one non-Tait member it also checks that \(I_1 C I_2 C\) has a nonzero diagonal entry. This proves the assertion on rings, by grouping them into two pieces and applying the exterior inclusions to each separately.

For a core use these 77 types plus the separately distinguished direct edge. The profiles are stably sorted by the number of entries in their exterior matrices, starting from the bare edge followed by the supplied file order. The 74 vertex words are ordered lexicographically first by the three bits and then by the three capacities. The edges of the core are ordered lexicographically by their increasing endpoint pairs using labels starting at zero. The prism has triangles \(012\) and \(345\) with links \(03,14,25\). The two parts of the complete bipartite graph are \(012\) and \(345\). The order on incidences at a vertex is the induced edge order.

A template chooses one legal vertex word per core vertex. A finite Boolean formula has exactly one variable set true among the 78 choices at each edge, requires at least one non-Tait type, and forbids an unreplaced triangle. For a fixed template and edge, the failure list consists of precisely those types that do not admit the prescribed pair of incidence states. Omit empty lists. For each different nonempty list use a gate \(g\) with the clause
\[
          \neg g\ \vee\ \bigvee_{\text{choices in that list}} x .
\]
For every template add the disjunction of its gates. Thus a satisfying assignment exists exactly when the allowed core substitutions can evade every supplied template. Unsatisfiability proves that some template works for each permitted substitution. This argument only needs each supplied template to be valid vertex by vertex. It does not require enumeration of all possible templates.

| Core | Templates | Gates | Clauses |
|---|---:|---:|---:|
| \(K_4\) | 778 | 323 | 19,130 |
| \(K_{3,3}\) | 9,995 | 694 | 37,726 |
| Triangular prism | 12,344 | 728 | 40,111 |

The independent script `verify.py` reconstructs the 74 legal words, checks the template indices, derives the failure lists from the matrices and compares all DIMACS clauses literally. The three supplied reverse-unit-propagation traces certify unsatisfiability of these formulas. The optional generator uses Python-SAT and Glucose4, and is unnecessary for checking the stored templates and traces.

Recompute the profiles and compare them line by line to `profiles.txt`. Then run the template checks and verify the three proof traces against the corresponding DIMACS files with a reverse-unit-propagation checker. Use C++20 with assertions enabled. The supplied seed list is sufficient to verify the family stated here. Coverage of every admissible initial piece up to a given order is a separate enumeration.

```
g++ -std=c++20 -O3 relay.cpp -o relay.exe
./relay.exe seed5.txt > recomputed.txt
python -B verify.py
```
