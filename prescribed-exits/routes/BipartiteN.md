# A split that works for every bipartite branch graph

Use the incidence convention of Joint.tex at path bound five. A state is a triple \((c,d,h)\) of bit, incident sum and capacity. The 22 states are in lexicographic order, indexed from 0. A set of indices has mask \(\sum_i2^i\). The direct relation is \(M\), and \(O(X,Y)\) gives the third entries of the allowed vertex words whose first two entries lie in \(X,Y\). Write
\[
                     N=4122429,\qquad U=4194303.
\]
Here \(U\) is the set of all states. The saturated states are 0 and 21.

**Theorem.** Let \(K\) be a connected simple cubic graph. Replace a nonempty set of edges by two-terminal pieces, with disjoint interiors, each admitting the exterior rectangle \(N\times N\). Let \(D\) be the spanning graph of direct edges, assumed triangle-free. Set \(F=\{v:\deg_D(v)=3\}\) and \(H=D[F]\). If \(H\) is bipartite then the expanded graph has \(\mathcal P_5\).

The theorem places no bound on the order of \(H\) or the lengths of direct chains. In particular every forest is allowed. Cycles of odd length in \(D\) need not be absent. A separate certificate below applies this theorem to the ordered 60-vertex piece.

## The route calculation

Delete the replaced edges for the calculation and offer \(N\) separately at both ends of each. Thus it is enough to solve the vertex words and direct edge relations. Every solution of this system extends through the pieces.

A link is a chain of \(j\ge2\) direct edges between vertices of \(F\), with internal vertices of degree two in \(D\). A chain to a leaf of \(D\) is a terminal. Count each incidence of a returning link separately. The relations between the states at the two ends of a chain satisfy
\[
       T_1=M,\qquad T_{j+1}[i]=M[O(T_j[i],N)] .
\]
The sizes of \(T_1,\dots,T_5\) are \(80,236,324,484,484\). The last two are full, and the recurrence therefore covers every length. In particular every link permits all four pairs of saturated ends. A length-two link between mixed ends works exactly when the bits agree. At a leaf the arriving mask at distance one is \(M[O(N,N)]=U\) and it stays full after any further step. Isolated vertices, paths without vertices of \(F\), and pure cycles are feasible by \(O(N,N)\cap N\ne\varnothing\), the terminal calculation and the diagonal of \(T_j\) for \(j\ge4\).

In each connected component on \(F\) using the edges of \(H\) and the links, choose a bipartition \(A,B\) of its edges of \(H\). Initially put every isolated vertex of \(H\) in \(A\). Write \(A_i,B_i\) for the vertices of degree \(i\) in \(H\). Saturate each \(a\in A\) with bit \(x_a\). Make all vertices of \(B\) mixed. The states offered by a direct saturated neighbor with bit \(x\) are \(C_x=M[21x]\), precisely the mixed states of bit \(x\).

At \(B_3\) the three neighboring bits must be nonconstant. At \(B_2\) with neighboring bits \(x,y\) the remaining mask is \(E(x,y)=O(C_x,C_y)\). At \(B_1\) with neighboring bit \(x\) the transition between its two outside positions has rows \(L_x[i]=O(\{i\},C_x)\).

Pair the two outside positions at each \(B_1\). Following links through those vertices gives routes ending at incidences of \(A\), at \(B_2\), or at terminals. There may also be circuits through \(B_1\) alone. Record a route by the sequence of its link lengths. With the assigned types, the complete list of constraints is as follows.

1. At \(B_3\) require the three neighboring bits to be nonconstant.
2. On a route between two saturated ends of bits \(a,b\) with lengths \(2,2\), let \(x\) be the incoming bit from \(H\) at the intervening \(B_1\). Require
\[
                         \operatorname{NAE}(x,1-a,1-b).
\]
Here \(\operatorname{NAE}\) means that the entries are not all equal.
3. On a route consisting only of twos between two \(B_2\) vertices, take the neighboring bits in \(H\) as a sequence of groups. The two end groups have size two and each internal \(B_1\) contributes a group of size one. Complement groups two, four and so on. Require the resulting list to be nonconstant.

