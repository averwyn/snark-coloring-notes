# Separated contacts without a cyclic cut condition

**Theorem.** Let \(H\) be nonbipartite and bridgeless. Suppose \(H-uv\) is bipartite with \(x\in A,\ y,u,v\in B\), and let \(p,q\) be the two neighbors of \(x\) in \(H\). Assume \(x,p,q,y,u,v\) are distinct cubic vertices of \(G\). Form the incidence system with saturated variables \(A\setminus\{x\}\) and ordinary triples at the cubic vertices of \(B\setminus\{p,q,y,u,v\}\). Impose the following two conditions on the ten contact positions \(W,Y,F\) from the three-row test, counting multiplicity.

1. No tight subgraph contains two positions of the same list.
2. At most one maximal tight subgraph meets both \(W\) and \(F\).

Then the terminal alternative holds.

A singleton variable counts as tight. Overlaps involving \(Y\) are allowed, even with both other lists. The condition does not preclude large pieces joined by two or three edges. Bridgelessness of \(H\) is used below only for the case carrying all four positions of \(F\) and two of \(W\).

## Locating a failed rank test

Try to prescribe odd parity on \(W,Y,F\). Success saturates the exit as before. In a violating subfamily use \(d\) for the dimension of row combinations even on every component. Label each tight component by the set of lists meeting it, identified with a three-bit vector. If \(d=1\), all components would be tight. Both \(W\) and \(F\) would have private components because at most one meets the other four-position list and at most two meet \(Y\). The coefficients of \(W,F\) must vanish on any combination even on every component. The row \(Y\) by itself cannot be even on every component either.

If \(d=2\), one component \(C\) has difference two and every other component is tight. All nonzero labels outside \(C\) agree, since each annihilates the same two-dimensional subspace. At least four contacts lie outside \(C\). A label involving both \(W\) and \(F\) occurs at most once, accounting for at most three contacts. A label involving just one list can occur at most four times and a label involving \(Y\) together with one other list at most twice. Hence exactly four contacts are outside and six inside. Each list is split into even counts.

For \(d=3\) every list meets each component evenly. No tight component has any contact, and a single component of difference at most three would have at most nine unused positions. So two components of difference two account for all ten, six in one and four in the other. Denote the former by \(C\).

If \(C\) contains \(Y\) and a full four-position list, adding \(y,u,v\) in the case \(Y,F\) leaves a bridge at \(yr\), and adding \(y,r,x,p,q\) in the case \(Y,W\) gives a closed component missing \(f\). Thus both possibilities are excluded. No unused position at a variable of \(C\) leads to an ordinary triple outside \(C\), so assignments on \(C\) and the entire remaining incidence system \(D\) are independent. Each admits arbitrary complementation.

On either side any one nonempty even row supported on positions of a single list can be imposed with either right side. A violation would require a tight component containing two positions of that list. For a pair from \(W\) and one from \(F\) on the same side, the sum of their two parity rows is also individually available. Indeed at most one tight component can see both lists, so some component would meet just one of the four positions in any all-tight partition. The two pair products therefore realize at least three of their four possible combinations, since otherwise one parity or their sum would be constant.

## Splitting the positions

Use spins. Call a pair constant if its product is positive and split if negative. For the mixed edge \(uv\) the product on \(F\) must be negative. For the path \(p,x,q\) a constant list requires the same spin at \(r\), and an odd list requires the opposite of its majority. At \(y\) the two contacts must not both equal the selected spin of \(r\).

**Four \(W\) and two \(F\) in \(C\).** Prescribe odd parity on \(W\) inside \(C\). Set the product of the remaining two \(F\) contacts in \(D\) to make \(F\) odd. Since \(Y\) lies in \(D\), complement \(D\) if necessary.

**Two each of \(W,F,Y\) in \(C\).** First try to split the \(W\) pair of \(C\), keep the one in \(D\) constant, and obtain opposite \(F\) products. If possible, complement \(C\) as needed at \(y\), since the majority of \(W\) lies in \(D\).

If this fails, the sets of possible \(F\) products under the stated \(W\) conditions are identical singletons. Indeed both are nonempty by the three-out-of-four observation and no opposite signs are available. It follows that either \(F\) product can be used for a constant \(W\) pair in \(C\), and likewise for a split \(W\) pair in \(D\). Choose a constant pair of spin \(s\) in \(C\) with \(F\) product opposite the singleton product. We may now make the \(W\) pair in \(D\) constant at \(s\) or split, keeping \(F\) odd. The two choices give opposite exit spins, and one works at \(y\).

**Four \(F\) and two \(W\) in \(C\).** The two \(W\) contacts go to different vertices \(p,q\). Otherwise \(C\) together with \(u,v\) and the common neighbor would have just one edge out in \(H\). Prescribe odd \(F\) in \(C\). If the \(W\) pair there is constant, split the other \(W\) pair using the single-row rule on \(D\), and complement \(D\) as needed at \(y\). Otherwise \(U=C\cup\{u,v\}\) is an unmarked region with two outgoing edges giving opposite saturated spins at its inner ends. This is precisely the hypothesis of the region lemma below. The two remaining \(W\) contacts are distinct, as are the two \(Y\) contacts. In that lemma the two neighbors of \(y\) are renamed \(v,w\), and the ends of \(f\) are left unnamed. In that lemma the two neighbors of \(y\) are renamed \(v,w\), and the ends of \(f\) are left unnamed. The lemma permits overlaps between these pairs for terminal agreement. The lemma gives the terminal alternative also in this case.

The two other ways to distribute the six positions would place \(Y\) and a full list together and were already excluded. This completes the proof subject to the region lemma.
