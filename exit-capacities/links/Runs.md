# Restrictions at the ends of a link with the D1 bound

Use the reduction in Descent.md. In particular \(H\) is a connected link with two distinct nonadjacent terminal vertices \(x,y\). Every bridge separates \(x\) and \(y\). There is at least one input, and every input is either \(P\) or \(N\). A marked vertex is a vertex carrying such an input. All realizable internal terminal pairs lie in
\[
 D_1=\{(0,0),(21,21)\}\ \cup\ (B_0\times B_1),\qquad
 B_i=\{(b,d,h)\text{ mixed}: b=d-1\text{ or }h\le i\}.
\]
There is at least one realizable pair with both entries mixed. Assume the two-set assertion for every block of order strictly less than \(|H|\). This is available under the minimum-order hypothesis of Descent.md.

**Proposition.** The following restrictions are necessary.

1. Neither terminal carries an input. Each has at most one marked neighbor.
2. No path from \(x\) to \(y\) has only marked internal vertices.
3. A run of consecutive marked vertices starting immediately after \(x\) has length at most one. Such a run starting immediately after \(y\) has length at most three. If the run from \(y\) has length two or three, all its inputs are \(P\).

For the stronger bound \(D_0\) one may apply the conclusion for \(x\) at both ends by symmetry. In particular every endpoint run then has length at most one.

## The smaller systems used below

If a terminal carries an input, it has just one actual neighbor in \(H\). In a witness with both terminals mixed, first suppose this neighbor is mixed. Set both free bits at the terminal to the bit of the actual edge, making that terminal saturated. The remaining path is only shortened, and the other terminal stays mixed. This contradicts \(D_1\). If the neighbor is saturated with bit \(b\), assign bit \(b\) to the input and \(1-b\) to the free terminal incidence. This is an isolated mixed vertex and one can put two capacity units on each free position. Either input accepts its state, while the terminal is minority of capacity two, excluded even by \(B_1\). Both terminals therefore have degree two in \(H\), each with one free terminal incidence. Every marked vertex also has degree two, with a single input. All remaining vertices are cubic.

In the following operations we remove a connected patch containing one or both terminals and possibly some marked vertices. Each removed edge crossing to the remainder leaves one free contact there. If a terminal remains, its free terminal position counts as an additional contact. All unremoved marked vertices retain their inputs. The patches used below have either two crossing edges and both terminals inside, or two crossing edges with one terminal outside, or one crossing edge with one terminal outside. The remainder is connected. Indeed, a component with just one crossing edge and no remaining terminal would give a bridge of \(H\) separating neither terminal. Thus two components would be impossible. Every bridge of the remainder separates the contact positions into two nonempty sets, since otherwise the shore with no contacts would likewise give a bridge of \(H\) separating neither terminal.

Consequently one may put \(P\) on all but one of the contact positions and impose any single trial at the last one. The trial masks used here are
\[
 A_0=Q,\qquad A_3=M[3]\cup M[18],\qquad
 A_* = M[2]\cup M[17]\cup M[7]\cup M[12].
\]
Here \(Q\) denotes the mixed states. To see this, delete the bridges, root the tree at the trial and pass \(P\) or \(N\) upward. Every nontrivial leaf block has another free position besides its bridge, and every nontrivial internal block has at least two ports. The smaller-order assumption applies. A singleton with two \(P,N\) arrivals offers all states, including the case of multiple free positions at the same vertex. At the root the guaranteed exterior set contains trial 0, trial 3 and at least one of 2 and 7, giving each stated internal trial separately. This argument also applies after adding a single new vertex in the separated case below.

## Local calculations

All calculations are supplied in runs.py. At a contact with state \(a\) on the remaining side, the position on the removed side accepts \(M[a]\). Use \(V(a)=\{(i,j):(i,j,k)\in W,\ k\in M[a]\}\), where \(W\) is the 74-word table. For an input string \(w\), let \(R(w)\) be its path relation measured across the two end edges. Compute it by writing
\[
 B(X)=\{(i,j):(i,j,k)\in W,\ k\in X\},\qquad
 R(w)=M B(w_1)M\cdots M B(w_\ell)M
\]
with Boolean products.

