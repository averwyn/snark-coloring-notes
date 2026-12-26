# Two arbitrary subdivisions and a prescribed exit

We use the states of Joint.tex, with path bound five. Put \(Z=\{0,4,9,14,19,21\}\) in state indices. These are the two saturated states and the four mixed states of capacity exactly three. Both masks \(P=3995577\) and \(N=4122429\) contain \(Z\). Let \(K\) be a connected simple bipartite cubic graph with no cut of size at most three having a cycle on each side. Then \(K\) is three-edge-connected, since a nonempty forest on \(n\) vertices with \(c\) components has boundary \(n+2c\) in a cubic graph.

**Theorem.** Suppose \(K\) has girth at least six. Subdivide any two distinct edges once each. Choose either new vertex as the output port and offer any mask containing \(Z\) at the other port. Then the output offers every one of the 22 parent states. The two edges need not be independent.

Here the parent states are measured across a direct edge from the output. In fact the subdivided graph in this theorem is nonbipartite. Removing the two original edges leaves a connected graph by three-edge-connectivity, so its bipartition is fixed up to interchange. Each subdivision would require the endpoints of an original edge to have the same color.

We prove the following more general assertion. Choose a set \(S\) of at least two edges and subdivide each once. Fix one of these edges \(uv\), and denote its new vertex by \(r\). Orient the bipartition \(A,B\) of \(K\) so that \(u\in A,v\in B\). Write \(T\subseteq B\) for the set of ends of edges in \(S\) on that side. Assume the following.

1. The ends in \(B\) are all distinct, so \(|T|=|S|\). Multiple edges of \(S\) may meet a vertex of \(A\).
2. At \(u\), every edge outside \(S\) leads to a vertex outside \(T\).
3. Only if \(|S|=2\) and just one edge of \(S\) meets \(u\), assume that the other two neighbors of \(u\) have no common neighbor besides \(u\).

For this assertion no girth condition other than simplicity and bipartiteness is needed. At each new port except \(r\), independently allow any mask containing \(Z\), in particular any mixture of \(P\) and \(N\). Then every parent state is attainable at the prescribed exit \(r\).

For the theorem, if the two edges share an endpoint, take it as \(u\). Otherwise orient \(uv\) to satisfy condition 2. If neither orientation worked the two cross edges between endpoints of the two selected edges would both be present, giving a four-cycle. Condition 3 also follows from the girth. More generally, for an induced matching of size at least three all three hypotheses hold for every chosen output, even with four-cycles.

## Linear selection and the local rules

All notation for sums below refers to ordinary integer sums unless an equation is explicitly imposed modulo two. At a saturated vertex all incident bits are one variable and all capacities are zero. A mixed vertex with three saturated neighbors needs a nonconstant triple of bits and can allocate capacity four to any one incidence. Two adjacent mixed vertices with four outside bits can be solved when the four bits have odd total parity. Exactly one side then has repeated outside bits. Put the opposite bit on their common edge. The sums become one and two, and the edge may take capacity four at both ends. If one of the four positions is a new port with mask \(Z\), choose its bit to obtain odd parity. Give that port capacity three and its end of the common edge capacity one. The opposite end keeps four there, and the other outside positions have zero capacity. Thus a pair with one free port imposes no constraint on the three other outside bits.

For clarity we give the linear argument used to meet all remaining constraints. There are saturated variables and ordinary nonconstant triples. There can also be mandatory parity rows with prescribed right sides. For a selection \(I\) of triples, take the incidence graph on all variables and the selected triples, including isolated variables. In a component \(C\) write \(p_C\) for the number of variables, \(s_C\) for the number of triples and \(k_C=p_C-s_C\). Let \(d\) be the dimension of the space of combinations of the mandatory rows whose sum over the variables in each component is even. We use the sufficient condition
\[
                     d\le\sum_C(k_C-1)                     \tag{1}
\]
for every \(I\), assuming independent mandatory rows. Duplicated rows with the same right side may be discarded.

