# Adjacent branch vertices with a bipartite induced graph

This note uses the split rules of the independent uncovered vertices theorem in Mixed.tex. At vertices of direct degree two the split gives mask \(P=3995577\). Elsewhere each split gives the prescribed \(P\) or \(Q=2097150\). There is no direct triangle. Write \(D\) for the direct graph, \(F\) for its vertices of degree three, and \(H=D[F]\). Suppose \(H\) is bipartite, with parts \(A,B\) chosen so every isolated vertex of \(H\) belongs to \(A\). A subscript on a part denotes degree in \(H\), so \(B_1\) consists of leaves of \(H\) in \(B\).

The following conclusions are proved below.

* If \(H\) is a union of even cycles, the five-vertex bound always holds, with arbitrary lengths of the remaining chains and all allowed masks at degree-one ends.
* More generally, suppose \(H\) consists of paths, isolated vertices and even cycles. Assume none of the three forbidden types of routes defined below occurs, and the length-three links with both ends in \(A\) form a matching. Then the same conclusion holds. For a union of even-length paths one may take all their leaves in \(A\), so the three route exclusions are automatic.
* Suppose \(H\) is any bipartite graph without a cubic component, in particular any forest. Assume the same three route exclusions. Form the graph \(J\) on all of \(A\) using just the length-three links with both ends in \(A\). If \(J\) is bipartite and the sum of the \(H\)-degrees in each of its components is at most two, the bound holds. This permits arbitrary adjacent branch vertices in a tree. For example, for splits \(P\times P\), if every link between branch vertices has length at least four apart from the edges of \(H\), these hypotheses hold automatically when \(H\) is bipartite without a cubic component.

The last two conditions are convenient sufficient tests. We first give an exact reduction for a prescribed choice of saturated and mixed vertices of \(F\). The reduction also gives a rank test covering other cases.

## Routes and constraints

Decompose \(D\) into chains with internal vertices of degree two, cycles of degree-two vertices, and isolated vertices. At a branch vertex each end of a chain is counted separately. A chain between branch vertices outside \(H\) is a **link**. Its length \(j\) in edges is at least two. A chain from a branch vertex to a degree-one vertex is a terminal. It is **weak** if it consists of one edge and the two split offers at the degree-one end are \(P,Q\) in either order. We write \(R\) for this terminal type.

Outside \(H\), trace the links and terminals through vertices of \(B_1\), pairing the two outside incidences at each such vertex. Stop separately at each incidence of \(A\), at each vertex of \(B_2\), or at a terminal. The results are routes and closed circuits. A route records just the sequence of link lengths. Terminal chains contribute no symbol.

**The three excluded routes** are given in the following table, up to reversal. The notation \(3^*\) means an arbitrary number of threes, possibly zero.

| Ends | Sequence of lengths |
|---|---|
| \(A,A\) | \(2\,3^*\,2\) |
| \(A,R\) | \(2\,3^*\) |
| \(R,R\) | \(3^*\) |

In particular two weak terminals at the same \(B_1\) form an excluded route.

**Reduction.** Require \(A\) to be saturated and \(B\) mixed. Give each \(a\in A\) a bit \(x_a\). Under these requirements the split instance is feasible exactly if there are no excluded routes and the following conditions on the bits can be met.

1. Across each link of length three with both ends in \(A\), the two bits differ.
2. At each \(B_3\), the three neighboring bits are nonconstant.
3. Consider a route with ends \(u,v\in B_2\) consisting entirely of links of length two. List in order the two neighboring bits in \(H\) at \(u\), the one neighboring bit at each internal \(B_1\), then the two neighboring bits at \(v\). Treat each end pair as one group and each interior bit as a group. Complement all bits in the second, fourth and subsequent even-numbered groups. The resulting list must be nonconstant.

All lists count occurrences. A bit can appear twice with either sign.

## Verification of the reduction

Use the 22 incidence states, word set \(W\), direct relation \(M\) and operation \(O\) of Mixed.tex. For a link of length \(j\) the relation \(T_j\) satisfies
\[
 T_1=M,\qquad T_{j+1}[\{i\}]=M[O(T_j[\{i\}],P)].
\]
All lengths at least six have the full relation. A terminal gives one of three masks
\[
 R=3729201,\qquad Y=4126653,\qquad U=4194303.
\]
At length one the masks for \(P,Q\), for \(Q,Q\) and for \(P,P\) are respectively \(R,Y,U\). Longer terminals give \(U\). The isolated vertices, chains with no branch vertex and pure cycles are feasible by the independent uncovered vertices theorem's chain calculation, repeated in PathRanks.py.

The two masks \(C_0=M[\{0\}]\) and \(C_1=M[\{21\}]\) consist of all mixed states with the indicated bit. At \(B_3\) feasibility is precisely condition 2. At \(B_2\), two neighboring bits \(x,y\) leave mask \(O(C_x,C_y)\) at the remaining incidence. At \(B_1\) with neighboring bit \(x\) the transition between the two outside incidences is
\[
                   L_x[\{i\}]=O(\{i\},C_x).
\]
These are exact transitions. The three incidences of a saturated vertex all use a fixed state, so after its bit has been chosen its different routes can be solved independently.