First consider an \(x\)-to-\(y\) path with one to three internal vertices, all marked. Strip the entire path, including \(x,y\). Its two remaining contacts are \(a,b\), in order. For \(w=P\) use \(A_*,P\), for \(w=N\) use \(A_3,P\), and for every longer tested string use \(A_0,P\). For every such pair \(a,b\) there are \((i,s)\in V(a),(j,t)\in V(b)\) with \((s,t)\in R(w)\) and \((i,j)\notin D_1\). This excludes all 14 strings. The longer paths are covered by the one-sided test below.

Next suppose a terminal has two marked neighbors. Remove that terminal and the two neighbors. Neither neighbor can lead to the opposite terminal, by the length-one case just proved. The two marked neighbors are not adjacent to one another by triangle exclusion. Use \(P,P\) on the two contacts to their further neighbors, and \(A_3\) on the remaining terminal. For all four ordered choices of the two input masks and either choice of the removed terminal, a word at that terminal gives a pair outside \(D_1\). The script checks each of the two other positions against the corresponding one-letter relation \(R\).

For a one-sided test remove a terminal and a string \(w\) of successive marked neighbors in one direction. Put \(a\) at the remaining contact to the terminal's other neighbor, \(b\) at the far contact beyond the string, and \(c\) at the other terminal. The three masks in the table are for \(a,b,c\), respectively. Later parts of the run, if any, need not be removed.

| Removed terminal | Prefix \(w\) | Masks |
|---|---|---|
| Either | \(PN,NP,NN\) | \(P,A_3,P\) |
| Either | \(PPN\) | \(A_3,P,P\) |
| \(x\) | \(PPP\) | \(A_3,P,P\) |
| \(y\) | \(PPPP,PPPN\) | \(P,A_3,P\) |

For each indicated triple there is \((i,s)\in V(a)\) with \((s,b)\in R(w)\) and \((i,c)\notin D_1\) when \(x\) was removed, or \((c,i)\notin D_1\) when \(y\) was removed. These are legitimate patches. A return to the same terminal via only marked internal vertices would exhaust its entire connected component without reaching the opposite terminal. Reaching the opposite terminal exactly at the far contact is allowed. Its contact there and its terminal position then belong to the same vertex.

These tests exclude any run of three or more marked vertices at \(x\), including a terminal-to-terminal path with four or more marked internal vertices. At \(y\) the only remaining length-two and length-three strings are \(PP\) and \(PPP\). Every run at \(y\) has length at most three.

## Two P inputs at x

Write the local path as \(u,x,p_1,p_2,v\), where \(p_1,p_2\) are marked with \(P\). By the previous short-path test \(v\ne y\), and nonadjacency gives \(u\ne y\). After removing \(x,p_1,p_2\), put \(a,b\) at \(u,v\) and \(c\) at \(y\). Call \((a,b,c)\) good when there is \((i,s)\in V(a)\) with \((s,b)\in R(PP)\) and \((i,c)\notin D_1\). There are three cases.

* If \(u,v\) are distinct and nonadjacent, close their exposed contacts by adding a new vertex with input \(P\), adjacent to both. This smaller graph is simple and triangle-free. Any remaining bridge must separate \(y\) from both \(u,v\), and hence separates the trial position from the new input. The smaller-order argument gives trial 0 at \(y\). Deleting the added vertex now leaves \((a,b)\in R(P)\) and \(c\in Q\). All 4,640 such triples are good.
* If \(u=v\), remove that common vertex as well. If it had an input, its two incidences inside the patch would exhaust its actual degree and disconnect \(y\), which is impossible. Thus it has exactly one further neighbor. The relation on the newly exposed contact and \(c\) has all 484 pairs. Use \(A_0,P\).
* If \(u,v\) are distinct and adjacent, remove them both as well. Neither is marked. A marked \(u\) would give two marked neighbors of \(x\), and a marked \(v\) would give a length-three marked run from \(x\). Both therefore have a further neighbor. Use \(A_3,P,P\) at their further contacts and \(y\), respectively. Matching the two new words to one another and to a good triple gives a relation of size 7,944 containing this product.

The finite tests use ordered pairs throughout. They require no assumptions about how the remainder is built beyond the smaller-order hypothesis.