All other routes and all circuits are free of constraints on the saturated bits. Repeated occurrences, even of the same variable in one list, are allowed.

**Finite verification.** The standard-library program BipartiteN.py generates the 22 states and 74 words. It uses seven endpoint masks, the two saturated singletons, the three \(E\) masks for neighboring sums 0, 1, 2, and the two masks \(L_x[U]\) at terminals of routes that contain links. A route with no link works by the full terminal mask.

For each prefix of pairs consisting of a link and a \(B_1\) transition, propagate the vector of seven reachable masks. Record whether the prefix is empty, whether it consists of one two-link followed by bit \(x\), and the possible pairs of starting and next bits for the alternating pattern in rule 3. These pairs start as \((0,1),(1,0)\). On appending a link of length \(j\) and bit \(x\), retain \((b,c)\) only if \(j=2\) and \(x=c\), replacing it by \((b,1-c)\). For every reached vector check all three possible final links, using length four for all longer links as well. Rule 2 forbids exactly the pair \(a=b=1-x\). For each retained pair \((b,c)\) a final two-link in rule 3 forbids the end sums \(2b,2c\). The program verifies exactly those failures, with 17 states at closure and 2,499 endpoint comparisons. For circuits the six products \(L_xT_j\) close under right extension at 22 Boolean matrices, all with a diagonal entry. These closure checks apply to arbitrary route lengths.

## Rank and the equality case

Each occurrence in a list consumes one position of a saturated vertex. No position occurs twice across the lists. A variable thus occurs at most three times, while each list has at least three entries. Every subfamily uses at least as many variables as lists.

We recall why strict inequality for every nonempty subfamily suffices. Give each list the coefficient rows of all its pair differences over the binary field. In each connected component of a subfamily's variable-list incidence graph these span the even-sum space on its variables, by a spanning tree in the graph of co-occurrences. The strict count applied separately to these components gives rank at least the number of lists. Independent representatives follow by induction. For a tight nonempty proper subfamily in the rank inequalities, solve it and quotient by its span. Adjoining that subfamily proves the remaining rank inequalities. Otherwise choose any nonzero representative and quotient by it, using the spare dimension in every remaining nonempty subfamily. The empty and one-list cases are immediate. Require the chosen pairs of signed bits to differ. The independent equations admit the required right sides.

Consider now a subfamily with equal numbers of variables and lists. Every list in it has length three and every variable uses all three positions in it. Hence only rules 1 and 2 occur. Each triple accounts for exactly one vertex of \(B_3\) or \(B_1\) respectively, and consumes all its incidences. At a \(B_3\) all three positions are direct edges of \(H\). At a \(B_1\) there is one edge of \(H\) and there are two links of length two to \(A\). Conversely all incidences of the involved vertices in \(A\) are used in those triples. Therefore the subfamily consists of entire components on \(F\) using the edges of \(H\) and all links. In each such component every edge and link goes between \(A\) and \(B\), and there are no terminals. The incidence graph of its triples is precisely that component, allowing multiplicities.

Work on one such connected component at a time. It contains a link, for a component consisting of cubic vertices whose edges are all direct would be a component of \(K\) disjoint from the nonempty replacement set. Removing even one triple from this component leaves strict inequality for every nonempty subfamily of the remaining triples. Indeed an equality case would require a whole connected component of the original incidence graph. We now show how to dispense with constraints in each possible case.

### An isolated vertex of \(H\)

If \(u\in A_0\), make it mixed instead. Its three links have length two and lead to vertices of \(B_1\). Remove their triples and solve all other triples by strict inequality. At \(u\) use a nonconstant triple of bits, choosing opposite bits for two links going to the same vertex if there is a repeated neighbor. There can be at most one repeated pair since a \(B_1\) has just two links. Use any valid capacities at \(u\).

