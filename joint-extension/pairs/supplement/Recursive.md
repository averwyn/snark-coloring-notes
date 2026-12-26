# Eliminating paths with two \(P,Q\) charges

This note continues the branch matching theorem and Virtual.md. The direct graph is triangle-free, every degree-two vertex gets \(P\), and its branch vertices induce a matching together with isolated vertices. Either split mask is allowed at a leaf. We give a further sufficient test, followed by an exact criterion for one family of direct components.

## A recursive sufficient test

Use \(W\) for the set of all 22 states, \(U=W\times W\), \(Q\) for the mixed states and \(S=\{0,21\}\). Keep all the original vertices in \(F\) separate until a step explicitly groups them. Ordinary links are \(T_2,T_4,T_5,U\). A length-three link is called special. Admit one additional special relation
\[
       K=(Q\times X)\cup(X\times Q),\qquad
       X=3729201,\quad Y=4126653 .
\]
A pair edge always carries \(M\). At an unlinked position use a unary mask from \(W,Q,X,Y,H\), where \(H=3196449\). Initially only \(W,X,Y\) are needed, supplied by the chains to leaves. The masks \(X,Y,H\) are charged, with \(X,H\) called hard. The extra mask \(H\) will only occur at vertices having no pair edge.

**Theorem.** If the following finite reduction succeeds for some choices, the five-vertex bound holds. In particular it can handle paths having two hard charges. Failure of a particular sequence is inconclusive.

Use the following rules in order, restarting at the first rule after removing vertices. Relations and indices are interpreted on the remaining graph.

### 1. A loop of type \(K\) on one original vertex

The set of possible states on its third position is exactly \(J=W\setminus X\). Delete the vertex. If the third position was a unary mask, it must intersect \(J\), which fails just for \(X,H\). Otherwise replace the other end of its third link by the following unary mask.

| Third link | \(M\) | \(T_2\) | \(T_3\) | \(T_4\) | \(T_5\) | \(U\) | \(K\) |
|---|---|---|---|---|---|---|---|
| Arrival | \(H\) | \(Q\) | \(X\) | \(W\) | \(W\) | \(W\) | \(X\) |

An \(H\) arrival consumes the receiving vertex's unique pair edge. This proves the invariant on \(H\). A length-three loop on an original vertex was excluded initially, and none is created.

### 2. A vertex available for saturation

If every position except a possible pair edge is either charged or on a special link, saturate that vertex and delete it. Give mask \(Q\) at the other end of each of its links, including the pair edge. Both saturated bits are allowed by its charges. A saturated state on either special relation accepts every mixed state. Choose its bit on reversal to match the bit of its unique former mate, if any. Successive applications are therefore compatible. They implement a maximal selection without selecting both ends of any pair edge or special link.

### 3. A path with two hard charges

Group the surviving pairs temporarily. Each side of a pair has at most one special incidence or charge, and each single vertex has at most two in total. Otherwise rule 2 would apply. Thus the special links form paths and cycles, with charges only at path ends. A single grouped vertex with two charges is a path of length zero. A loop between two sides of a pair counts twice and has no charge.

If any component has two hard charges, choose one such path and one of its ends as the start. At positive length we use the same transmission as in Virtual.md. Every state in \(X\) can supply every mixed state of some specified bit across either special link. This follows from the \(T_3\) table and \(K[i]\supseteq Q\) for \(i\in X\). At interior vertices and the other end use the propagation of Virtual.md. An absorbing \(H\) on a single vertex admits all mixed states of capacity four. Therefore all external positions away from the start may once again use arbitrary bits on mixed states. At zero length the two charge positions are both at the start.

Delete the entire path, including both original vertices of each grouped pair. Process its external contacts away from the start before the contacts of the start itself.

* At an ordinary link from such a free external position to a vertex not yet removed, including the start, replace the link by \(Q\) at the other end for \(T_2\), and \(W\) for \(T_4,T_5,U\). Every admitted remote state has a choice of external bit that works with either local mixed sum and any capacity. If two free positions meet, choose compatible bits on them. A unary \(Q\) or \(W\) needs no further action.
* At a single start use a saturated word. Its hard charge permits this, and its other special position either sends the first transmission or serves the second hard charge. Its one external position must admit a saturated state. Thus a unary \(Q\) there blocks this choice, while \(W\) works. At the far end of an ordinary link give \(X\) for \(T_2\), and \(W\) otherwise. These are the images of \(S\).
* At a paired start the hard charge is \(X\). Replace the start by the relation \(B\) on its external positions defined by
  \[
       B(b,d)\iff\exists a,c\in X,\ l,r:
        \quad(a,b,l),(c,d,r)\text{ are words},\quad M(l,r).
  \]
  Here \(c\) either gives the first transmission or serves the second charge. This symmetric relation has 28 entries. Its elimination rules follow below.

