# A local correction for saturated assignments

This note uses the states, masks, rank rule and guards of GuardTriples.md. It has its own standalone program, GuardRepair.cpp. A *seed* here means a singleton or a connected simple triangle-free three-terminal graph of order at most 15 as in the first theorem of that note. Its cubic completion must be cyclically 4-edge-connected and must contain a 4-cycle. Write \(X\) for any of \(P=3995577,\ N=4122429,\ 3733425\). All three masks admit both saturated states and are invariant under bit complementation.

## Results

Let \(K=(A,B)\) be simple, connected, bipartite and bridgeless. At each cubic vertex of \(B\) use a seed, attaching the three positions bijectively to the original neighbors in arbitrary order. The number of substituted pieces and the order and width of the incidence graph are unrestricted.

1. If \(K\) is cubic and at least one seed is nonsingleton, the resulting graph has the five-vertex path property. No full-signature hypothesis is needed.
2. Suppose the only degree-two vertices are \(r\in B\) and \(t\in A\), with every other vertex cubic. Leave \(r,t\) unchanged. On input \(X\) at \(t\), the exterior offer at \(r\) contains \(P\) or \(N\) if at least one cubic seed is full or there are at least three nonsingleton seeds. It also suffices for the total weight below to exceed 12. With at most two nonfull nonsingleton seeds of total weight at most 12, the test may be inconclusive.

In either assertion all nonfull seeds can be replaced by arbitrary three-terminal guards whose three profiles individually pass the corresponding local tests and weights below. Full guards of arbitrary order are always allowed. These results concern the indicated incidence representations. They do not imply that all bridgeless blocks admit such representations.

## Normalized profiles

At a position facing \(a\in A\), a guard has four masks \(F(x,y)\) of possible states at \(a\) when the other two neighbors of the guard are saturated with bits \(x,y\). If the guard is not full, its saturated signature lacks exactly one complementary class. Independently complement the argument bits if necessary so that \(F(0,0)\) lacks state 0. Write
\[
       D=(D_0,D_1,D_2,D_3)=(F(0,0),F(0,1),F(1,0),F(1,1))
\]
in these local coordinates. This normalization is only a way of indexing the masks. The assignment on \(A\) is never changed by the reindexing. The only mask that lacks 0 is \(D_0\), and the only mask that lacks 21 is \(D_3\).

Give each position its weight as follows.

| Condition | Weight |
|---|---:|
| \(D_3=1585\) | \(-2\) |
| \(D_0=4194302,\ D_1=D_2=4194303\) | \(4\) |
| \(D_0=4194302,\ \{D_1,D_2\}=\{4126719,4194237\}\) | \(3\) |
| All other cases | \(0\) |

The singleton has weight zero at every position. A nonfull nonsingleton seed has total weight at least four. When the total is four its position weights are either \(4,0,0\) or \(3,3,-2\) up to order.

Write \(W(U,V,Z)\) if a mixed word has its three states in \(U,V,Z\), respectively. The finite computation checks the following implications over all normalized profiles.

* If \(D,E,F\) have positive total weight, they can be ordered so that
  \(W(D_0,E_i,F_j)\) for every \(1\le i,j\le3\) with \(i=3\) or \(j=3\).
* If \(D,E\) have positive total weight then one of \(W(D_0,E_3,X)\), \(W(E_0,D_3,X)\) holds, for each allowed input \(X\).
* Use \(Z_3=\{10\}\) and \(Z_8=\{5,10\}\). For a fixed trial \(q=3,8\), a pair \(D,E\) passes if, in some order, \(W(D_0,E_i,Z_q)\) holds for all \(1\le i\le3\). A failing pair has total weight at most six. Equality requires both weights to equal three and \(q=3\).

## Proof

Saturate the vertices of \(A\). This automatically meets any input at \(t\). Every nonfull seed on \(B\) now imposes one signed nonconstant triple and full seeds impose no constraint. In case 2 choose a parity \(\delta\) on the two neighbors of \(r\) as one further two-entry list.

**Omitting one list.** With a full seed, the rank rule solves the system in case 1 and either chosen parity in case 2. More generally in the absence of a full seed, omit any one cubic list. For every connected subfamily with \(s\) lists and \(p\) variables there are at least \(3s-1\) positions. If \(p=s\), all but at most one incidence of the involved variables is used, and all involved list vertices use all their incidences. Since the omitted vertex is outside this set, there is a cut of size at most one in \(K\), a contradiction. Thus \(p>s\) and the rank rule applies.

