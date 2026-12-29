# Deleting the exit gives a bipartite graph with a nearby mark

Use the definitions and local rules of Bipartite.md. The incidence lemma up to (1) and the independent-representative argument there do not use a cyclic cut hypothesis.

**Theorem.** Suppose \(G\) is a finite simple connected bridgeless triangle-free block with the standard \(P,N\) inputs, \(H=G-r\) is bipartite and at least one mark is at graph distance at most two from \(r\). Then there is an assignment saturating \(r\) or an assignment simultaneously saturating \(x,y\), its two neighbors. Thus if \(r\) is unsaturable, one mixed type attains four. There is no bound on cuts, on the order, or on the number or types of inputs.

If \(x,y\) have the same bipartition color, \(G\) itself is bipartite and the incidence lemma gives a saturated exit as in Bipartite.md. Otherwise let \(A,B\) be the parts of \(H\). We call an \(A\) or \(B\) vertex a variable when it is to be saturated, with a bit to be chosen. In every use below, on the specified side we give all ordinary cubic vertices off the stated exceptions nonconstant triples of variable neighbors. The incidence lemma with no additional equations always provides these choices. All other isolated mixed vertices, including any remaining marks, can then be completed. A marked vertex designated saturated always accepts its saturated state.

## A terminal is marked

Let \(x\in A\) be marked and let \(p\) be its neighbor in \(H\).

* If \(p\) is cubic, use variables \(A\setminus\{x\}\) with ordinary triples in \(B\) except at \(p,y\). Make \(y\) mixed by choosing a suitable bit \(t\) for \(r\). Make \(x,p\) a mixed path of order two. Its single mark allows the other three contact bits to be prescribed arbitrarily. This saturates \(r\).
* If \(p\) is marked, use variables \(B\setminus\{p\}\), including \(y\), and saturate \(x\) independently. Let \(u\) be the other neighbor of \(p\). Use the ordinary triples in \(A\) except at \(x,u\). Make \(p,u\) a mixed path of order two. The bit at \(x\) can meet its only possible extra requirement, when both marks on this path are \(P\). Both terminals are now saturated and \(r\) can be isolated mixed with capacity four.

## A cubic terminal has two marked neighbors

We may assume both terminals are cubic. Suppose \(x\in A\) has marked neighbors \(p,q\) in \(H\). Write \(u,v\) for the respective other neighbors of \(p,q\).

First suppose \(u\ne v\). If neither of the two adjacent pairs \(p,u\) and \(q,v\) consists of two marked \(P\)'s, take \(B\setminus\{p,q\}\) as variables, including \(y\). Saturate \(x\) independently, using the ordinary triples in \(A\) except \(x,u,v\). The two mixed paths \(p,u\) and \(q,v\) accept these choices by the two-vertex rule. In fact both isolated types at \(r\) work since \(x\) can take either bit.

Otherwise suppose \(p,u\) are both marked \(P\), and let \(b\) be the other neighbor of \(u\). Take \(A\setminus\{x,u\}\) as variables. In \(B\) use ordinary triples except at \(y,b,p,q\). Saturate \(p\) independently with bit \(e\). Make \(x,q\) a mixed edge. This edge's lone mark permits arbitrary contact bits \(t,e,v\) at \(r,p,v\). If \(b=y\), make \(u,y\) another mixed edge with its lone mark, allowing both \(e,t\). Otherwise choose \(t\) so \(y\) is mixed and make \(u,b\) a mixed edge. Its only possible restriction is on \(e\), which is free. This saturates \(r\).

Now suppose \(u=v\). The vertex \(u\) is cubic by connectivity, since \(y\) is outside the four-cycle \(x,p,u,q\). Let \(b\in B\) be its remaining neighbor. In fact \(b\ne y\). If \(b=y\), the third edge at \(y\), besides \(yr,yu\), is a bridge because all other incidences of \(x,p,u,q,r\) are occupied. Use as variables \(A\setminus\{x,u\}\). Use ordinary triples in \(B\) except at \(y,b,p,q\). Choose \(t\) making \(y\) isolated mixed and saturate \(r\) with this bit. At \(b\) we can obtain one of the following states directed toward \(u\).

1. If its two other bits differ, the free choice \(t\) on \(bu\) gives a majority bit. If \(b\) is marked, we may choose its input bit to agree with its ordinary contact instead.
2. For two agreeing bits, put their opposite on \(bu\). This gives a minority bit.