For two ordinary links \(L,R\) meeting this start, replace the path through it by the Boolean product \(LBR\). The result is \(K\) if \(L=R=T_2\), and \(U\) otherwise. The outside ends may coincide. If there is only a loop of type \(L\) at the start, require a diagonal entry in \(LB\), which fails precisely for \(L=T_2\). With a unary input \(Q\) on one side and an ordinary link \(L\) on the other, the new unary mask is \(X\) for \(L=T_2\) and \(W\) otherwise. Input \(W\) always gives \(W\). Two unary inputs work unless both are \(Q\).

If a choice is blocked one may try a different start, path or earlier selection. All outputs belong to the original list of masks and links. A new binary link is \(K\) or \(U\), never a pair edge or \(T_2\). Hence no new incidence between mates by \(T_2\), or new \(T_2\) loop, can arise.

### 4. Completion

When the first three rules do not apply, every two-charge path has at least one \(Y\) end. Use Virtual.md with this end first. Its matrix \(Z\) is unchanged, since an \(H\) charge cannot occur on a pair and the mixed transmission across \(K\) works as above. A single vertex with both \(H,Y\) can use either external bit with capacity zero: take the \(H\) bit opposite that external bit, with capacity three, and the \(Y\) bit equal to the external bit, with capacity one. With a single \(H\) charge the vertex may put capacity four there in the usual orientation argument.

An added unary \(Q\) always acts as a free mixed bit, so no closed-component repair will touch it. A surviving \(K\) can play the role of a length-three chain in the ordinary signed graph, including a loop between the two sides of a pair. Indeed the only requirements for the mixed-stage argument are opposition at a marked end and equality at a marked minority bit in the parity repair. Capacity three at one end suffices for both. The repairs involving a newly saturated vertex change its incident links only on a length-five loop or on length-two chains. They never require a saturated pair on \(K\).

This proves the last step. Reversing a step of rule 3 restores a witness for the Boolean product or unary image, then chooses the free external bits before propagating along the path. The same argument works when an external link connects two different positions of the removed path. Rules 1 and 2 extend by their defining properties. Each step deletes at least one original vertex. This proves termination and soundness of a successful reduction.

## Exact obstruction on alternating rings

Consider a direct component with \(2m\) branch vertices, \(m\ge2\), arranged cyclically with pair edges alternating with chains of length at least two. Every branch vertex also has a chain to a leaf. These terminal chains supply \(W,X,Y\) independently.

**Proposition.** This component is infeasible for the prescribed masks exactly when all three conditions hold:

* \(m\) is odd.
* Every intervening chain has length two.
* Every terminal supplies \(X\), so each is a single edge to a leaf carrying \(P,Q\).

Necessity of failure in this case follows from the type transitions in OddRings.md. Each pair edge changes saturation status and each intervening chain preserves it. An odd number of changes is impossible.

For the converse, designate each pair edge to have one saturated and one mixed end. Require identical types across length-two chains. At every longer chain it suffices to prohibit just the mixed–mixed pair. If there is at least one longer chain these requirements can always be met. Indeed equality and opposition are bijections on two types, whereas the three-entry relation contains a bijection. Restrict all but one of the three-entry relations to bijections. The product around the cycle has three entries and hence a diagonal entry.

Choose the bits of saturated vertices so that neighboring saturated vertices across longer chains have opposite bits. These requirements form a matching. A mixed end of a longer chain meeting a saturated end can use the opposite bit with capacity zero. On a mixed–mixed length-two chain choose equal bits, also with capacity zero. Each mixed vertex now has the bit imposed by its saturated mate and the bit on its intervening chain. Give the terminal incidence capacity four and a bit completing a nonconstant word. All three terminal masks permit either bit at capacity four for either mixed sum.

If all intervening chains have length two and \(m\) is even, the same construction works by changing types at every pair edge and preserving them on every intervening chain. Finally suppose \(m\) is odd and there is a terminal other than \(X\). Change types also on its intervening chain, choosing this exceptional vertex mixed. It can take the bit opposite the saturated end of that chain with capacity three. Put capacity one on the terminal and choose its bit to make the vertex mixed. Both \(Y\) and \(W\) admit every mixed state of capacity one. This finishes the converse.

The proposition concerns fixed Cartesian masks. Actual replacements with additional admissible states may solve a component even when the three conditions hold.

## Verification

Run `python -B Recursive.py` alongside Virtual.py, with the branch theorem's verify.py in the sibling release directory. The script checks the local equations used in rules 1–4 and the type transitions and repairs for the proposition. The combinatorial reductions do not depend on a bounded graph search.