**Correction away from the exit.** Suppose the full system under consideration has no solution. At \(a\in A\) sum the weights on its incident seed positions. First let \(a\) have no neighbor \(r\), which includes every vertex in case 1. If the weight sum is positive choose the ordering in the corresponding first or second local implication. Omit the cubic list belonging to \(D\), solve as above and complement every bit if necessary to put \(a\) at state 0. The omitted list fails, so its mask is \(D_0\). The other seed masks at \(a\) permit 0. At least one of them forbids 21, since otherwise flipping just \(a\) would satisfy the omitted list and preserve all others. At \(t\) this flip also preserves its input. The first local implication if \(a\) is cubic, or the second at \(t\), gives a mixed word at \(a\). Keep every other vertex of \(A\) saturated and realize each adjacent piece separately. The neighboring pieces are distinct by simplicity. This is a valid assignment on the expanded graph, even though the purely saturated system had no solution.

In case 1 the total sum is positive whenever any nonsingleton seed occurs, so this proves assertion 1.

**The two-port case.** Without prescribing parity at \(r\) the ordinary triples alone are solvable by the rank rule. At the singleton \(r\), equal neighboring bits, with complementation, give both saturated exterior states and all mixed majority states of capacity at least one. Unequal bits give both saturated states and all mixed minority states of capacity at least one. Both parities together give \(Y=P\cup N\). If only equal bits occur it suffices to get trial 8 for \(N\). If only unequal bits occur it suffices to get trial 3 for \(P\).

Accordingly fix the missing parity and let \(q=3\) for missing equality or \(q=8\) for missing inequality. A correction away from the exit, as above, is already enough since it preserves that parity at the two neighbors of \(r\). It remains to bound the weight on the two neighbors themselves.

Take a cubic neighbor \(a\) of \(r\). Suppose its two other profiles pass the last local test, with \(D\) first. Omit its cubic list, impose the missing parity, solve, and normalize by complementing to put \(a\) at 0. Again the omitted mask is \(D_0\). The other profile at \(a\) permits 0, so has index \(1,2\) or \(3\). The other neighbor of \(r\) has bit 0 for missing equality and bit 1 for missing inequality. Now allow \(a\) to become mixed. The possible mixed states at \(a\) on its edge toward \(r\), for trial \(q\) or its complement, are exactly \(Z_q\). To check this, take words at \(r\) with one incidence compatible with the saturated bit of its other neighbor and a second compatible with the exterior test or its complement. Take the direct images of the last positions and discard the saturated states. These are the calculations of \(Z_3,Z_8\) in the program. The last local implication therefore completes the assignment. Complement the entire solution if necessary. No parity condition at \(r\) is needed after this modification.

**The possible equality at twelve.** If all corrections fail, every vertex in \(A\) away from \(r\) contributes at most zero and each of its two neighbors contributes at most six. A neighbor that is itself \(t\) has just one contributing position, of weight at most four. The total is at most twelve. Three or more nonsingleton seeds force equality, exactly three such seeds and total four at each. Both neighbors of \(r\) are cubic and see only weight-three positions at their other two incident edges. All vertices of \(A\) away from the exit must have weight sum zero.

A weight-three position belongs to a seed of type \((3,3,-2)\). At least two of the three seeds have that type. A zero sum at a vertex receiving weight \(-2\) requires exactly one other \(-2\) and a \(4\), so the number of such seeds is even. There are exactly two, say \(b_1,b_2\). They each meet both neighbors of \(r\) by simplicity and the count of the four weight-three positions. They also meet the same third vertex \(a'\) to pair their \(-2\) positions. Now \(r\), its two neighbors, \(b_1,b_2,a'\) have only one edge leaving, from \(a'\) to the third nonsingleton seed. This is a bridge, a contradiction. This proves assertion 2.

## Verification

Compile GuardRepair.cpp with C++20 and assertions enabled. No data file is needed.

~~~text
g++ -O3 -std=c++20 GuardRepair.cpp -o repair
./repair
~~~

The generator, bit search, symmetry arguments and saturated signatures are as in GuardTriples.md. Each nonfull seed is re-evaluated after rotating its three terminal labels to obtain the three weights together. The 52,619 eligible ordered leaves contain 72 nonfull cases, with total weights \(4,8,10,12\) occurring \(12,20,3,37\) times, respectively. Adding the singleton produces 13 normalized profiles. The program checks the implications on all \(13^3=2197\) ordered triples, on all \(13^2=169\) pairs for each of the three inputs and on the same pairs for both exit tests. The output is recorded in repair.txt.
