# Choosing the saturated endpoints after solving the bit equations

Use the notation of the P-or-N question in PN.pdf. Let \(G\) be a connected, simple, bridgeless, triangle-free graph of degrees two and three with at least two ports, including the exit \(r\). At every other port independently prescribe \(P\) or \(N\). In this note the free capacity at the exit is measured on its **internal** side. A mixed vertex has sum one or two. A saturated vertex has sum zero or three.

The construction does not split the graph along edge cuts. It uses an ordinary partition \(A,B\) of the vertices. Both sides may have edges. In particular, the construction need not admit *any* partition into an independent set and an induced matching with isolated vertices. The example below has that property.

## The cut and its local equations

Assume all edges inside the parts form a matching, with \(a\) edges inside \(A\) and \(b\) inside \(B\). All their endpoints must be cubic. Call these edges defects. Each endpoint of an \(A\)-defect has two neighbors in \(B\). Require all these \(4a\) neighbors to be distinct cubic vertices off the \(B\)-defects. Call them the *arms*. Every arm has two other neighbors in \(A\) off the defects, by these assumptions. Call the vertices in \(A\) off the defects the variables and denote their set by \(U\). The ordinary triples \(X\) are the cubic vertices of \(B\) off the defects and off the arms. Let \(p_A,p_B\) count ports in the respective parts.

At each variable \(u\) saturate the vertex with its bit \(x_u\). All the following equations are over \(\mathbb F_2\), with multiplicities at repeated variables. A signed list asks that the entries of a tuple of variables, with prescribed individual bit flips, be nonconstant. There are \(|X|+2a\) lists and \(f=a+b+\tau\) mandatory parity rows, where \(\tau=1\) for \(r\in B\) and zero for \(r\in A\).

* At each ordinary triple, require its three variable bits to be nonconstant.
* At a \(B\)-defect, impose odd parity on its four variable contacts.
* At each endpoint of an \(A\)-defect, read the two variable bits at each arm in order, obtaining a quartet \((i,j,k,l)\). Require the signed list \((i,j,1-k,1-l)\) to be nonconstant. This excludes just \(0011\) and \(1100\). At the defect as a whole, impose odd parity on the eight contacts.
* If \(r\in B\), impose any prescribed parity on its two contacts. There is no such requirement when \(r\in A\).

All other ports are either saturated variables or isolated mixed vertices with a free bit. The latter can take four units externally, hence accept either input.

**Local lemma.** A solution of these equations and lists gives an assignment with all mixed paths of order at most three. In \(B\) the exit is isolated mixed with minority type for even parity and majority type for odd parity. In \(A\) the exit is saturated.

**Proof.** An ordinary triple is mixed. At a \(B\)-defect exactly one endpoint sees two equal outside bits, say \(e,e\). Use \(1-e\) on its edge. The sums are one and two in some order.

At an \(A\)-defect view the two pairs of a quartet as repeated or unequal. The following three types exhaust the permitted quartets.

| Type | Two pairs | Saturate this endpoint with defect bit \(t\) | Make this endpoint mixed with defect bit \(t\) |
|---|---|---|---|
| \(D\) | Both unequal | Either bit | Unneeded |
| \(E_e\) | One repeated \(e,e\), one unequal | \(1-e\) | \(1-e\) |
| \(F_e\) | Both repeated \(e,e\) | \(1-e\) | \(e\) |

In a saturated choice both arms become isolated mixed. In a mixed choice for \(E_e\) use \(1-e\) on the edge to the repeated arm and \(e\) on the other edge. In a mixed choice for \(F_e\) use \(1-e\) on both arm edges. Both arms have sum \(1+e\) and their common neighbor has sum \(2-e\). The component is a three-vertex path. The other defect endpoint must be saturated.

Odd parity of the eight contacts means that exactly one quartet is \(E_e\). If the other is \(D\), saturate the endpoint with \(D\). If it is \(F_e\), saturate the endpoint with \(F_e\). If it is \(F_{1-e}\), saturate the endpoint with \(E_e\). In every case the two entries for \(t\) agree. This delayed choice of the saturated endpoint is essential to the argument.

All mixed paths of order two or three avoid ports. The path budget thus gives capacities. At an isolated exit both neighboring bits are fixed. Equal bits force a mixed minority free bit. With unequal bits either free bit is a majority bit. Four units are available at the free position in both cases. This proves the lemma.

## A rank criterion for the two sides

For any subfamily \(I\) of the lists, form the incidence graph of all variables and the selected lists. Include isolated variables and count repeated incidences. For each component \(C\) let \(k_C\) be the number of variables minus the number of lists there. Let \(V_I\subseteq\mathbb F_2^f\) consist of coefficient vectors on the mandatory rows whose combination has even coordinate sum on each \(C\), and put \(d_I=\dim V_I\).

