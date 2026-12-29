# One endpoint of the exceptional edge is a terminal

Let \(G,r,H=G-r,x,y\) be a block, its exit, the deletion and its two terminals as in *Simultaneous saturation after deleting an exit*. An ordinary input is a \(P\) or \(N\) mark. Suppose \(H\) is nonbipartite, \(f=uv\) is an edge of \(H\), and \(J=H-f\) is bipartite with classes \(A,B\), where \(x\in A\), \(y,u,v\in B\). In particular the terminals are in opposite classes of \(J\).

**Theorem.** If \(y=u\), the terminal alternative holds. In fact for any prescribed \(\eta\in\{0,1\}\) there is an assignment on \(H\) with either \(x,y\) both saturated or \(x,y\) both mixed and their two exposed bits having XOR \(\eta\). For \(\eta=0\) reinserting \(r\) gives the ordinary terminal alternative. There is no cut assumption on \(H\) and no order bound. The constructions use mixed paths of order at most three.

We use the ordinary nonconstant triple incidence lemma and the two local path rules of the bipartite deletion proof. For a subgraph consisting of selected variables and triples with all their neighbors, its difference is the number of variables minus the number of triples. The unused variable positions are three times this difference. Each nonempty subgraph has positive difference, since a closed cubic component would miss the exit. A connected subgraph of difference one is tight. A single even row with any prescribed right side is feasible unless some subfamily of ordinary triples, retaining all variables, has only tight incidence components and the row has even multiplicity on each. Two tight subgraphs meeting at a variable have tight union by counting the difference on their intersection and union. Hence maximal tight pieces partition the variables.

## The one-row construction

Every odd cycle of \(H\) contains \(f\), so \(u=y\) is cubic in \(G\) and its other neighbor in \(H\) is a vertex \(a\in A\). We have \(a\ne x\) by triangle exclusion at \(r\). Make \(B\setminus\{u\}\) saturated and all remaining vertices mixed. The sole mixed edge is \(ua\). Use ordinary nonconstant triples at cubic vertices of \(A\setminus\{x,a\}\), and let \(t\) be the exposed bit at \(u\). The exposed bit at \(x\) is to be \(t+\eta\) modulo two.

If \(a\) is marked, its input allows arbitrary choices at the three other contacts of the mixed edge. After solving the ordinary triples, choose \(t\) so \(x\) is mixed. If \(x\) is marked, it accepts either \(t\) by adjusting its input, so choose \(t\) for the edge. We are left with \(a,x\) both cubic.

Write \(p,q\) for the two neighbors of \(a\) other than \(u\), and \(s,d\) for the two neighbors of \(x\) in \(H\). The five names \(v,p,q,s,d\) are saturated variable positions. We have \(v,p,q\) distinct by simplicity and triangle exclusion, and \(s\ne d\). Positions from different lists can coincide.

The edge \(ua\) needs
\[
                  t+v+p+q=1\pmod 2.
\]
The isolated mixed terminal \(x\) needs at least one of \(s,d\) different from \(t+\eta\). It therefore suffices to solve either one of the following single rows in addition to the ordinary triples:
\[
               v+p+q+s=\eta,\qquad v+p+q+d=\eta.                 \tag{1}
\]
This gives the two mixed terminals with the required relation.

If both equations fail individually, each row has even multiplicity on every maximal tight piece. Indeed a violating partition consists of tight components, each contained in one such piece. Subtracting the two rows shows that \(s,d\) belong to the same maximal tight piece \(C\). Its three unused positions include the edges to \(x\) and, by the parity of the first row, precisely one contact among \(v,p,q\). In particular \(C\cup\{x\}\) has only one outgoing edge in \(H\). This proves the theorem already when \(H\) is bridgeless.

## If the two rows both fail

The last contact of \(C\) cannot be \(v\), since then \(uv\) would be the sole outgoing edge of \(C\cup\{x\}\) in \(H\), whereas it lies on an odd cycle. Name the contact \(p\). The remaining positions \(v,q\) lie in another tight piece \(D\), by the same row parity. The vertices of \(C,D\) are disjoint from \(x,u,a\), and the three positions of \(C\) have all been used.

Consider \(C,D,x,u,a,r\) together. The only position still available is the third position of \(D\). In checking this count the only possible edge out of \(D\) besides its contacts at \(u,a\) would start at a variable of \(B\), and every other vertex already listed has all positions accounted for. If the position gave an edge to the rest of \(G\), this would be a bridge. Thus it is a free mark and the listed vertices form all of \(G\).

