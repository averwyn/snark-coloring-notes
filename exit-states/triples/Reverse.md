# A substitution theorem from the other side

Let \(K=(A,B)\) be simple, connected, bipartite and bridgeless, with degrees two and three and at least two ports. Leave all ports and all vertices of \(A\) unchanged. At each cubic vertex of \(B\) insert a three-terminal piece. Use a fresh copy for each insertion and require the result to be a block. Impose the following two conditions on each piece.

1. It has a realization with all three **internal** terminal vertices saturated. Their bits can be different. Its complement is also available.
2. Its **exterior** relation contains every ordered triple with exactly one saturated state and two mixed states, in all three orders. There are no bit or capacity restrictions on the two mixed states.

**Theorem.** For arbitrary \(P,N\) inputs at all other ports, every exit in \(A\) offers at least \(Y\). Every exit in \(B\) offers all of \(\Omega\). There is no bound on the size of the incidence graph or the orders of the pieces.

## Basic assignment

Give each vertex of \(B\) a bit variable. At a substituted vertex choose between the realization of condition 1 and its complement. At an unchanged port in \(B\) use the corresponding saturated word. Every incidence on \(A\) now faces a saturated vertex with a fixed sign of its variable. At every cubic vertex in \(A\) impose a nonconstant signed triple. Every nonempty connected subfamily of \(s\) triples uses more than \(s\) variables. Equality would give a closed cubic component, which is impossible in the presence of a port. The independent difference-row rule in the article gives a solution. Each port in \(A\) can take an isolated mixed word with four units on its free incidence. This respects either input. In particular any exit in \(B\) can be saturated.

For an exit \(r\in A\), impose either parity on its two incident bits by adding a single two-entry signed list. A connected subfamily with \(s\) lists uses at least \(3s-1\) incidences. If it uses just \(s\) variables, there is at most one edge leaving the subfamily and its variables. It exhausts \(K\) by connectedness and bridgelessness. In this case \(r\) is the sole port in \(A\), and there is just one port in \(B\). Otherwise the rank rule works for either parity. Equal and unequal bits yield isolated minority and majority witnesses respectively, giving \(Y\).

## Making one vertex of A saturated

Choose a vertex \(u\in A\) to saturate with a bit \(x\). Keep every other vertex of \(A\) mixed. Each cubic piece touching \(u\) has exactly one saturated neighbor. By condition 2 it places no restriction on the states of its other two neighbors, provided they are mixed. Thus for the purpose of choosing their bits and capacities we may first treat its other two exterior incidences as if they each faced a saturated vertex. We may prescribe their bits independently. Equivalently, retain the bit variable of the basic assignment for this purpose, and disregard its value at the incidence of \(u\).

The ports in \(B\) touching \(u\) must now be mixed. Call them the branches at \(u\), and group them by their other neighbor \(z\in A\). Omit the ordinary triples at \(u\) and at all such \(z\). Solve all remaining ordinary triples by the basic argument. The remaining fixed bits at each \(z\) are arbitrary for the local tests below. In particular, these bits can be chosen before \(x\). There is no shared capacity constraint between the distinct groups. Every substituted piece touching \(u\) accepts the eventual states simultaneously by condition 2.

Here are the local rules, with complement allowing normalization to \(x=0\).

* A single branch ending at a cubic \(z\) works for any two other bits there. If these are both zero, use bit one on the branch edge to \(z\) and on the branch's free incidence. Then \(d(z)=1\) and the branch sum is two. Otherwise choose the edge bit to give \(d(z)=2\) and its opposite on the free incidence, giving branch sum one. Give the branch two units on its free incidence and two on the mixed edge. Give \(z\) four on that edge.
* A single branch ending at a port \(z\) works for either input at \(z\) if the branch is the uncharged exit. Give the branch four units on the mixed edge and choose the free bit at \(z\) as needed in the previous calculation. If both vertices have inputs, it suffices that the other incident bit at \(z\) be \(1-x\). For \(x=0\) this bit is one. Use either bit \(b\) on the mixed edge and \(1-b\) on both free positions. The sums are one at the branch and two at \(z\). The two choices interchange the majority and minority types at each input. Choose one for which the total charge is at most three. The path budget now suffices.
* For two branches ending at the same cubic \(z\), one of them the exit, let \(y\) be the other bit at \(z\). Use bits summing to \(2-y\) on the two edges to \(z\) and the opposite of each on its branch's free incidence. The sums are two at \(z\) and one at each branch. This path has order three with at most two units of charge.

