# An adjacent exceptional edge with seven distinct contact parts

Assume \(H=G-r\) is bridgeless and \(H-uv\) bipartite with \(x\in A\), \(y,u,v\in B\), \(y\notin\{u,v\}\), where \(r\) has neighbors \(x,y\). Suppose \(xu\) is an edge, and let \(p\) be the other neighbor of \(x\) in \(H\). Let \(p,u,v\) be cubic. We use the **\(A\)-side** system on \(A-\{x\}\), with ordinary triples on the cubic vertices of \(B-\{p,u,v,y\}\). The positions are
\[
             b,c\text{ at }p,\quad i\text{ at }u,\quad
             j,k\text{ at }v,\quad Y_1,Y_2\text{ at }y.
\]
Products use actual spins. A phase is a maximal tight part after choosing its saturated pattern and its complement.

**Theorem.** If these seven positions occur in seven different phases then either \(r\) is saturable or it has minority capacity at least three. No exclusion of subgraphs of difference two or three is needed.

## Two local tests

Use \(p,x,u,v\) as a mixed path with the free input of \(x\) chosen to agree with the exposed input of the isolated mixed \(y\). When this succeeds, \(r\) can be saturated. We also allow \(Y_1=Y_2=-X\), with \(x\) saturated at \(X\), provided the triple \(X,b,c\) is nonconstant and the mixed edge \(uv\) fits. In this case the edge \(ry\) works with spin \(X\) on both edges at \(r\) and \(-X\) in the free position, of minority type with capacity three. Call a list of seven spins successful if either of these tests passes.

The following finite statements are checked in FiveContacts.py by direct enumeration of the incident words.

1. With either of \(b,c\) and any one other position among \(b,c,i,j,k\) freely assignable, any fixed values of the other five positions admit a successful list.
2. Let \(t\) be any one of \(i,j,k\). Consider two sets of assignments. The first concerns the four spins \(b,c\) and the two other members of \(i,j,k\). It is nonempty, closed under simultaneous complementation, and for each of the four coordinates some pair of assignments differ just at that coordinate. The second set concerns \(b,c,t,Y_1,Y_2\). For every specified triple \(b,c,t\) and every chosen coordinate of this triple, there is a pair of assignments realizing the triple and the triple obtained by flipping that coordinate, with \(Y_1,Y_2\) unchanged. Then a successful list exists by combining the sets at equal \(b,c\).

For the second statement, normalize \(b=+1\) in the first set and enumerate all \(255\) nonempty subsets of the eight remaining sign patterns before restoring their complements. Exactly \(117\) sets pass the single-flip requirements. For each and each choice of \(t\), one can find a triple and a coordinate such that for **every** fixed pair \(Y_1,Y_2\), at least one of the two triples works with an assignment of the first set. These are the \(351\) tests in the script. It uses the full 74 words including the capacity constraint on every mixed edge.

## Reserving two phases

To reserve two phases independently of all other phases, delete both from the ordinary triples, requiring a split in the remaining pair of each affected triple. If a triple meets both reserved phases, its three phases and the triple itself already form a nonsingleton subgraph of difference two containing both. Otherwise, failure of the forest rule in the shortened system also gives such a subgraph. Restore both phases at a violating nonempty row set. Its difference is at most two and, since nonsingleton tight subgraphs do not exist in the original phase system, is exactly two. Whenever the reservation works, any signs on the two phases are now possible.

Thus under a failure of the theorem, for every pair in test 1 there is a nonsingleton subgraph of difference two containing that pair. Use inclusion-maximal such subgraphs. Distinct ones have at most one phase in common since otherwise their intersection has difference at least two and their union would still have difference two. Each of these subgraphs is connected. Indeed two components would have to be two isolated phases and neither would use a row. A phase in such a subgraph therefore has at least one incidence in it, and different maximal subgraphs through the phase use different incidences.

Let \(P\) be the maximal one through \(b,c\). It cannot contain all of \(i,j,k\). Its six spare positions would then leave at most one edge out on adjoining \(p,x,u,v\), still omitting \(y\). Each of \(b,c\) has at most two ordinary incidences. Hence at most one further maximal subgraph goes through \(b\), and likewise for \(c\). Every member of \(i,j,k\) outside \(P\) must lie in both these further subgraphs by test 1. These are different since \(P\) is the unique one through \(b,c\). Therefore exactly **one** member \(t\) of \(i,j,k\) is outside \(P\).

The six slots of \(P\) are exhausted by the four named contacts in it and the two incidences leaving \(P\) at \(b,c\). In particular both \(Y\) positions are exterior. Each of \(b,c\) has exactly one remaining incidence in the exterior. Delete the rows and the other phases of \(P\), retaining these two phases.

## Combining independent assignments

Any one of the four designated phases in \(P\) can be reserved in \(P\) alone. Indeed restoring it to a violating row set after shortening would give a nonsingleton tight subgraph. This proves the first hypothesis of test 2 for the set of all assignments of \(P\) on those coordinates.

In the exterior the three phases \(b,c,t\) can be prescribed simultaneously. No subgraph of difference two can contain all three, as its union with \(P\) would have difference two and contain all five contacts. The singleton property of tight components remains true. Thus Hall's condition matches all exterior triples to distinct phases outside \(b,c,t\). Direct arcs from each matched phase to the other two in its triple. Fix a chosen phase \(d\) in \(b,c,t\). Every matched phase reaches an unmatched phase different from \(d\). Otherwise the phases unable to do so, together with their matched triples, form a nonsingleton tight subgraph with \(d\) the only unmatched phase.

Assign all unmatched phases their requested values or arbitrary values if unrestricted. Each matched phase takes a value opposite in its triple to a successor one step nearer an unmatched phase other than \(d\). This satisfies the signed triples without using the value of \(d\). Thus changing \(d\) alone is possible with the same \(Y_1,Y_2\). This is exactly the second hypothesis of test 2. Combining the assignments at \(b,c\) proves the theorem.