**Theorem 1.** It suffices that for every \(I\)
\[
             d_I\ \le\ \sum_C(k_C-1).                             \tag{1}
\]
Then a saturated exit exists if \(r\in A\). If \(r\in B\), both isolated types exist with capacity four, so the exterior offer contains \(Y=P\cup N\).

**Proof.** At \(I=\varnothing\), (1) implies independence of all mandatory rows. The pair-difference rows available within the lists of \(I\) span the even-sum subspace on the variables of each component, by spanning trees. Their rank modulo the mandatory rows is
\[
   \sum_C(|U\cap C|-1)-d_I\ge |I|.
\]
Consequently one independent pair-difference row per list can be chosen modulo the mandatory rows. For completeness, solve a proper nonempty tight subfamily first and quotient by its span, then use induction. With no such subfamily, choose any nonzero representative of one list and quotient by it. Every remaining nonempty subfamily had a unit of slack. A singleton family is immediate. Impose the affine right side making the two chosen signed entries differ. Independence gives a solution for any prescribed right sides, including either exit parity. Apply the local lemma.

A direct certificate for (1) is the choice of one pair from each list making all the selected rows together with the mandatory rows independent. The direct certificate and Theorem 1 do not require the spacing or cut bounds below.

## A sufficient cyclic cut bound

Choose a set \(W\) of ports on side \(B\), possibly empty and possibly including the exit. Assume the following local conditions.

1. Every variable has at least two neighbors in \(X\cup W\).
2. Each variable has at most one incidence in total toward the arms, the endpoints of \(B\)-defects and the exit if the exit lies in \(B\). This second condition is automatic if \(r\notin W\).

Write
\[
   D=(b-a+p_A+2p_B)/3,\qquad
   \lambda_*=\min\left\{4a+10+3\tau,\ 3(a+b+\tau)+1,
               \left\lceil(9a+6b+24+9\tau)/5\right\rceil\right\}.
\]
Subtracting the degree sums in the two parts gives \(3(|A|-|B|)=2(a-b)+p_A-p_B\), so \(D\) is an integer. In fact
\[
  |U|-(|X|+2a)-f = D-\tau,                                  \tag{2}
\]
since \(|U|=|A|-2a\) and \(|X|=|B|-2b-4a-p_B\).

**Theorem 2.** If \(D-\tau\ge\max(1,|W|)\) and every edge cut with a cycle on each side has size at least \(\lambda_*\), the conclusion of Theorem 1 holds.

**Proof.** Suppose (1) fails for \(I\) with \(c\) components. Let \(u\) be the number of omitted lists. By (2),
\[
         f+D-\tau+u-c=\sum_C(k_C-1)<d_I\le f,
         \qquad c-1\ge u+\max(1,|W|).                                  \tag{3}
\]
Write \(x,h,p\) for the numbers of triples, quartets and variables in a component \(C\), and \(k=p-x-h\). Counting variable incidences leaves \(3k-h\) unused positions, including positions at ports. Thus \(k\ge1\). Indeed \(k=0\) would force \(h=0\) and a closed cubic component missing the ports. Consequently \(k\le f\) by (3).

For every component \(C\), the graph on the outside variables, the outside ordinary triples and the vertices of \(W\) contains a cycle. The outside variables outnumber the outside ordinary triples by at least \(c-1-u\ge\max(1,|W|)\), since each other component has \(k\ge1\) and at most \(u\) ordinary triples were omitted. Every outside variable has at least two neighbors among the outside ordinary triples and \(W\). Thus this nonempty graph has at least as many edges as vertices. The resulting cycle still lies outside when adding defect pieces to \(C\). If \(r\in W\) and a variable in \(C\) touches \(r\), the exit has outside degree at most one, so the cycle also survives adding \(r\).

Choose \(d_I\) coordinate projections forming a basis of the dual of \(V_I\), and mark those mandatory rows. Assign four units per marked row to the components.
* At a marked \(B\)-defect assign one per contact.
* At the marked root row assign two per contact.
* At a marked \(A\)-defect assign two per quartet if the quartet belongs to \(I\), all in its component. For each omitted quartet assign one half per contact.

By (3) some component receives weight greater than \(4(k-1)\). It cannot be a tree. In a tree \(p=1+2x+3h\) and \(k=1+x+2h\). Since each variable has at most one contact in the second local condition, the selected quartets occupy \(4h\) distinct variables. Thus the weight is at most \(2h+(p-4h)+2=3+2x+h\), with the extra two allowing the marked root. This is at most \(4(k-1)\) unless \(h=0,x\le1\). A lone variable with one possible marked contact forces that coordinate to vanish on \(V_I\), excluding it from the basis. For \(x=1\) the only possible excess would require both marked root contacts and a third marked contact at the three variables. The two root contacts cancel modulo two and the third coordinate would again vanish on \(V_I\). These arguments also show that unmarked rows cannot intervene in the exceptional cases, by the second local condition.