In the unmarked case the incidence toward \(u\) can take capacity four before the link is attached. In the marked case give that incidence two and the input two. For each of the four \(P,N\) choices on \(p,q\), a direct word test shows that the four-cycle, with \(r\) saturated at \(t\), accepts either a majority bit \(t\) or a minority bit of either value on \(bu\) at \(b\), provided the capacity there is at least one. The test is given in NearMarks.py. It considers the two disjoint paths through \(p,q\) simultaneously against the two words at \(x,u\). This completes the repeated-neighbor case.

## A cubic terminal has exactly one marked neighbor

Assume \(x\in A\) has one marked neighbor \(p\) in \(H\) and one cubic neighbor \(q\). The terminal \(y\in B\) is cubic. Use the variables \(A\setminus\{x\}\), with all ordinary cubic triples of \(B\) except \(q,y\). Write \(a\) for the remaining neighbor of \(p\), \(b,c\) for the two remaining neighbors of \(q\), and \(v,w\) for the two remaining neighbors of \(y\). All five names denote variable occurrences, allowing coincidences except \(b\ne c\) and \(v\ne w\).

We first try to make \(p,x,q\) a mixed path and \(y\) isolated mixed with \(r\) saturated at bit \(t\). Either of the following single rows suffices on its own, in addition to the ordinary triples.
\[
                 v+w=1,\qquad a+b+c+v=1.
\]
For the first row choose the input bit at \(p\) to give odd weight on the four off-path positions at \(p,q\). Their value determines \(t\) by the three-vertex rule. For the second row take \(t=1-v\). The three bits \(a,b,c\) have either one or three entries unlike \(v\). With one such entry choose \(v\) at the input of \(p\), giving majority \(v\) and odd weight. With three such entries choose \(1-v\) at the input, giving the constant word. In both cases the three-vertex rule gives \(t\) as required. This row can be used even when \(v\) occurs again among \(a,b,c\).

Suppose the sufficient criterion (1) fails for each row separately. A component with one more variable than triples will be called tight, and we include isolated variables. Failure for a single row means that some incidence subfamily has only tight components and even multiplicity of the row on each of them.

Two tight subgraphs sharing a variable have tight union. To see this, count variables minus triples on the intersection and union of their respective variable and triple sets. Both differences are positive, since the intersection contains a variable and equality of counts in any nonempty incidence subgraph would close a cubic component of \(G\) missing \(r\). Their sum is two. In particular the union is connected and tight. Consequently maximal tight subgraphs partition the variables.

Failure for \(v+w\) puts both \(v,w\) in one maximal tight subgraph \(C\). Failure for \(a+b+c+v\) puts at least one occurrence among \(a,b,c\) in that same \(C\), since the multiplicity on \(C\) must be even. The three unused incidence slots at the variables of \(C\) are now exhausted by the two contacts to \(y\) and exactly one contact to \(p\) or \(q\). This counts repeated variables correctly. In particular every variable in \(C\) is cubic in \(G\).

Reverse the choice of saturated part within \(C\). More precisely, saturate all triple vertices in \(C\) and saturate \(y\). Treat these as a new variable set. The original variables of \(C\) are now mixed, with ordinary triples on their new variable neighbors except for the vertex \(z\) at the single outgoing contact to \(p\) or \(q\). Retain the original variables outside \(C\), add \(x\) as a saturated vertex, and retain all ordinary triples outside \(C\). Both ordinary triple systems can be solved separately with no extra equations. The bit at \(x\) is free since \(x\) is adjacent only to \(p,q,r\).

If the outgoing contact is toward \(p\), make \(p,z\) a mixed edge with one mark. Choose the bit at \(x\) making \(q\) mixed, which is always possible since its other two neighbors are saturated. If the contact is toward \(q\), make \(q,z\) a mixed edge with no marks. Its four other contact bits must have odd parity, achieved by the free bit at \(x\). Now \(p\) is an isolated mixed input. In both cases the resulting adjacent vertex sums are distinct, the path budgets hold, and \(x,y\) are saturated simultaneously. Thus \(r\) can take capacity four. This proves the theorem.

The last argument also works if the contact to \(p\) or \(q\) is at \(v\) or \(w\). That vertex becomes the mixed endpoint \(z\), whose edge to \(y\) is simply one of its two saturated contacts. The theorem does not assume a solution on smaller blocks.