The forward assignments on \(C,D\) now satisfy only their own ordinary triples. They exist by the incidence lemma and can be chosen independently. In every combination both left sides of (1) have the value \(1+\eta\) modulo two, so \(s=d\). Moreover \(p+s\) is constant, since fixing an assignment on \(D\) fixes \(v+q\). In spin notation \(\pm1\), for some sign \(\sigma\) we therefore have
\[
                       s=d,\qquad p=\sigma s                    \tag{2}
\]
in all ordinary assignments on \(C\). The argument counts positions even when \(p\) is the same vertex as \(s\) or \(d\).

We will saturate both \(x,u\) and the original triple vertices in \(C,D\). The old variables and \(a\) are mixed, with a single mixed path \(p,a,q\). To make this path feasible use the three-contact spin identity, recalled below.

For any tight piece, treat the three spare positions as boundary incidences, initially unrestricted. In forward orientation its variables have constant triples and its triples are nonconstant. In reverse orientation exchange these conditions. Under the uniform measures on feasible assignments the mean product of any two boundary spins in reverse equals \(-1/3\) times the forward mean product. Both orientations are feasible. This is the counting identity of ThreeContacts.md and applies to pairs at a repeated boundary vertex as well. To see it directly use the product of factors \(1+\lambda(z_1z_2+z_1z_3+z_2z_3)\), with \(\lambda=1\) or \(-1/3\) for constant or nonconstant vertices. Average over independent edge and boundary spins. A surviving term uses paired ends of all selected internal edges and no boundary position. Inserting the desired product selects exactly its two boundary positions. Thus the number of selected pairs on the original variable side exceeds the number on the other side by zero or one, respectively. Reversal preserves the ordinary average and multiplies the second average by \(-1/3\), proving the assertion by division.

In reversed \(C\), write \(S,T,P\) for the boundary spins at the positions previously denoted \(s,d,p\), respectively. By (2) the three pair means are
\[
        \mathbb E[ST]=-\tfrac13,\qquad
        \mathbb E[SP]=\mathbb E[TP]=-\sigma/3 .
\]
In particular \(S=T\) occurs with positive probability. Conditional on this event,
\[
       \mathbb E[SP\mid S=T]
       =\frac{\mathbb E[SP]+\mathbb E[TP]}{1+\mathbb E[ST]}
       =-\sigma .
\]
Hence the common spin \(X=S=T\) can be either sign by complementation, and the remaining boundary spin \(P\) is forced to be \(-\sigma X\). Both other positions at the vertex \(p\) must therefore have spin \(\sigma X\), since unequal spins would permit either choice at its boundary position without changing \(S,T\). Drop \(P\), retaining these two equal contact spins. The two contacts at \(x\) now fit a saturated vertex with spin \(X\).

Next in reversed \(D\) fix the boundary spin at \(v\) to be a chosen spin \(U\), for the saturated vertex \(u\). The conditional mean product of this contact with the one at \(q\) has absolute value at most \(1/3\), by the identity and global complementation. In particular some assignment has the bit at \(q\) opposite \(U\). Its other pair cannot be constant at \(-U\). Retain this pair and drop the boundary position toward \(a\). If the pair is \(U,U\), choose \(\sigma X=U\), making all four off-path bits constant at \(U\). Otherwise the pair is nonconstant. Choose \(\sigma X=-U\), obtaining odd weight with majority \(-U\). The center contact at \(a\) is \(U\) in both cases, exactly as required by the three-vertex rule. A possible mark at \(q\) uses at most two units of slack. Other mixed vertices are isolated. This completes the two saturated terminals. Their relative spin is chosen by this construction.

# An exceptional edge adjacent to the other terminal

Suppose now that \(y\notin\{u,v\}\), that \(x\) is adjacent to \(u\), and that \(G\) has at least 12 cubic vertices and no edge cut of size at most five separating two cycles. Again \(x\in A\) and \(u,v,y\in B\) in the bipartite graph \(J=H-uv\).

**Theorem.** Under these assumptions the terminal alternative holds, again with arbitrary prescribed XOR on the two-mixed-terminal branch. There is no restriction on bridges of \(H\), the number of marks or the positions of the marks. Every mixed path constructed has order at most three.

## Reserving one variable in the presence of a parity row

