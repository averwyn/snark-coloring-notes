# Removing the size and construction requirements on a marked link

This is a separate reduction for a *minimum-order counterexample* to the two-set assertion. Use the notation of Theta.md, but allow an arbitrary connected marked link \(L\) in place of the link at positions one. Positions two are connected by a direct edge. Each junction is an eligible frame of order at most 15 or a singleton. At least one junction is a nonsingleton, since otherwise the direct edge forms a triangle with \(r\). The two attaching positions of \(L\) are called its terminals. At least one free input remains inside \(L\). Marked vertices are distinct from each other, but a terminal can be incident with a free input. We assume the finished graph \(G\) is a block. All graphs, including the smaller ones invoked below, use the same path bound five.

Write \(Q\) for the mixed states and let
\[
 B_i=\{(b,d,h)\in Q:\ b\text{ is the majority bit, or }h\le i\}.
\]
The sets \(B_0\) and \(B_1\) have 12 and 14 states respectively. On an ordered pair of terminals put
\[
 D_i=\{(0,0),(21,21)\}\ \cup\ (B_0\times B_i),\qquad i=0,1.
\]

**Reduction.** Suppose every block of order less than \(|G|\) satisfies the two-set assertion at every exit with every choice of \(P,N\) inputs. If \(G\) fails at \(r\), all of the following are necessary.

1. Precisely one junction is a singleton. The other is a nonsingleton.
2. The two terminals \(a,b\) of \(L\) are distinct and adjacent, have no input, and each has one further neighbor in \(L\). Removing \(a,b\) leaves a connected link \(H\) with distinct nonadjacent terminals \(x,y\) at those further neighbors. It has at least one input and every bridge separates its two terminals.
3. The entire set of attainable **internal** pairs at \(x,y\) in \(H\), with all inputs retained and \(x,y\) unrestricted, is contained in \(D_1\) in some order of the two terminals. If trial 3 fails, this improves to \(D_0\). Trial 0 and trial 8 cannot fail. Both equal saturated pairs and at least one pair of mixed states must occur.

The conclusion supplies a necessary condition. It does not assert that either of the displayed upper bounds is realized by a graph.

## Proof

For an uncovered link \(K\), let \(I_K\) consist of all pairs of states at its two attaching positions. Any bridge of \(K\) separates its terminals, since it has a bypass in the whole graph. This is also true after stripping a pair of adjacent terminal vertices as below.

**Four tests on a smaller link.** Prescribe either \(P\) or \(N\) at one terminal and use the other as the exit. The offer on the outside of that exit contains \(P\) or \(N\). This follows by decomposing \(K\) at its bridges into a path and working from the input end. Every nonsingleton block on the path has at least two ports, counting the terminal or bridge positions, and has smaller order. At a singleton with two arriving sets \(P,N\) in any combination the exterior offer is full, directly from the 74 words. This argument includes both orientations of the link, a single vertex with two attaching positions and a free input, and the case where a terminal vertex of \(K\) has another free input. No global decomposition of the link is assumed.

Define
\[
 A_q=M[q]\cup M[\bar q]\quad(q=0,3,8),\qquad
 A_* = M[2]\cup M[\bar2]\cup M[7]\cup M[\bar7].
\]
The four requirements on an exit are to hit each of \(A_0,A_3,A_8,A_*\) by some internal state. This is equivalent to the two-set assertion since trial 0 and trials 3, 7 give \(P\), whereas trial 0 and trials 2, 8 give \(N\), and either set includes trials 3, 8. Hence \(I_K\) must meet every rectangle \(X\times A_t\) and its transpose, for \(X=P,N\) and \(t=0,3,8,*\). Call a relation \(F\) on terminal pairs sufficient by the unary tests if it contains at least one such rectangle.

**The finite calculation.** For one requirement \(t\), put \(R_t=M B(A_t) M\), using \(B(S)\) for the binary word projection in Theta.md. Order the incident links of each junction as the exit link, the direct edge and the unknown link. If their internal triple relations are \(I,J\), compute
\[
 F_t=\bigcup_{\substack{(i,j,k)\in I,\ (p,q,s)\in J\\
                              (i,p)\in R_t,\ (j,q)\in M}}
                    M[k]\times M[s].
\]
This is a relation on the *internal* states of the unknown link. Hitting it suffices to meet requirement \(t\) at \(r\). The union is monotone under the exterior reductions of Theta.md. The checker compares first junctions by \(I[R_t,M,M]\) and second junctions by \(J[M,M,M]\), retaining minimal representatives within the corresponding singleton class. To see this on the second side, use \(R_t=M B(A_t)M\) and the symmetry of \(M\) to apply one \(M\) on all three coordinates of \(J\). Thus a reduced pair can always certify the original pair. No assertion about the order of a representative relative to that of the actual junction is needed.

