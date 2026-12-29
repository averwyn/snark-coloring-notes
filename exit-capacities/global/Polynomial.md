# A cubic Boolean polynomial can replace three linear equations

Use the partition and local hypotheses of TwoSides.md, up to its local lemma. Neither the spacing conditions nor the cyclic cut or routing hypotheses are needed here.

At an \(A\)-defect order the four arm pairs as \(x_0x_1,x_2x_3\) at the first endpoint and \(x_4x_5,x_6x_7\) at the second. They are bits of the corresponding variable vertices. Define the Boolean polynomial over \(\mathbb F_2\)
\[
 F=(x_4+x_5)
    \left(1+\sum_{0\le i<j<4}x_ix_j+x_6\sum_{i<4}x_i\right).
\]
Order the defect endpoints, the arms at each endpoint and the two contacts of each arm independently as desired.

**Local rule.** Whenever \(F=1\), one defect endpoint can be saturated and the other made mixed with its two arms, with the other arms isolated mixed. No condition on the parity of all eight bits is required.

**Proof.** Write \(e=x_6\) and \(m\) for the ordinary integer weight of \(x_0,\ldots,x_3\). Since \(x_4\ne x_5\), the second quartet has type \(D\) or \(E_e\) in the local table. The last factor is \(1+\binom m2+em\) modulo two. For \(m=0,4\) it is one. It vanishes at \(m=2\). At \(m=1\) it forces \(e=0\) and at \(m=3\) it forces \(e=1\). Thus the first quartet is either \(E_e\) or \(F_g\) for some bit \(g\). Saturate the second endpoint except when the first quartet is \(F_e\) and the second is \(E_e\). In that case saturate the first endpoint instead. The local table gives a common defect bit in all cases.

## A product test

Use a commuting algebra with one generator \(z_u\) for each variable vertex, coefficients in \(\mathbb F_2\) and relations \(z_u^2=0\). Make the following choices and compute their product in this algebra.

* At every ordinary triple choose a pair and use its linear difference \(z_i+z_j\).
* At each \(B\)-defect use the sum on its four contacts. Include also the sum on the two contacts of \(r\) if \(r\in B\).
* At each \(A\)-defect choose one of two rules. Under the linear rule multiply the sum on all eight contacts by one pair difference per quartet, as in the original signed-list test. Under the polynomial rule take
\[
   (z_4+z_5)\sum_{\{i,j\}\subseteq\{0,1,2,3,6\},\ i<j} z_iz_j .
\]
Indices in this formula refer to the local position order chosen above and stand for the generators of the corresponding variable vertices.

**Theorem.** A nonzero product suffices for a saturated exit in \(A\) or for both isolated types with capacity four in \(B\), for every combination of \(P,N\) inputs. All mixed paths have order at most three.

**Proof.** For each chosen affine equation \(L(x)=c\) take the Boolean satisfaction indicator \(1+c+L(x)\). For a signed nonconstant list the equation asks its selected signed entries to differ. This includes the selected pairs in the linear rule. For the polynomial rule take the indicator \(F\) itself. Multiply all these indicators as functions of the variable bits. To write the resulting function as a multilinear polynomial, replace each positive power of a variable by its first power. At the degree equal to the sum of the formal factor degrees, every repeated-variable product disappears. The component in that degree therefore equals exactly the product specified in the square-zero algebra. A nonzero product yields a nonzero Boolean function, since the multilinear representation is unique by induction on the number of variables. Some input makes every factor one. The two local rules furnish the words. The highest-degree test is independent of all affine right sides, so either exit parity can be prescribed when appropriate.

With only the linear rules, the coefficients of square-free monomials are binary maximal minors of the linear system. Thus the test includes the independent row certificates. The new cubic may remain useful even when full eight-bit parity is a dependent row.

## The complete space at degree three for the local piece

Consider eight *formal* contact bits before identifying variables. Let \(W\subseteq\mathbb F_2^8\) denote the local words admitting some valid extension inside the piece when all the outside contacts come from saturated vertices. Let \(V_d\) be the vector space of all multilinear Boolean polynomials of degree at most \(d\) that vanish outside \(W\). The degree bound is on the polynomial itself, not just on the variables' occurrences.

**Proposition.** We have \(|W|=146\), \(V_2=0\) and \(\dim V_3=12\). The linear-rule indicators span a subspace of dimension eight. One additional kind of rule, together with its permutations, completes the span.

Choose one coordinate from each arm, forming a set \(J\) of four coordinates, with complement \(K\). For a four-set \(L\), write \(E_i(L)\) for the \(i\)-th elementary symmetric polynomial in its bits. Use
\[
          H=\sum_{i=1}^3(E_i(J)+E_i(K)).
\]
The sum of the first three elementary symmetric polynomials on four bits is their nonconstant indicator, as is immediate by their weight. Hence \(H=1\) if and only if exactly one of the two groups is constant. Suppose its common value is \(c\). Each arm then sees \(c\) at one contact. Both quartets belong to \(\{D,E_c,F_c\}\). They cannot both be \(D\) or both be \(F_c\), as the other group would be constant. The table realizes all remaining cases by making an \(E_c\) endpoint mixed if present and otherwise making the \(F_c\) endpoint mixed. Thus \(H\) vanishes outside \(W\). The product test above can use \(H\) in place of \(F\), with leading term \(E_3(J)+E_3(K)\).

