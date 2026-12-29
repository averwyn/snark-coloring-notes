# The remaining two-port cases

Use the notation and hypotheses of GuardRepair.md, assertion 2. The exit \(r\in B\) and the input \(t\in A\) are unchanged degree-two vertices. Every other vertex is cubic in the incidence graph \(K\). The allowed seeds are the finite family of that note, including singletons. This supplement removes the lower bound on the number of nonsingleton seeds in assertion 2.

**Theorem.** For any number of seed substitutions on the cubic vertices of \(B\), the offer at \(r\) contains \(P\) or \(N\) when the input at \(t\) is \(P,N\) or the mask \(3733425\).

**Proof.** By GuardRepair.md we now need only the cases in which no seed is full and at most two are nonsingletons. We can always achieve a mixed exit by saturating \(A\), since the ordinary triples without the parity list satisfy strict surplus. Hence both saturated exterior states occur. In particular, making \(r\) saturated in a second assignment would prove the stronger offer \(\Omega\).

An attachment position of a guard is called strong here if, in its normalized profile, \(D_0=4194302\). Thus whenever the saturated choice zero fails, *every other state* is available. The word tests in GuardTips.cpp give the following three facts.

1. Every nonsingleton nonfull seed has at least one strong position. If it has only one, the seed admits a bit assignment with all three of its own terminal vertices saturated. These three bits need not agree.
2. A triple of profiles containing a strong position and a singleton admits the cubic correction in GuardRepair.md. A pair containing a strong position permits the input correction for every allowed input. This uses the same tests as the previous note, with the indicated hypotheses replacing positivity of weight.
3. The two-neighbor tests below all pass.

Write \(u,v\in A\) for the two neighbors of \(r\), called the tips. If both parities of the pair at \(u,v\) are attained with \(A\) saturated, we are done. Otherwise prescribe the missing parity as in GuardRepair.md. If a strong position reaches any vertex of \(A\) other than \(u,v\), apply fact 2 there. Indeed, at an unmarked cubic vertex at least one of the three incident pieces must be a singleton since there are at most two nonsingletons and the incidence graph is simple. At \(t\) use the input correction. Thus we may assume that **all strong positions reach the tips**.

If all nonsingletons have only one strong position, use fact 1. Put a variable on each vertex of \(B\), choosing a bit or its complement for each singleton, including \(r\), and choosing the stored terminal triple or its complement at each substituted piece. Every edge to \(A\) therefore comes from a saturated vertex and presents a prescribed sign of the corresponding variable. Require nonconstant signed triples at the cubic vertices of \(A\). No subfamily can be tight by the incidence count and connectedness, since \(t\) does not impose a triple. The rank rule gives a solution. At \(t\), choose a mixed word with the two incoming bits and a free state in the requested input, checked directly for all three masks. This makes \(r\) saturated and applies also to the case with no nonsingletons.

In the remaining case some seed \(H\) has two or more strong positions. It must have exactly two, both facing the tips. Write \(z\in A\) for the neighbor at its third position. Choose an ordering of its first two positions matching \(u,v\). For a fixed saturated bit \(\gamma\) at \(z\) let \(T_H^\gamma\) be the binary relation of possible exterior states at \(u,v\), in that order.

Omit the list of \(H\) and solve the remaining lists with the prescribed missing parity. This is possible by GuardRepair.md. Denote the resulting saturated bits at \(u,v,z\) by \(x,y,\gamma\). The pair \((21x,21y)\) is absent from \(T_H^\gamma\). We will keep all vertices of \(A\) except \(u,v\) saturated with their chosen bits. Each tip has two positions leading to \(r,H\), and one remaining side position. There are two cases.

**Independent side positions.** If the two positions do not lead to the same piece, each offers a mask. The possibilities are the input mask if a tip equals \(t\), a singleton profile entry, or a profile entry of another nonsingleton. In the last case the second seed meets only one tip and hence has a unique strong position, facing that tip. Only one nonsingleton beyond \(H\) exists. Thus at least one of the masks comes from a singleton or a free input. Let the two masks be \(p,q\). We know \(21x\in p,\ 21y\in q\).

If both masks also contain the opposite saturated states, flip both tips. This preserves their parity, and \(H\) now accepts the pair since it forbids only a single complementary class of triples. Consequently the required parity at \(r\) is attained. Otherwise the verifier finds \(\beta\in\{0,1\}\) and words \((i,j,k),(s,t',w)\) such that
\[
 (i,s)\in T_H^\gamma,\qquad j\in p,\quad t'\in q,\qquad
 k,w\in M[21\beta].
\]
The words go at \(u,v\) and the singleton \(r\) is saturated with bit \(\beta\). All other pieces can be realized separately.

**Shared side positions.** If the side positions meet the same piece \(J\), it is a cubic singleton or the second seed. Its third position cannot be strong since its third neighbor is neither tip. Write \(\eta\) for the fixed saturated bit at this third neighbor. This neighbor may equal \(z\). Here \((21x,21y)\in T_J^\eta\). The verifier finds the same pair of words as above with \((j,t')\in T_J^\eta\) in place of the two separate mask tests. Again saturate \(r\) with bit \(\beta\). The conditions on \(H,J\) are simultaneous but their internal choices are disjoint.

This completes the proof. The theorem restricts individual seeds and the incidence representation, with no size bound on \(K\). Repeated substitutions through simple cubic bipartite layers as in the closure lemma can also be flattened before using this proof. In the flattened bipartite incidence graph, the remaining vertices of the deleted vertex's side join \(A\) and the vertices on the seed side join \(B\). The only degree-two vertices are still \(r,t\). Each layer with its deleted vertex is connected by cubic bipartiteness and bridgelessness. Every internal bridge separates attachments and has a return path through the outside because deleting a vertex of a bridgeless subcubic incidence graph leaves it connected. Cycles lifting from the original graph give return paths on the attachment edges. Simple layers and distinct external neighbors preserve simplicity.

## Verification

Compile with C++20 and assertions enabled. No external tables are needed.

~~~text
g++ -O3 -std=c++20 GuardTips.cpp -o tips
./tips
~~~

The ordered generator and bit search are the same as in GuardTriples.cpp, with an additional record of simultaneous saturation of the three internal terminals. For the binary relation the third terminal must be mixed with free bit \(\gamma\), facing its saturated neighbor. Capacities at the other two terminals can be maximized individually unless they are endpoints of the same mixed path. On a path of order \(p\) with both endpoints exposed the total available budget is \(5-p\). The code uses every split of that amount, each feasible by assigning capacities \(j-1+s,5-j-s,0\) at vertex \(j\), with \(0\le s\le5-p\). Distinct ordered terminal labels are checked explicitly.

Of the 72 nonfull nonsingleton ordered search leaves, all six permutations are tested. Eighteen permutations have one strong position and all eighteen admit the required simultaneous internal saturation. For fact 2, the code tests 91 ordered pairs with a strong first entry and arbitrary second entry against the singleton and against all three input masks. For fact 3, five distinct primary binary tables and eight shared-side tables suffice. There are 80 shared cases and 450 independent cases, including 240 where flipping both tips suffices. The recorded output is in tips.txt.
