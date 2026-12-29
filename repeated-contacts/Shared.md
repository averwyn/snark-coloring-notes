# Shared parts and two independent roots

We use the setting of Section 1. For the moment assume that the contacts in each list occupy distinct maximal tight parts, allowing intersections between lists. Put \(m=|\operatorname{supp}W\cap\operatorname{supp}F|\). Here and below a contact is a position, and the two positions of \(Y\) always lie in different parts. Use the phase system with arbitrary internal solutions chosen at the start. We allow signed occurrences in a triple and write the actual spins on contact positions, including their fixed signs.

**Theorem.** The terminal alternative holds for \(m\le 2\). For \(m=3\) the same conclusion holds unless at least one of the following conditions is satisfied. Let \(a\) be the part meeting \(W\) but not \(F\), and \(b\) the part meeting \(F\) but not \(W\).

1. The two \(Y\) contacts are in \(a,b\), respectively.
2. There is a phase subgraph of difference two containing \(a,b\) and both positions of \(Y\).

In fact condition 1 is a special case of condition 2 if disconnected subgraphs are included. The exceptional configurations are further restricted below. There are no assumptions on the number of cyclic cuts.

## An assignment with two roots

Let a phase subgraph \(C\) have difference two. Fix two distinct phases \(e,f\) in it. Then there is a family of four ordinary assignments in which \(e,f\) are independent, and each other phase is a fixed sign times one of them. We can insist that every phase except \(f\) is a fixed sign times \(e\).

Indeed, match each triple to a distinct phase different from \(e,f\). For any nonempty subset of triples, its incident phases outnumber it by at least two, since a tight phase component is a singleton. Thus the required matching exists by Hall's condition, and only \(e,f\) are unmatched. Direct two arcs out of each matched phase to the other two phases of its triple. The set of phases unable to reach \(e\) is closed under all outgoing arcs. Together with their matched triples they have difference one, since they contain \(f\) but not \(e\). They consist of \(f\) alone. For every phase other than \(e,f\), take an arc decreasing the distance to \(e\), and set opposite spins on the corresponding two occurrences of its triple. These choices give the four assignments. This proof also covers two isolated phases.

## Splitting off six contacts

Suppose first that a subgraph \(C\) of difference two carries two positions of each list. It exhausts its six available slots. Hence all other phases and triples form an independent system \(D\). Both systems may be complemented separately. In each system let \(w\) and \(g\) denote the products on its two \(W\) positions and two \(F\) positions, respectively. Both products can individually have either sign, by the single-row rule. If the two sets of phases for the pairs differ, their symmetric difference is nonempty and its product can have either sign as well. Consequently at least three of the four values of \((w,g)\) occur. With coincident supports \(g=\delta w\) for a fixed sign \(\delta\).

The argument below also applies when \(C\) consists of two separate parts each carrying one contact of all three lists. If both systems attain at least three combinations, the following elementary argument works. Try \(w_C=-1,\ w_D=+1\) with opposite \(g\)'s. The majority in \(W\) comes from \(D\), so we may complement \(C\) at will to fit \(y\). If this fails, each indicated \(w\) allows just one \(g\), the same in both. Take \(w_C=+1\) and \(g_C\) opposite that common sign. Then \(D\) can supply either value of \(w_D\) at the required \(g_D\). A constant pair in \(D\) aligned with that in \(C\), or a split pair there, gives opposite exposed spins at \(x\). One is accepted at \(y\).

If \(C\) has \(g_C=\delta w_C\) and \(D\) has at least three combinations, try \(w_D=+1,\ g_D=\delta\) with \(w_C=-1\). If this fails, \(D\) supports both values of \(w_D\) with \(g_D=-\delta\). Use \(w_C=+1\) and finish as before.

Now suppose \(g_D=\delta w_D\) and the two supports in \(C\) differ. If the conclusion fails, every assignment of \(C\) must satisfy the following implications.

