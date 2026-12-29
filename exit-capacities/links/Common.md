# Common neighbors in the exceptional link

This supplement uses the notation and strict smaller-order hypothesis of Descent.md. Consider any smaller connected link \(H\) with two distinct terminals \(x,y\), at least one additional input and all bridges separating the terminals. Suppose its internal relation satisfies \(I_H\subseteq D_1\), in that order. The same restrictions apply to \(D_0\), since it is smaller. A terminal may initially have a free input in addition to its attaching position. All free inputs are called marks.

## Reductions

1. Neither terminal is marked, and they cannot be adjacent.
2. No common neighbor can be marked.
3. If the two terminals have two common neighbors, one can pass to a strictly smaller link with internal relation contained in \(D_0\), still with at least one input and distinct nonadjacent terminals.

Thus in a link of least order satisfying the exceptional bound, at most one common neighbor remains. The last section gives additional restrictions for exactly one. These statements do not exclude a residual link with a single cubic common neighbor.

### Proof of the first two reductions

For any proper sublink \(K\) whose bridges all separate its terminals, the four unary tests of Descent.md apply. They do not require any extra marks on a nonsingleton link, since one attaching position serves as input and the other as exit. For a singleton link its remaining position carries an input and the assertion is a word test. In particular, for a pair relation \(F\), it suffices to show that for one orientation and one \(X=P,N\) the set
\[
              \bigcup_{\substack{(i,j)\notin F\\i\in X}}M[j]
\]
contains neither \(P\) nor \(N\). Then \(K\) has a realization with an internal pair in \(F\).

The smaller-link test at \(x\), with \(P\) at \(y\), forces saturation at \(x\) because trial 3 would otherwise require a minority capacity of at least three. Thus both terminals can be saturated with equal bits. Adjacent terminals would have the same sum, which is impossible.

Suppose \(x\) has a mark \(Z\in\{P,N\}\). Then \(x\) has only one edge in the link. Remove it to expose a new terminal, distinct from \(y\) by nonadjacency. The pair relation on the new link sufficient to violate \(D_1\) is
\[
       F=\{(a,y'):(i,u,x')\in W,\ u\in Z,\ a\in M[i],\
                                       (x',y')\notin D_1\}.
\]
For a mark at \(y\), transpose the bound. The unary test above works in all four cases. The relation has size 474 for \(P\) and 476 for \(N\). This proves assertion 1.

Now \(x,y\) each have two link neighbors. Let \(w\) be a common one. Write \(a,b\) for the other neighbors of \(x,y\), allowing \(a=b\) for now. In formulae below letters at a position stand for states. Put
\[
 \begin{split}
  U(i)&=\{(a',x'):(a',d,x')\in W,\ d\in M[i]\},\\
  J&=\{(a',b',k):(i,j,k)\in W,\ (a',x')\in U(i),\
                      (b',y')\in U(j),\ (x',y')\notin D_1\}.
 \end{split}
\]
The relation \(J\) on the three remaining positions of \(x,y,w\) has 370 triples.

If \(w\) has a mark \(Z\), deleting \(x,w,y\) leaves a link attached at \(a,b\). It is connected since otherwise one of its attaching edges would be a bridge not separating \(x,y\) in the original link. Its bridges must separate its two attaching positions for the same reason. If the positions coincide this can only be a singleton, since the one other edge at a coincident vertex would be a forbidden bridge. The relation \(M\{(a',b'):(a',b',k)\in J,\ k\in Z\}M\) has size 370 or 416 according as \(Z=P\) or \(N\). Both pass the sufficient unary test above, proving assertion 2.

### Proof of the third reduction

Now suppose \(a=b=u\). Both \(u,w\) are cubic. Delete \(x,y,w,u\), leaving a link \(K\) at the two remaining neighbors of \(u,w\). Again it is connected and any bridge separates the new terminals. All original marks remain. The sufficient relation on the terminals of \(K\) is
\[
 F=M\{(k,l):(i,j,k)\in W,\ (a',b',l)\in J,\
                            i\in M[a'],\ j\in M[b']\}M .
\]
It has 296 pairs and contains the relation of the single-vertex exit with trial 3. If the terminals are distinct and nonadjacent, insert that exit. The smaller-order hypothesis applies since at least one input remains. The singleton case and the two-vertex marked edge satisfy the same target by direct word tests.

Otherwise the terminals are adjacent and there are more vertices. Strip the adjacent pair as in Descent.md. The lifted relation \(\mathcal L(F)\) has complement exactly \(D_0\). Consequently the resulting link has its entire internal relation contained in \(D_0\). All marks remain and the terminals are distinct by triangle exclusion. They are nonadjacent by assertion 1. This proves assertion 3.

## Exactly one cubic common neighbor

Write \(c\) for the third neighbor of \(w\). The vertices \(a,b,c\) are now distinct by triangle exclusion and the unique-common-neighbor condition. On deleting \(x,y,w\), no attainable triple at \(a,b,c\) lies in \(J[M,M,M]\), a relation of size 4,316. This is a simultaneous exclusion. In particular every realization on the deleted graph avoids all the triples in that relation, regardless of the choice of the three local words when the vertices are restored.

If \(x,y,w\) are all mixed in a realization, the triple of states at \(a,b,c\) toward them must be a member of the set
\[
 \begin{gathered}
 (0,0,0),\ (0,21,0),\ (0,21,21),\
 (21,0,0),\ (21,0,21),\ (21,21,21),\\
 (10,10,0),\ (15,15,21).
 \end{gathered}
\]
This follows by taking the exterior products for each choice of three local words, removing \(J[M,M,M]\), and retaining the case of three mixed sums. In particular \(c\) is saturated in this case. A disconnected remainder causes no problem for this exclusion, since it uses only realizable triples.

There is also a sufficient test if \(a\) or \(b\) carries a mark. Suppose \(a\) is marked and let \(p\) be its other neighbor. Delete \(x,w,y,a\), and assume that the remaining graph is connected and \(b,c,p\) are distinct. If \(p\) is nonadjacent to \(b\), join \(p,b\) through a new vertex marked \(P\) and take \(c\) as exit. If \(p\) is nonadjacent to \(c\), one may instead join \(p,c\) through such a vertex and use \(b\) as exit. In either case trial 3 at the exit suffices for the original extension outside \(D_1\), contradicting the exceptional bound. With \(b\) marked the analogous first choice, joining \(p,a\) and using \(c\) as exit, always works under the corresponding hypotheses. The second works if that mark is \(N\).

Indeed the new graph in each case is connected, simple and triangle-free. Every bridge separates the new marked vertex from the chosen exit. To see this, a bridge of the remainder before insertion must have a contact on both sides, since a shore without a contact would have been separated from both \(x,y\) already in \(H\). An edge that is still a bridge after the insertion must therefore separate the lone contact from the other two. The new edges themselves lie on cycles by connectedness of the remainder. Thus the smaller-link test provides trial 3. The local inclusion is checked by exposing the additional edge at the marked vertex, allowing its input mask, and comparing the resulting sufficient ternary relation with the product of the trial-3 set at the chosen exit and the exterior relation of a vertex marked \(P\) at the two remaining contacts.

The exact calculations use only the 74 words and the edge relation. Run python -B Common.py with Python 3.10 or newer. The output is recorded in common.txt.