The remaining finite verification appears in Polynomial.py. With the arms all mixed the two defect endpoints cannot both be saturated. Nor can they both be mixed, because a mixed endpoint would have three mixed neighbors. The verifier enumerates the two possible choices of the saturated endpoint, the defect bit and the four arm-edge bits, testing the sums. For each degree \(d=2,3\), take the evaluation matrix of square-free monomials of degree at most \(d\) on the 110 excluded words. Its dimensions are \(110\times37\) and \(110\times93\), and the binary ranks are 37 and 81, respectively. This proves the dimension claims by rank-nullity. The truth tables of the 36 linear rules have rank eight. Adding the 16 choices of \(H\), including repetitions under exchange of the groups, gives rank twelve.

In particular all nonzero product certificates using local polynomial indicators of degree at most three can be sought with just the linear rules and \(H\). Indeed expanding any linear combinations in the product leaves at least one nonzero term if the product is nonzero. Taking highest-degree parts, then identifying variables in the square-zero algebra, commutes with the required linear combinations. This is a completeness statement for a restricted certificate method on this one piece. It does not imply that existence of a labeling always gives a nonzero product. The concrete \(F\) above is useful as a shorter individual certificate.

## Twenty vertices

Use variables 0 through 7, the \(A\)-defect 89 and the four arms 10 through 13 at endpoints 8,8,9,9 in that order. Use the \(B\)-defects joining 14 to 15 and 16 to 17, the exit 18 and the ordinary triple 19. The contact lists of vertices 10 through 19 are, respectively,
\[
 (0,1),(2,3),(4,5),(6,7),(0,2),(1,4),(3,6),(5,7),(0,3),(2,5,6).
\]
The input ports are 1, 4 and 7. Each is a saturated variable. The two \(B\)-defect equations force **even** total parity at the \(A\)-defect, making the original odd-parity rule impossible for this partition.

Take the polynomial rule in the displayed order. The remaining linear factors are
\[
 (z_0+z_1+z_2+z_4)(z_3+z_5+z_6+z_7)(z_0+z_3)(z_2+z_5).
\]
The product with the cubic is the sum of **all eight** square-free monomials of degree seven in \(z_0,\dots,z_7\). Thus both isolated types occur. Polynomial.py checks the product, all 48 accepted local words, and the two variable assignments per exit parity meeting the chosen tests. It also verifies girth five, bridgelessness and the absence of any independent set whose complement has maximum degree at most one. The example distinguishes sufficient tests for a given partition. It does not assert impossibility of saturation, or failure of every other partition under the linear rule.

## A family requiring the additional freedom on the displayed cuts

For \(m\ge1\) take \(N=3m\) copies, indexed from 1 to \(N\). Add edges from vertex 18 of copy \(i\) to vertex 1 of copy \(i+1\) for \(1\le i<N\). For each \(0\le k<m\), add two ordinary triple vertices, one adjacent to the vertices numbered 4 in copies \(3k+1,3k+2,3k+3\), and the other adjacent to the vertices numbered 7 in copies \(3k+3,3k+4,3k+5\), reading indices cyclically. The input is at vertex 1 of the first copy and the exit at vertex 18 of the last. The order is \(20N+2m=62m\).

The graph is simple, connected and triangle-free since every added vertex meets three distinct copies, and the only direct edges between copies join labels 18 and 1. Every old edge has a bypass in its own copy. Each new triple edge has a bypass via the chain. Every chain edge separates a prefix and a suffix met by some common new triple, giving its bypass as well. There is no independent set leaving maximum degree at most one, by restriction to a copy. Each copy still gives the parity contradiction for the displayed partition, with the added triple vertices in \(B\).

In every nonfinal copy, vertex 18 is now an ordinary triple. Choose its pair 0,3 to differ, giving exactly the same linear factor as before. The added triples use the pairs of copies \((3k+1,3k+2)\) and \((3k+3,3k+4)\), respectively. These edges form a forest of \(m\) paths of order three on the copies. Inside each copy the degree-seven product \(Q\) satisfies \(Qz_i=z_0\cdots z_7\) for every local variable \(i\), and \(Qz_iz_j=0\). Consequently, when multiplying by all the new pair differences, the calculation reduces to distributing one extra factor per pair to one of its two copies, with no copy receiving two. Pick one copy in each tree to receive none. There is a unique distribution giving precisely those choices, by directing edges away from the selected copy in each tree. The corresponding product, with degree seven on those copies and degree eight on all others, is therefore nonzero. This proves both isolated types at the last exit, with all mixed paths of order at most three, for either input. The two-terminal graph also admits the direct closing edge by choosing the majority type at the exit and matching the saturated input bit.

Equivalently one may complement each whole copy independently to meet the two selected differences per tree. The new edge bit at each nonfinal vertex 18 is arbitrary since its two old incident bits differ. The verifier uses this construction on orders 62, 124 and 186.