A nonempty forest shore with \(m\) cubic vertices of \(G\) and \(l\) components has boundary \(m+2l\), by summing degrees. Every cycle therefore uses at least six cubic vertices. A cycle with at most five has boundary at most five and its complement has at least seven cubic vertices.

In an ordinary incidence system with at least two excluded cubic vertices, no tight subgraph contains a triple. A subgraph of difference one with \(h\ge1\) triples has \(2h+1\) vertices and \(3h\) edges, hence a cycle. The other shore cannot be a forest with boundary at most three. Thus any nonzero even row is available.

To reserve a variable \(s\), delete its occurrences and require each shortened list to have two different bits. In any connected subfamily with at least one list, restore the deleted occurrences on its lists. If this restores \(s\), the resulting connected subgraph has difference at least two. Consequently every component after deletion has positive difference. The independent pair argument applies to lists of size two or three, so the reserved bit can be set arbitrarily at the end.

Suppose \(s\) has an unused position and we also impose an even row supported on at least four distinct other variables, each with an unused position. Assume at least five cubic vertices are excluded. If the shortened rank test fails, all components of a violating subfamily are tight and each sees an even number of support variables. Every component touching the support uses a shortened list, as the original system had no nonsingleton tight component. Restoring \(s\) on its own lists yields a connected subgraph of difference two. Since at most two lists use \(s\), there are only two possibilities.

1. One restored subgraph contains \(s\) and the entire support. It has six unused positions.
2. Two restored subgraphs each use \(s\) once. In either one, removing \(s\) leaves a shore of boundary at most five: two unused positions at \(s\) disappear and one edge becomes a crossing. Its complement has at least five cubic vertices and cannot be a forest. Hence the shore is a forest. With \(h\) lists it has \(2h+1\) vertices and \(3h-1\) edges, forcing \(h=1\). Thus there are two ordinary triples through \(s\), each carrying two of the support variables. In particular the row has weight four.

## The construction

First saturate \(x\) and the vertices of \(B\) except \(u\) and the possible other neighbor \(p\) of \(x\) in \(H\). In particular \(y\) is saturated, since \(x,y\) are nonadjacent. The vertex \(v\) is also saturated, by triangle exclusion at \(x,u\). All remaining vertices are mixed. We write \(T\) for the bit at \(x\).

If \(u\) is marked, it is isolated mixed with contacts \(T,v\). Otherwise let \(a\) be its neighbor other than \(x,v\). The edge \(ua\) is to be a mixed pair. When \(a\) is marked, any \(T\) works. Otherwise the two contacts at \(a\) other than \(u\), together with \(v\), determine \(T\) by the odd-parity rule. This choice never imposes an equation on the saturated variables other than \(x\). If \(x\) is marked there is no \(p\), and solving the ordinary triples and completing this first part suffices.

Suppose \(x\) is cubic. If \(p\) is marked, let \(b\) denote its other neighbor. The mixed pair \(pb\) is feasible without further restrictions unless both its marks are \(P\). In that case \(T\) must be opposite the bit at the other neighbor of \(b\). If \(T\) is free, choose it accordingly. If the edge \(ua\) determines \(T\), reserve the variable at that other neighbor of \(b\) before solving the ordinary triples, then give it the required spin. The excluded cubic vertices include \(x,u,a\). The reserved variable is different from all three variables determining \(T\), since a coincidence would give a cycle of length at most six containing a marked vertex.

Now \(p\) is cubic. Denote by \(b,c\) its neighbors other than \(x\). They are distinct from \(a\), when \(a\) exists, by the girth bound. First suppose at most one of \(b,c\) is marked. Make \(b,p,c\) a mixed path. The four off-path positions at \(b,c\) are distinct saturated variables apart from a possible mark. Indeed any coincidence of variable neighbors of \(b,c\) gives a cycle of length four. In the following construction we omit the triples on all indicated mixed paths and use the ordinary triples at all other cubic mixed vertices.

If \(T\) is free, make the four positions odd by a mark or by a single parity row, available since \(x,p\) are excluded cubic vertices. This determines \(T\). Suppose therefore that \(a,u\) are cubic and the mixed edge \(ua\) determines \(T\). Call the other two neighbors of \(a\) the variables \(m,n\). We need \(T=1+v+m+n\) modulo two. The variable \(v\) is distinct from every outer variable on \(b,p,c\), since a coincidence gives a five-cycle.