Return to the exceptional case \(r\in A\) with just one other port, in \(B\). Use \(u=r\). There is at most one branch, and its other neighbor is cubic. This gives a saturated exit, in addition to the mixed exit of the basic assignment. Hence the offer is full in this case.

## Making an exit in B mixed

Write \(u,v\in A\) for the distinct neighbors of the exit \(r\in B\). We already have a saturated witness. We describe a mixed one. Two constructions suffice.

**Opposite parities.** Keep all vertices in \(A\) mixed and keep the basic assignment on \(B\) except at \(r\). Omit the triple conditions at \(u,v\) and solve the remaining ones. For each of \(u,v\) take its pair of bits other than the one on the edge to \(r\), including any free bit. If one pair is equal and the other unequal, and at most one of \(u,v\) is a port, we are done. Indeed normalize the equal pair to \(0,0\). Use bit one from its vertex to \(r\), bit zero from the other vertex to \(r\), and bit one on the free incidence of \(r\). The tips have sum one and \(r\) has sum two. The path has order three with charge at most two.

If exactly one tip is a port, choose its free bit for opposite parities. If both are cubic the following two configurations also allow this choice.

* A port \(b\ne r\) adjacent to \(u\) has another neighbor \(z\) that is a port. Its saturated bit is free because \(z\) imposes no triple and neither does \(u\). It sets the parity at \(u\) without affecting \(v\).
* Two ports other than \(r\) adjacent to \(u\) have the same other neighbor \(z\ne v\), cubic. Also omit the triple at \(z\). The two port bits occur only at \(u,z\) and can realize either parity at \(u\). For equality take both opposite to the third bit at \(z\). For inequality the triple at \(z\) is automatically nonconstant.

**Saturating one tip.** For two cubic tips, exclude the two configurations just handled and take \(u\) as the saturated center. All groups of one branch end at cubic vertices. Any group of two ends at a cubic vertex and contains \(r\). These groups are covered by the local rules. Three branches to the same vertex would give the entire graph \(K_{2,3}\), in which saturating both vertices of \(A\) makes every port isolated mixed.

If both tips are ports, take \(u\) as the saturated center. The single branch \(r\) to \(v\) is uncharged. There is at most one further branch. If it leads to a different port \(z\), choose \(x\) after the ordinary assignment to be opposite the other fixed bit at \(z\). The rule at \(r,v\) works for either \(x\). If both branches lead to \(v\), the graph is a four-cycle, where saturating both vertices of \(A\) suffices again. These cases exhaust the possibilities. Thus both saturated and mixed exits exist at every port in \(B\), giving \(\Omega\).

## A piece with no saturated exterior triple

The graph6 string is given below. The ports have labels 0, 1 and 2.

~~~text
NC`A@?_D?a@QAI@G?WG
~~~

The 15-vertex piece is simple, triangle-free and bridgeless. Completing it with one vertex gives a cubic graph of girth at least five with no cyclic cut of size below four. The bit search in `Reverse.py` uses the frame routine of `../recursion/Example.py`. There are 50 retained terminal tuples under the maximal endpoint convention. The all-saturated internal tuples are precisely the two constant choices. Of the 8,582 exterior triples none is all saturated. All 2,400 triples with one saturated state and all 240 with two saturated states occur. This verifies both hypotheses while excluding the saturated exterior condition of the guard theorem. Absence of an all-saturated exterior triple is a failure of that specific proof strategy, not a counterexample to the two-set assertion.

The same script checks all choices in the local rules by enumerating the 74 words. For a pair of unequal sums on a mixed path it tests the actual direct relation, so simultaneous capacity requirements at a shared vertex are enforced. Run it from any directory with assertions enabled. Inserting the 74-vertex family of the article in the interior of a piece preserves both sufficient conditions, by keeping the old words. This also supplies unbounded examples.