The standalone program Descent.cpp performs 49,815,692 reduced pair checks. It tests for a sufficient rectangle even while the union is being formed, stopping early on success. Among the reduced tests the numbers requiring further work for \(t=0,3,8,*\) are \(6,2,0,4\) respectively. In each of them exactly one junction is a singleton. In each also
\[
                 M B(A_3) M\ \subseteq\ F_t .
\]
If the terminals of \(L\) are distinct and nonadjacent, add a new exit adjacent to both. This smaller graph is simple and triangle-free. Every bridge separates the two terminals and is bypassed, and the new edges also have a bypass. There is still an input, so the smaller-order assertion supplies trial 3. The displayed inclusion completes the extension. If \(L\) is just a singleton or a single edge with inputs on both vertices, direct word tests succeed for every exceptional \(F_t\). The checker uses \(B(X)\) and \(B(X)M B(Y)\) for these two cases.

**Adjacent terminals.** Let \(a,b\) be adjacent terminals of a connected link with at least one more vertex. If either has no further neighbor, then any edge from the other into the rest is a bridge that does not separate \(a,b\). This is impossible. Therefore each has one further neighbor, say \(x,y\), and no free input. The neighbors are distinct by triangle exclusion. The link obtained by deleting \(a,b\) is connected, since otherwise an edge to one of its components would have no bypass in \(G\). Each bridge of the new link separates \(x,y\). It inherits all remaining inputs.

For a relation \(F\) on the states at \(a,b\) facing outward, use
\[
 \mathcal L(F)=
 M\{(u,v): (u,c,i),(v,d,j)\in W,\ (c,d)\in M,\ (i,j)\in F\}M .
\]
An internal pair at \(x,y\) in \(\mathcal L(F)\) restores both vertices and realizes \(F\). The checker now verifies the following statements on the exceptional relations.

* All six exceptions of trial 0 and two of the four exceptions of trial \(*\) become sufficient by the unary tests after one lift.
* For the other two exceptions of trial \(*\), the complement of \(\mathcal L(F_t)\) is exactly \(D_1\) up to transposition. For both exceptions of trial 3 it is \(D_0\). Each of these lifted relations also handles a singleton and a single marked edge.
* If the two new terminals are again adjacent, a second lift suffices. For each remaining exception the doubly lifted relation contains, in one of the two possible orders, the exterior relation of the following fixed seven-vertex frame with trial 0 at its port 0. Its other two ports are 1 and 2.

~~~text
FK`Xo
edges 03 04 12 15 26 35 36 45 46
~~~

For the last step, close the twice-stripped link by the two attachment edges to positions 1 and 2 of this frame. The frame is simple, triangle-free and bridgeless by the edge list. The terminals of the twice-stripped link are distinct by triangle exclusion, so even if adjacent to each other they create no triangle with the two new edges. The link has at least one input, and every bridge has a bypass through the frame. The removed exterior contained at least a five-vertex junction, a singleton and \(r\), and the two stripped pairs account for four more vertices. The new graph therefore has strictly smaller order even after adding the seven-vertex frame. The required trial 0 follows by the hypothesis on smaller blocks. This excludes the second adjacent pair.

We are left with \(I_H\subseteq D_1\), or the stronger \(D_0\) in the specified case. At \(x\), with an ordinary input imposed at \(y\), the smaller-link property forces a mixed witness by trial 0. It also forces either a saturated witness or a minority state of capacity at least three, by trial 3. The latter is excluded by \(D_1\), so a saturated witness occurs. The indicated form of the sets and bit complementation now imply the last claim about equal saturated pairs and a mixed pair. This proves the reduction.

## Verification

Compile Descent.cpp as a standalone C++20 program with assertions enabled. The program regenerates the junction list, requires no table, and stores only one half of a complement-invariant comparison. In its loop the label 2 means trial 2 or trial 7. The full output is in descent.txt.

~~~text
g++ -O3 -std=c++20 Descent.cpp -o descent
./descent
~~~
