# A repeated branch part attached directly to the defect

Use the ten exterior positions of Exterior.md. Let \(T\) be the maximal tight part with two positions of \(F\), and write \(sh\) for its third slot, with \(s\in T\) and \(h\) an ordinary exterior triple. The case of a mark in place of this last edge or at its exterior end is treated below. Write \(D\) for the pair at \(h\) away from \(s\). Let \(C\) be a maximal tight part with two positions \(a,a'\) of \(W\), and let its third slot \(zu\) face a defect endpoint. Write \(j\) for the remaining defect contact outside \(T,C\), and \(J_0\) for its spin. In the notation of Exterior.md the pair \(I\) has positions \(z,j\). Fix an ordinary product on the designated pair of \(T\). Assume the product at \(a,a'\) is forced negative. The two other contacts of \(W\) are \(b,c\).

**Theorem.** The terminal alternative holds in either of the following cases.

1. Both \(a,a'\) face \(p\). The third vertex \(z\) may repeat either contact.
2. The pairs at \(p,q\) are \(a,b\) and \(a',c\), respectively, with \(z\notin\{a,a'\}\). Some subgraph \(J\) of difference two in the exterior phase system contains \(b,c,Y\).

We use the original orientation with \(A\) saturated outside \(C,T,x\). Omit the triple at \(h\), which we complete separately. In case 1, either prescribed product on \(D\) is available by the single-row test since the two positions occupy different parts. In case 2, we can additionally split the pair \(Y\) at \(y\). Otherwise a subgraph of difference two contains \(D,Y\), including when the two supports coincide. Its union with \(J\) still has difference two since their intersection contains the two different phases of \(Y\). The union accounts for all six slots by \(b,c,Y,D\). Adjoining \(C\) now gives a subgraph of difference three accounting for nine of the ten exterior positions, excluded in Exterior.md. Explicitly, restoring the region and the named vertices would leave only the edge toward \(j\), a bridge.

In case 2, if the terminal alternative fails, every such exterior assignment with split \(Y\) has \(b=-c\). Otherwise keep \(T\) in its original orientation with a phase completing \(h\), and set the phase of \(C\) to make the defect odd via \(z\). Then the path \(p,x,q\) works with \(t=-b\), accepted by \(y\).

## Reversing the branch part

Reverse \(C\). We will keep the off-pair of \(z\) away from \(u\), discarding its temporary input. In both cases the construction can be complemented to set the common exposed spin \(t\) to either sign while retaining the product of this off-pair.

* In case 1 saturate \(p\) at \(P\). The two equal inputs \(P,P\) from \(p\) are possible by the three-contact identity. The mixed edge \(xq\) requires \(t=-Pbc\). Choose \(t\) to make the isolated \(y\) mixed, and set \(P\) accordingly.
* In case 2 choose equal constant pairs at \(a,a'\), both with spin \(t\). These exist by the three-contact identity, since the reverse mean product for the designated inputs is \(1/3\). The path \(a,p,x,q,a'\) uses successive spins \(-t,-b,b,-t\). The split \(Y\) accepts both signs of \(t\).

Furthermore, **when the off-pair at \(z\) is constant we can prescribe its common spin \(E\)**. In case 2 this follows by complementation since \(t\) is free. In case 1 it holds even for fixed \(P\). Indeed the forward designated spins are opposite, so the sum of their two correlations with the third spin is zero. The reversed probabilities of \((P,P,+1)\) and \((P,P,-1)\) are therefore both \(1/6\) by the three-contact identity. These probabilities count assignments uniformly. Flipping the third input bijects the assignments having a split off-pair at \(z\) for the two input vectors. The remaining counts are also equal. They count constant off-pairs at the two opposite spins. Thus, if there is one constant off-pair, both signs occur. This also applies when \(z\) coincides with a designated contact.

## Both contacts of the defect part face \(v\)

Reverse \(T\) with equal inputs from \(v\) saturated at spin \(V\), possible by the three-contact identity. Keep the pair at \(s\) off the edge \(sh\). Give \(D\) the opposite product, obtaining the mixed edge \(sh\). The other neighbor of \(u\) besides \(z,v\) is \(j\). If \(Z\) is the product of the off-pair at \(z\), take \(V=-ZJ_0\) by complementing \(T,v\) if necessary. This keeps the product at \(s\) unchanged and gives the mixed edge \(zu\). Complete the branch as above.

## One contact of the defect part at each endpoint

Write \(d,e\) for the contacts of \(T\) at \(u,v\), respectively. They are distinct by triangle exclusion. Write \(\delta\) for the chosen product. Here \(j\) faces \(v\).

**Constant pair at \(z\).** Split \(D\), making \(h\) isolated mixed independently of the spin at \(s\). Keep \(T\) in its original orientation with \(e=-J_0\), hence \(d=-\delta J_0\). Take the spin of the constant pair at \(z\) to be \(E=\delta J_0\). The path \(z,u,v\) now has an odd list with majority \(E\) and center contact \(-E\).

**Split pair at \(z\).** First, if \(s=e\) and the two ordinary products in \(T\) are available, split \(D\) and take \(e=J_0,\ d=-J_0\). Keep \(u\) mixed. The path \(z,u,v\) has consecutive spins \(J_0,-J_0\) and alternating mixed majorities.

In the remaining cases saturate \(u\) at \(U\), so \(z\) is isolated mixed.

If \(s\ne e\), reverse \(T\) with input \(U\) at \(d\) and temporary inputs at \(e,s\). Start from any reversed solution, retaining its other pairs at \(e,s\) with products \(M,N\), respectively. Give \(D\) the product \(-N\), allowing the mixed edge \(sh\). Complement the reversed solution and \(u\) together to take \(U=-M J_0\), which allows the mixed edge \(ev\). This includes \(s=d\), since \(U\) is then one of the two positions contributing to \(N\) and both signs change together.

If \(s=e\), split \(D\). Use the original assignment of \(T\) with \(e=-J_0\). Thus \(v\) is isolated mixed for either \(U\) and \(h\) is also mixed. The two internal neighbors of \(d\) have at least one constant off-pair, since otherwise \(d\) could flip alone, contradicting the fixed product. Switch \(d\) to mixed. If both pairs are constant, take \(U=-d\) in terms of the former spin of \(d\), and otherwise take \(U=d\). This gives the mixed path centered at \(d\).

**Mark at the last position or its neighbor.** No assumption on \(J\) is needed here. In case 2 split \(Y\) by the single-row test. When \(b=c\) finish directly as above. Otherwise use the reversal. For a mark at \(h\), choose its bit to meet any required product at \(D\). A mixed edge \(sh\) with this sole mark has at least three units of slack. When the mark is at \(s\), omit \(h\) and every demand on \(D\). In the ordinary orientation \(s\) is saturated. In reverse \(s\) is isolated mixed, even when it also faces the saturated \(u\) or \(v\), and its temporary input serves as its mark. All other mixed marks are isolated. This proves the theorem.