When both links of an affected \(B_1\) go to \(u\), the opposite bits already ensure nonconstancy. Otherwise that \(B_1\) has two specified mixed inputs, its bit \(x\) from \(H\) and bit \(p\) from \(u\). Both admit all mixed states of those bits, the latter by the mixed rule for \(T_2\). Its other link goes to a saturated end. The finite calculation gives
\[
                     T_2[E(x,p)]\supseteq\{0,21\}
\]
for every \(x,p\). Thus all deleted triples are handled for every assignment of the remaining variables.

### A vertex of degree two in \(H\)

Suppose there is no \(A_0\) and some \(A_2\) is present. Interchange \(A\) and \(B\) on the whole component. It has no isolated vertex of \(H\), so the route calculation still applies. There is now a \(B_2\). No equality case is possible, since it would have to include the whole component and an equality component contains no \(B_2\). Strict inequality gives the assignment.

### Only degrees one and three in \(H\)

If an edge of \(H\) joins a leaf to a degree-three vertex, interchange the parts if necessary so this edge is \(uv\) with \(u\in A_1\), \(v\in B_3\). Each vertex of degree one in \(H\) still has two length-two links to leaves of the opposite part. In this case either orientation gives a component of triples of the form already analyzed.

Make \(u\) mixed. Delete the triple at \(v\) and the triples at the one or two vertices of \(B_1\) reached by the links of \(u\). No other triple uses its bit. Solve the remaining triples. Write \(y,z\) for the two bits now fixed at \(v\), and let \(x\) be the bit on \(uv\). Give that edge capacity four at each end and zero to the other positions of \(u,v\). With bits \(p,q\) at the two links from \(u\), the conditions are
\[
       s=x+y+z\in\{1,2\},\qquad x+p+q=3-s .
\]

If the links go to distinct leaves, each leaf can take either prescribed bit from \(u\) by \(T_2[E(x',p)]\supseteq\{0,21\}\) applied to its own bit \(x'\) from \(H\). If the two links go to the same leaf, write \(b\) for its already fixed bit from \(H\). We must in addition have \(\operatorname{NAE}(b,p,q)\). When \(y=z\), put \(x=1-y\) and take \(p,q\) opposite. When \(y\ne z\), put \(x=b\) and \(p=q=1-b\). These satisfy both equations and the extra triple. In the distinct-leaf case one may take an arbitrary dummy \(b\) in the same choices. No bit at any other vertex is changed.

Finally, suppose there is no edge of \(H\) from a leaf to a degree-three vertex. The component has a link and must be connected. Its degree-three vertices of \(H\), if any, could only be adjacent among themselves and have no links. Thus all vertices have degree one in \(H\). Set all saturated bits to zero. Every triple has form \((0,1,1)\), so the component works directly.

This completes the equality cases and the proof of the theorem.

## The ordered 60-vertex piece

Number its vertices as in candidate60.txt, with terminals 0 and 59 in that order. Put \(S_*=\{0,10,15,21\}\). Its exterior relation contains
\[
                        (U\times N)\ \cup\ (S_*\times U),
\]
where the full state set is denoted by its mask \(U\). In particular it contains \(N\times N\) in either orientation. The program Guards.py checks this lower bound without a SAT solver. Each row of guards.txt gives two internal terminal states followed by 60 indices of vertex words in the lexicographic list generated in BipartiteN.py. Positions at a vertex are ordered by increasing neighbor, with the free incidence last at a terminal. The program verifies the ten rows and uses their simultaneous complements. Applying \(M\) at both ends gives all 376 pairs of the displayed lower bound. It makes no claim about omitted pairs.

The same program checks connectedness after each edge deletion, the degrees, triangle exclusion and the failure of three-edge-colorability already on the subgraph induced by vertices 33 through 59. Consequently in the theorem, if \(K\) is bridgeless and at least one such piece is used, the expansion is a triangle-free snark. Bridgelessness follows by lifting cycles of the core through the connected pieces and by the assumed internal return paths in any other pieces. As usual for this conclusion, any other pieces are triangle-free and each internal bridge separates their two terminals. The five-vertex conclusion needs only the split condition. The theorem does not claim that the direct graph of every possible expansion has bipartite \(H\).

For reproduction run python -B BipartiteN.py and python -B Guards.py. Both scripts use only the standard library.