* When \(g_C=-\delta\), the two \(W\) spins and the two \(Y\) spins in \(C\) are all equal. In fact \(D\) takes a constant \(W\) pair. A split pair in \(C\) would work by complementation. With a constant pair of spin \(s\), use \(s\) also in \(D\), so failure requires both \(Y\) spins to be \(s\).
* When \(g_C=\delta\) and the \(W\) pair in \(C\) is constant at \(s\), both \(Y\) spins are \(-s\). Indeed \(D\) supplies a split pair and the required exposed spin is \(-s\).

Root the assignment of \(C\) at the two \(F\) phases \(e,f\), choosing \(f\) outside the \(W\) pair. At least one \(Y\) phase differs from \(f\). Start at \(g_C=-\delta\) and flip just \(f\). Both \(W\) spins and at least one \(Y\) spin stay fixed. The two implications are incompatible. This finishes the split except when both supports coincide on both sides, which requires \(m=4\).

## Exhausting the rank failures

Try to impose odd parity on all three lists. A successful trial gives a mixed edge at \(uv\), an odd list at the path \(p,x,q\), and a split pair at \(y\). Assume \(m\le 3\). In a violating subfamily denote by \(d\) the dimension of the coefficient combinations even on each component, taking combinations of the three named rows even when dependent. An all-singleton failure requires dependence. For \(m<4\) the only possibility is \(W+F=Y\) in binary phase coordinates, requiring \(m=3\) and the private parts carrying the two positions of \(Y\).

When \(d=2\) with a nonsingleton component, there is just one such component \(C\), of difference two. All nonzero membership columns outside it are identical since they annihilate a common two-dimensional space. At least four positions lie outside. When \(d=3\) all contact positions are in nonsingleton components. A single component of difference at most three cannot carry ten positions. Thus two components of difference two carry six and four, since they have even multiplicities of every list. Take \(C\) to be the one with six.

For \(d=2\), a column consisting of a single list or of \(Y\) with one other list can only account for four or more outside positions by accounting for exactly four, with even multiplicities. A column containing all three lists must occur twice, putting the two isolated three-position parts in the preceding split. A column containing \(W,F\) alone occurs either twice or three times. Three occurrences leave precisely \(a,b\) and the two \(Y\) positions in \(C\). Two leave two of each list inside.

In the remaining six-position cases, all list counts are even. A full list together with \(Y\) in \(C\) would close a component of \(H\) on adding \(y\) and either \(u,v\) or \(p,q,x\). For \(W^4 F^2\), impose odd \(W\) inside and make the remaining pair of \(F\) give odd parity overall, by one row on the exterior. Complement the exterior at \(y\) as necessary. For \(F^4 W^2\), make \(F\) odd inside by the single-row rule. The resulting region with \(u,v\) included has two saturated contacts, necessarily one toward each of \(p,q\) by bridgelessness. It is unmarked, avoids both contacts of \(Y\), and the region lemma of the preceding paper applies for either relative spin. The distribution \(W^2 F^2 Y^2\) has already been settled. This proves the theorem.

## A second necessary subgraph when three parts are shared

Assume the terminal alternative fails with \(m=3\). Denote by \(s_1,s_2,s_3\) the three shared parts or their spins at \(W\), and by \(\delta\) the product of the three fixed ratios of the \(F\) spins to the \(W\) spins. Write \(a,b\) also for the actual private spins. A phase subgraph capturing all of \(W,F\) has difference at least four. Otherwise, adjoining \(p,q,x,u,v\) leaves at most one edge toward the remainder containing \(y\).

Take an inclusion-maximal phase subgraph \(C\) of difference two containing \(a,b,Y\), possibly disconnected. It cannot contain an \(s_i\), since then the six-position split applies. It has at most two slots toward exterior triples. No exterior triple uses two phases of \(C\), since adjoining it with its third neighbor would enlarge \(C\), or reduce its difference below two. An internal choice of spins on \(C\) may therefore be represented by one phase \(c\), with signs on its remaining incidences. The exterior system obtained in this way has no nonsingleton tight subgraph. Indeed any subgraph containing \(c\) lifts by increasing the difference by one, and a nonsingleton tight one would contradict maximality. A subgraph of difference zero containing \(c\) is impossible by the same lift. In particular a subgraph capturing \(c,s_1,s_2,s_3\) has difference at least three.