Indeed the pair differences available at the selected triples span, component by component, the even-sum spaces on the variables, by a spanning tree. Modulo the mandatory rows their rank is \(\sum_C(p_C-1)-d\), at least \(|I|\) by (1). Choose one difference per triple independently in the quotient. This follows by induction on the lists of differences. If a proper nonempty subfamily is tight, select in it first and quotient by its span. Adjoining the tight family proves the remaining inequalities. Otherwise choose a nonzero representative and quotient by it, using the spare dimension in each remaining nonempty subfamily. The empty and one-list cases are immediate. Prescribe one as the value of the chosen differences. The independent equations are consistent for every choice of right sides.

In all uses below the triples are genuine cubic vertices with all three neighbors saturated. Every variable has at most three incident positions. Thus \(k_C\ge1\), since equality at zero would imply a closed cubic component in the subdivided graph by consuming all the incidences of every variable in \(C\). Such a component is impossible by connectedness and the presence of ports. In particular in the absence of mandatory rows (1) is automatic.

## A mixed output

Saturate the original part \(A\). The vertices of \(T\) form disjoint mixed pairs with their new ports, by condition 1. Treat \(r\) like a port with mask \(Z\) for this step. All other vertices of \(B\) give ordinary triples. There are no mandatory rows, proving that \(r\) can be mixed.

## A saturated output

Let \(k\in\{1,2,3\}\) count the edges of \(S\) incident with \(u\). Saturate all of \(A\setminus\{u\}\) and all \(k\) new ports at \(u\). Make \(u\) and the vertices of \(B\) mixed. Each of the other new ports gives the unconstrained pair described above with its original neighbor in \(B\). These pairs do not touch \(u\) by condition 2. Here and below the phrase “do not touch” means that neither of the vertices of such a pair is adjacent to \(u\).

For \(k=3\) all remaining mixed vertices, including \(u\), give ordinary triples, so the result follows immediately.

### Two selected edges at \(u\)

Write \(r,r'\) for the new ports at \(u\), and \(b\) for the third neighbor of \(u\) in \(K\). There is just one additional mixed pair \(u,b\). Impose odd parity on its four outside bits. This is one nonzero mandatory row involving both \(r,r'\) and the two other neighbors of \(b\).

If \(d=1\), the component \(C\) containing variable \(r\) must contain at least one more variable of this row. In particular it is nonsingleton. If it contains \(r'\), then \(3k_C\) unused incidences include at least two each at \(r,r'\), so \(k_C\ge2\). Otherwise suppose \(k_C=1\). Delete \(r\) from \(C\). The remaining subgraph lies in the original \(K\), with \(s_C\) vertices in each part and \(3s_C-1\) edges. Indeed \(r\) has its one possible edge in the selected incidence graph and all other edges of \(C\) are original. Thus its boundary in \(K\) has at most two edges. The set is nonempty and omits \(u\), contradicting three-edge-connectivity. In every case (1) holds.

### One selected edge at \(u\)

Write \(p,q\) for the two neighbors of \(u\) in \(K\) other than \(v\). The mixed path \(p,u,q\) has four outer bits \(a,b,c,d'\) coming from its neighbors in \(A\setminus\{u\}\). Variables at repeated neighbors retain the same bit. Put \(h=a+b+c+d'\). Impose the two mandatory rows
\[
                     h\equiv 1,\qquad y+z\equiv 1\pmod2,
\]
where \(y,z\) are the two bits seen at \(v\) apart from the bit of \(r\). The latter equation ensures that \(v\) is mixed for either bit of \(r\). There is no need to use the new saturated port \(r\) as a variable in the linear problem.