For the resulting cyclic component write \(t,w,s\) for its contact counts from marked \(B\)-defects, the marked root and omitted quartets of marked \(A\)-defects. Put
\[
   e=3k-h-t-w-s\ge0.
\]
The excess weight gives
\[
 4(k-1)<2h+t+2w+s/2,\quad
 k<h+4+w-s/2-e,\quad t+\tfrac52s+4e<2h+12+2w.             \tag{4}
\]
Realize \(C\) in the original graph by replacing each selected quartet with its defect endpoint and the two incident arms, a tree of order three. Each selected triple is a single vertex. These replacements preserve the cycle. Let \(l\) count the defect edges from a selected quartet of \(C\) to a quartet outside \(C\). Then \(l\le\min(h,2a-h)\). The cut of the expanded component has size at most \(3k-h+l\le3f\).

When \(\tau=0\), (4) gives \(k\le h+3\), hence this cut has size at most \(2h+l+9\le4a+9\). When \(\tau=1\), it gives \(k\le h+5\). Equality would require \(w=2,e=0\). All unused positions would then be contacts of marked rows, in odd total number \(3k-h=2h+15\). Each selected quartet contributes zero modulo two on its component. The mandatory parity combination condition on \(C\) would be a vanishing nonempty sum of basis coordinate projections on \(V_I\), impossible. Hence \(k\le h+4\) and the cut has size at most \(4a+12\).

For the remaining bound add all marked \(B\)-defects to this shore if doing so reduces the cut, and independently add the marked root if useful, which happens only when both contacts lie inside. The outside cycle still exists by the preceding count. The resulting cut has size at most
\[
  l+\min(t,4b-t)+s+e+\min(w,2-w).
\]
Indeed there are at most \(4b\) contacts on marked \(B\)-defects altogether and their only other edges are internal. The unused positions counted in \(e\) can each contribute at most one. Since \(\min(t,4b-t)\le (6b+2t)/5\), (4) bounds the last display strictly above its actual cut size by
\[
  \tfrac65 b+\tfrac45 h+l+\tfrac{24}5+
                  \tfrac45 w+\min(w,2-w)
   \ \le\ \tfrac15(6b+9a+24+9\tau).
\]
Here \(\frac45 h+l\le\frac95 a\) and \(w\in\{0,1,2\}\) with \(w=0\) for \(\tau=0\). All three bounds contradict the assumed threshold. The proof uses only the ordinary cut and the degree conditions.

## Consequence for an unsaturable exit

**Corollary 3.** Suppose a partition with the two local conditions of Theorem 2 is available in **both** orientations, in each case taking all ports of the current \(B\) for \(W\). Orient it initially with \(r\in B\). Assume every cut separating two cycles has size at least
\[
    \left\lceil\frac{9\max(a,b)+6\min(a,b)+33}{5}\right\rceil.
\]
If the exit cannot be saturated under the given inputs, both its majority and minority types attain capacity four.

**Proof.** Suppose the conditions are available in both orientations with all ports of the current \(B\) in \(W\). When \(D\ge p_B+1\), use Theorem 2 in the initial orientation. If \(D\le p_B\), reverse the parts. Then \(\tau'=0\) and \(D'=p_A+p_B-D\ge p_A\). Unless \(D'=p_A=0\), Theorem 2 now saturates the exit, contradicting the hypothesis. In that last case we have \(p_A=0\) and \(D=p_B\ge2\) in the initial orientation. All variables there are cubic. By the second local condition each still has two neighbors in \(X\cup W\) after deleting \(r\) from \(W\). Use Theorem 2 in this orientation with \(|W|=p_B-1=D-1\). In particular there is no need to assume any feasible assignment in advance for this dichotomy. The sharper threshold of Theorem 2 in the applicable orientation also suffices.

A convenient sufficient spacing hypothesis is girth at least five, distance at least five between the endpoint sets of distinct defects, distance at least three from every defect to each port and at least four from every defect to the exit. No separation of the ports from one another is required. For each orientation take all ports of \(B\) in \(W\). The four arms at a defect are distinct by triangle exclusion. A variable sees two arms of the same defect only through a triangle or a four-cycle. Incidences toward two distinct defects, or one toward a defect and one toward the exit, contradict the corresponding distances. A port variable sees no arm and no defect endpoint, hence has both neighbors in \(X\cup W\).

## Verification and limits

TwoSides.py checks the local table for every eight-bit choice. It also constructs a 47-vertex example of girth six with \(a=1,b=2\), three ports and a 20-row independent certificate of Theorem 1. The example has no partition into an independent set and a remainder of maximum degree one, as checked by an exhaustive elementary branching algorithm. Thus the earlier matching-on-one-side criterion is inapplicable even if its rank and exit restrictions are dropped. The example illustrates the direct rank test and makes no claim of unsaturability.

The general two-type question remains unresolved. The cut condition is sufficient. A failed rank test does not imply a failed exit.