Consider any assignment inside \(C\) with \(ab=\delta\). If either \(Y\) spin equals \(a\), request \(s_1=a\) and \(s_1s_2s_3a=-1\) in the exterior. These two independent rows are available. Failure requires a component of difference two carrying all four phases, just excluded. Both lists \(W,F\) are now odd with \(W\) majority \(a\), so \(y\) accepts the exposed spin \(-a\). Consequently both \(Y\) spins must equal \(-a\) whenever \(ab=\delta\).

Use the two-root assignment in \(C\) with \(e=a,f=b\). A position of \(Y\) away from \(b\) now keeps spin \(-a\) for both choices of \(b\). It suffices to arrange
\[
                       s_1=s_2=s_3=-\delta b .
\]
Indeed \(F\) is odd and the path accepts exposed spin \(a\), whether \(W\) is constant or odd. If \(b\) has no incidence to an exterior triple, impose just equality of the three \(s_i\) in the contracted exterior and then choose \(b\). If these equalities fail, the rank test supplies a subgraph of difference two capturing all three \(s_i\). Indeed for equalities on a set of \(l\) phases meeting \(j\) components the dimension of combinations even on each is \(l-j\), so failure gives total difference less than \(l\) on these components. Such a subgraph uses all six slots on the shared positions, hence omits \(c\). Adjoin the singleton \(b\) in the original system to get a subgraph \(E\) of difference three containing \(s_1,s_2,s_3,b\).

Otherwise \(b\) has exactly one incidence to an exterior triple. If \(C\) is connected, \(b\) already uses one position toward \(F\) and at least one in \(C\). If it is disconnected, its two phases are precisely \(a,b\) and \(b\) also carries a position toward \(Y\). In the exterior, now represent \(C\) by two independent root phases \(a,b\) as in the two-root assignment. Each has at most one incidence there. All triples still use distinct phases and all nonempty subgraphs have positive difference. For the latter assertion, a zero-difference component cannot contain either root with unused slots and so would be an original zero-difference component.

Impose the displayed signed equalities on \(s_1,s_2,s_3,b\). Failure supplies a subgraph of difference at most three containing these four phases. Each of the four has at least two unused slots, so its difference is three. It cannot include the other root since ten slots would be needed. It is therefore an original subgraph \(E\) of difference three. This verifies the following stronger necessary condition in both cases.

**Corollary.** A failure with \(m=3\) requires a pair of phase subgraphs
\[
 k(C)=2,\quad C\supseteq\{a,b\}\cup\operatorname{supp}Y,\qquad
 k(E)=3,\quad E\supseteq\{s_1,s_2,s_3,b\},\qquad C\cap E=\{b\}.
\]
Their union has difference four. After adjoining \(p,q,x,y,u,v\), there are just two spare variable slots. Either both are marks, or they go by two edges to a connected bipartite remainder. This follows since a single edge to any nonempty remainder would be a bridge of \(H\).

## Four shared parts

Here all four pairs lie in distinct shared parts. If their four contact ratios can have positive product, the rows on \(W,F\) coincide with consistent right sides. Impose odd \(W\) and a split \(Y\) pair. The two supports have sizes four and two. A violating component of difference two carrying the four shared phases would already require eight slots. Thus the two rows are feasible. Otherwise every relative sign within a shared pair is fixed in all its internal assignments, and their product is negative. All four \(W\) spins can be made equal, since a rank failure would put all four shared parts in a subgraph of difference at most three. Then \(F\) is odd. Failure of the terminal alternative requires both \(Y\) contacts to have the common \(W\) spin in every such assignment.