If one of \(b,c\) is marked, reserve \(v\), make the four positions odd by the mark, then set \(v\) to fit the required \(T\). Otherwise at least six cubic vertices \(x,p,u,a,b,c\) are excluded. Reserve \(v\) while prescribing odd parity on the four outer variables at \(b,c\). In obstruction 1 above, add \(b,c,p\) to the restored subgraph. The resulting shore contains a cycle, since it joins two neighbors of \(b\) already connected inside. The four contacts have been used, leaving boundary at most three including \(px\), but \(x,u,a\) are outside. This is impossible.

In obstruction 2 each of the four variables shares an ordinary triple with \(v\). None can equal \(m\) or \(n\), since the triple with \(v\) would then form a five-cycle through \(a,u\). Reserve one of the four variables instead. Name the other three \(i,j,k\). Prescribe
\[
                     i+j+k+v+m+n=1\pmod2 .
\]
This six-position row is now on six distinct variables, each with an unused position. Neither obstruction is possible, since obstruction 1 would require seven positions. Thus \(i+j+k+T=0\). Set the reserved variable to the majority of \(i,j,k\). When these three coincide, they equal \(T\), giving a constant list. When \(i,j,k\) are nonconstant their minority bit is \(T\), giving the desired odd list. This completes the fallback.

In every successful use of the reservation of \(v\), choose \(T\) opposite the majority of the odd list, then set \(v\) by the edge equation. These constructions respect the possible single endpoint mark.

## Both neighbors \(b,c\) are marked

Write \(j,k\) for their respective other neighbors. They are distinct and outside \(\{u,v,p,y\}\) by the girth bound. If \(j\) is marked, let \(l\) be its other neighbor. Keep the first construction with two changes: saturate \(b\) and make \(j\) mixed. The resulting mixed pairs are \(pc,jl\), together with \(ua\) when \(u\) is cubic. The vertex \(l\) cannot equal \(x,c\) or \(a\), since the corresponding cycles have length at most six and contain a marked vertex. Thus all three pairs are disjoint and have only saturated contacts besides their inputs. Solve the other ordinary triples. The single mark at \(c\) permits arbitrary choices of \(T,b\). Choose \(T\) as before and the bit at \(b\) to complete the mixed pair \(jl\), which is unrestricted except for a possible pair of \(P\) marks. The same construction applies when \(k\) is marked by exchanging \(b,c\).

It remains to consider cubic \(j,k\). Change the orientation. Make \(A\setminus\{x,b,c\}\) saturated and saturate \(p\) independently. The edges \(bj,ck\) are mixed pairs with a single mark each. They allow any bit at \(p\). Make \(y\) isolated mixed. Its two neighbors in \(H\), if it is cubic in \(G\), are distinct saturated variables, since an adjacency to \(b\) or \(c\) would give a five-cycle. In that case require their spins to differ. The one-row criterion applies because at least \(x,p,j,k\) are excluded cubic vertices. If \(y\) is marked, its input suffices. Thus either exposed bit is available at \(y\).

If \(u\) is marked, saturate it and make \(x,v\) isolated mixed. The ordinary triples now include \(v\) if cubic. Choose the bit at \(p\) and the exposed bit at \(x\) to keep \(x\) mixed. If \(u\) is cubic, instead use the mixed path \(x,u,v\), whose center contact at \(a\) is saturated. At \(x\) the two positions toward \(p\) and the exit are freely assignable. The off-pair at \(v\) is known once any free input there is chosen. The following two-position rule completes the path at the prescribed center contact. For center spin \(S\), answer the pair \(S,S\) by \(S,S\), the pair \(-S,-S\) by a nonconstant pair, and a nonconstant pair by \(-S,-S\). This gives the required constant or odd list. In particular \(v\) may carry a mark of either type. In both cases the bit at \(y\) can be chosen for the required XOR. This proves the theorem.

## Checks

Near.py imports the local word checker and split Fano examples of OneEdge.py. It verifies 64 one-row choices and 48 uses of the two-position rule. It also constructs two graphs with \(y=u\) in which the bridge case of the first theorem is needed by this method. The example of order 48 blocks both rows in (1) at XOR zero, while the example of order 62 does so at XOR one. For each graph the program checks the graph hypotheses, exhausts the forward assignments of the two tight pieces and verifies full assignments with saturated terminals for either choice of the single mark. These are obstructions to the first construction only.