To see the local effect, put \(s=1\) for \(h=1\) and \(s=2\) for \(h=3\). Give the edges \(pu,qu\) bits \(s-a-b,s-c-d'\) and the port \(r\) bit \(2-s\). All are bits. The two ends have sum \(s\) and the middle has sum \(3-s\). At \(u\) put two units on each edge of the path. At \(p,q\) put four units toward \(u\). The other capacities there are zero. This establishes all local requirements.

It remains to justify (1). The variables are precisely \(A\setminus\{u\}\) and the ordinary triples are the vertices in \(B\setminus(T\cup\{p,q\})\). For every selection \(I\), the incidence graph is a subgraph of \(K\). A nonsingleton component \(C\) cannot have \(k_C=1\). Indeed it would have \(3s_C\) edges on \(2s_C+1\) vertices with \(s_C\ge1\), hence a cycle, and boundary three. The complement contains at least \(u,v,p,q\) and another vertex of \(T\), and also contains a cycle by the degree sum. This contradicts the cyclic cut hypothesis.

The second mandatory row has support two. The first has support four unless \(p,q\) have another common neighbor besides \(u\). They cannot have two more common neighbors. Otherwise the resulting \(K_{2,3}\) has boundary three, forcing its complement to be a single vertex by the cyclic cut hypothesis. Then \(K=K_{3,3}\), incompatible with condition 2 when \(k=1\) and \(|T|\ge2\). Thus the first row is nonzero, and if the two rows coincide their right sides agree.

When all components are singletons we have \(d=0\). Otherwise the desired rank bound can fail only for two independent rows, \(d=2\), and exactly one nonsingleton component \(C\) with \(k_C=2\). Both row supports must be contained in this \(C\) since each row vanishes on every singleton. Its boundary in \(K\) has size six.

If all four outer neighbors at \(p,q\) lie in \(C\), the six edges from \(C\) to \(p,q,v\) exhaust its boundary. Adding \(p,q,v,u\) gives a closed part of \(K\) that misses another vertex of \(T\). This is impossible.

The only other possibility is a repeated neighbor \(x\notin C\) of \(p,q\), whose two contributions cancel in the first row. By condition 3 we now have \(|T|\ge3\). Adjoin \(p,q,v,u,x\) to \(C\). At least nine edges become internal, four from \(C\) to \(p,q,v\), three from \(u\) and two from \(x\) to \(p,q\). Its boundary is at most \(6+15-18=3\). The enlarged set contains a four-cycle, and its complement contains at least the two other vertices of \(T\), so cannot be a forest. This is again impossible. The proof of (1) is complete.

All ports use only states in \(Z\), including the output port itself. Simultaneous complementation preserves \(Z\). A saturated output and its complement cover all mixed parent states. A mixed output and its complement cover both saturated parent states. This proves the theorem.

## Examples and checks

For each integer \(n\ge7\), take the two parts \(a_i,b_i\) indexed modulo \(n\), joining \(a_i\) to \(b_i,b_{i+1},b_{i+3}\). The six nonzero ordered differences of the offsets \(0,1,3\) are distinct modulo \(n\), so there is no four-cycle. The edges of offsets 0 and 1 give a Hamiltonian cycle with \(a_i\) in position \(2i\) and \(b_{i+1}\) in position \(2i+1\). Each other edge joins an even position to the position five steps forward.

Any cut of size at most three has exactly two cycle edges, so the smaller side is a cyclic interval of length at most \(n\). If its length is between two and five, each vertex of the interval has its off-cycle edge leaving the interval. If its length is at least six, at least two of its first five vertices have odd positions. Their mates lie five steps back, outside the interval because its complement has at least \(n\) positions. Thus either kind of interval gives a cut of size at least four. Only singleton cuts can have size three. The theorem therefore provides nonbipartite two-port examples for every even order at least 16.

Run python -B Subdivided.py alongside BipartiteN.py. It checks every pair of subdivisions and both choices of output on the bases above for \(n=7,8,9\). It also checks larger subdivision sets for all three star sizes on those bases and on the four-cycle-containing graphs with offsets \(0,1,-1\) for \(n=6,8\). For each base it checks all edge removals of size at most three, excluding the trivial three edges at a vertex. In 1,940 output requests it constructs 3,880 full assignments, checking all vertex words, direct relations and free masks and the full offer obtained by complementation.