The standard-library program PathRanks.py checks all route outcomes by finite closure. It needs the project module check.py. For a route with at least one link, the endpoint masks are the two saturated singletons, the three \(B_2\) masks for neighboring sums 0, 1, 2 and six terminal masks \(L_x[Z]\) for \(Z=R,Y,U\) and \(x=0,1\). The latter include the transition at the incident \(B_1\). For a route with no link, every terminal works at \(A\) or \(B_2\) and the only failure at \(B_1\) is two weak terminals.

Starting with all eleven endpoint masks, the program propagates the vector of reachable masks through prefixes of pairs \((T_j,L_x)\). A descriptor records whether the prefix is empty, whether its lengths are all threes and whether they have form \(2\,3^*\). It also stores the pairs \((s,t)\) of bits for which the prefix has only twos and the initial bit \(s\), the successive interior bits and the next required bit \(t\) alternate. Initially these pairs are \((0,1),(1,0)\). On a step \((j,x)\) retain only pairs with \(j=2\) and \(x=t\), replacing their second bit by \(1-t\). For each possible last link the program compares all endpoint failures with precisely the three excluded routes, the equal-bit failure of condition 1 and the alternating failure of condition 3. The closure has 19 states and checks 11,495 endpoint pairs. For closed circuits the products of the ten steps \(L_xT_j\) close at 22 matrices, all with a diagonal entry. This proves the reduction for arbitrary lengths.

## Rank and the two structural cases

If \(J\) is bipartite, condition 1 identifies all bits in a component of \(J\) up to fixed complements. Use one variable per component. Conditions 2 and 3 are now signed nonconstant lists. For every nonempty subfamily suppose its number of distinct variables exceeds its number of lists. Then one can select a pair of positions in each list so that the coefficient rows of the pair differences are independent over the binary field. Indeed within each connected component of a subfamily's incidence graph, all possible differences span the even-sum space of its variable set. This follows by joining positions in each list and taking a spanning tree on the variables, regardless of the fixed complements. By the assumed inequality applied to each component, the sum of these dimensions is at least the number of lists. The independent representatives lemma proved in Mixed.tex applies. Prescribe different signed bits on each selected pair. Independence ensures a solution for all the resulting right sides.

A useful sufficient check gives each occurrence in a list of length \(m\) weight \(1/m\). Suppose each variable receives total weight at most one. Any subfamily then has at least as many variables as lists. Equality requires every one of its variables to have total weight one, with all its occurrences in that subfamily. Thus a tight subfamily must consist of whole components of the incidence graph on variables and lists.

**Forests and other bipartite branch graphs.** Under the third set of hypotheses above, each variable has at most three occurrences. Indeed a nontrivial component of \(J\) accounts for at most two edges of \(H\), and each edge of \(H\) supplies at most one occurrence. An isolated vertex of \(J\) has degree at most three in \(H\). Every list has at least three entries. A tight subfamily could therefore contain only triples, and each variable would come from a single vertex of \(A_3\) with all its neighbors in the corresponding \(B_3\) set. These vertices would give a cubic component of \(H\), which was excluded. The rank test proves the claim.

**Paths and even cycles.** Under the second set of hypotheses there are no triples. Each variable has at most four occurrences, since the length-three links in \(J\) form a matching and each vertex has degree at most two in \(H\). Every list has at least four entries. A tight subfamily must consist entirely of four-entry lists, and each of its variables comes from a pair of \(A_2\) vertices linked by a length-three link. Both \(H\) edges of each of these vertices lead to \(B_2\) vertices in the subfamily. Each of those \(B_2\) vertices has its outside link of length two to another such \(B_2\), with no intermediate \(B_1\). Thus all three incidences of every involved vertex of \(F\) are accounted for. No link or edge of \(H\) joins the involved set to its complement.

Interchange \(A\) and \(B\) on each such tight component. Its length-two links now run between saturated vertices and its length-three links between mixed vertices. It has no constraints of types 1, 2 or 3 and no excluded route. The other components meet the strict rank test. This proves the five-vertex bound. This interchange changes the prescribed saturation pattern and is used only for the existence assertion. When \(H\) consists of even cycles, all vertices have just one outside incidence. Both the matching and the route assumptions follow immediately.

## A limitation of the prescribed rectangles

Take two adjacent branch vertices with two degree-one neighbors each in \(D\). Join the four leaves cyclically by four split edges using \(P\times P\) and \(Q\times Q\) alternately. Every leaf gives the weak terminal \(R\). At each branch vertex
\[
                     O(R,R)=\{0,21\}.
\]
A direct edge does not allow both ends saturated. Thus even a single adjacent pair of branch vertices defeats the unrestricted assertion in the prescribed split model. An actual piece may supply extra states beyond its chosen rectangle. This obstruction does not assert failure of the original conjecture for any snark.
