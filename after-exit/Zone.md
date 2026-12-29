# A region of difference two at the terminals

We now consider a bridgeless nonbipartite \(H\) with \(x\in A\) and \(y,u,v\in B\) in \(H-uv\), where \(xu\) is an edge and \(y\notin\{u,v\}\). We use the three outcomes \(\mathcal M\) of DistinctMinority.md, allowing the terminals to be interchanged in outcome 3. In particular they suffice for saturation of \(r\) or for capacity at least three of its minority type. We can assume \(G\) has no one-edge deletion making it bipartite, by Section 15. Thus \(u\) is cubic.

Use the incidence system on \(A\) including \(x\), with ordinary triples at the cubic vertices of \(B\) other than \(u,v,y\). Put
\[
 Z=(x,z_1,z_2),\qquad N_H(y)=\{z_1,z_2\}.
\]
The positions are the free incidence of \(x\) and the two edges into \(y\). The vertices are distinct by triangle exclusion. Assume that \(Z\) meets three distinct maximal tight parts, but is contained in a subgraph of difference two.

**Proposition.** Under these assumptions \(\mathcal M\) holds.

Take an inclusion-maximal such subgraph \(P_0\), always expanding the constituent phases. We call this subgraph the region. It is connected, since a disconnected one of difference two would consist of two tight pieces. Its six slots include the three positions at \(Z\) and the edge \(xu\). The other neighbor \(p\) of \(x\) must be an ordinary triple in the region, since \(x\) would otherwise be isolated in it. Let \(b,c\) be the two other neighbors of \(p\). Write \(a\) for the neighbor of \(u\) other than \(x,v\). The neighbors of \(v\) other than \(u\) are denoted by \(g,h\), or by \(g\) alone when \(v\) is marked.

Delete \(x,p\) from the region and call the resulting incidence system \(L\). Its six positions are \(b,c,z_1,z_2\) and the last two slots of the region, with coincidences counted by incidences. We use a vertex letter also for its spin. The parts at \(z_1,z_2\) remain distinct since each tight subgraph of \(L\) is also tight in the original system. We can thus split this pair by a single row. In such a solution any common exposed spin at \(x,y\) will fit at \(y\).

Every nonempty set of ordinary triples exterior to \(P_0\) has strictly more **exterior** variables than triples. Otherwise adjoining these triples and their exterior variables to \(P_0\) would produce either a tight subgraph containing \(Z\), an enlargement at difference two, or a violation of the forest rule. Thus the ordinary exterior triples can be met using only the exterior variables. This remains true for any subsystem. One may select a pair in each shortened triple to have opposite spins, so any incidence supplied from \(P_0\) can be filled afterwards.

## The other defect contacts are all exterior

Assume \(a,g\) and, when present, \(h\) are outside the region. We shall use the following observation. For either prescribed saturated spin \(X\) at \(x\) we can keep the remaining exterior variables saturated and complete the mixed edge \(uv\), independently of the last two slots of \(P_0\). For cubic \(v\), solve the shortened exterior system and complement it as needed for \(agh=-X\), an odd number of factors. For marked \(v\) use its mark. All remaining marked triples can be completed freely.

Use any patterns inside the maximal tight parts of \(L\) with their boundary vertices saturated and mixed paths of order at most three. For \(z_1=z_2=S\) and at least one of \(b,c\) equal to \(S\), put \(X=-S\). This makes \(p\) nonconstant and gives outcome 3, using the observation.

Suppose \(z_1,z_2\) are split and \(b=c=B\). We may complement \(L\) for either sign of \(B\). For cubic \(v\) use the mixed path \(p,x,u,v\) with off-lists
\[
                   (B,B),\ (t),\ (a),\ (g,h).
\]
For \(g=h=a\) put \(B=-a\). Otherwise put \(B=a\). The path rule gives \(t\), which is accepted by \(y\). The exterior solution can indeed be chosen before \(B\), by the shortened count above.

If \(v\) is marked and \(g\) is cubic, move the exception from \(uv\) to \(vg\) by switching \(v\). Interchange the terminal names and the part names. The new first terminal is the old \(y\), which is adjacent to neither \(v\) nor \(g\) since \(g\) is outside. Apply DistinctMinority.md. Its minority conclusion is independent of which terminal was named first.

If \(v,g\) are both marked, let \(j\) be the other neighbor of \(g\). This vertex is exterior and distinct from \(u,v,p,y\). Omit its triple and saturate \(v\), keeping \(g,j\) a mixed edge. Choose \(B=a\). If \(g,j\) both have mark \(P\), set the spin of \(v\) opposite the remaining input of \(j\). In every other case any spin at \(v\) works. The mixed path \(p,x,u\) then has three of its four end positions equal to \(B\), so admits a center input \(t\) for either spin at \(v\). This proves outcome 1 in both path constructions.

Consequently, if no required witness exists then
\[
 bc z_1z_2=+1,\qquad z_1=z_2\ \Longrightarrow\ b=c=-z_1
\]
for all the chosen patterns and solutions on \(L\). A single row on nonempty support is always possible on the phases. The four positions must therefore meet every part evenly. Since \(z_1,z_2\) are in different parts, after relabeling the pairs in these parts are \(b,z_1\) and \(c,z_2\). For any patterns we may equate the spins at \(z_1,z_2\) by one row. Hence the pairs are forced negative in all patterns.

Use the switch of Section 13 of Fixed on each pair requesting equal spins. The contacts are distinct, and the saturated outcome is excluded. Thus \(z_1,z_2\) become mixed, with exposed spins \(-b,-c\) respectively, and both remaining positions on each part stay saturated. Equate \(b,c\) by a single row on the new phases and saturate \(x,y\) at \(-b\). The vertex \(p\) is isolated mixed, and the exterior observation still applies. This is outcome 2.

## One contact at the opposite defect endpoint

Suppose \(a\) is exterior and \(g\) is in the region. The other contact \(h\), if present, must be exterior. Otherwise adding \(u,v,y\) to the region leaves only the edge to \(a\). Choose a split at \(z_1,z_2\) in \(L\). We can saturate \(u\) provided its two other neighbors \(a,v\) can be made mixed with equal inputs facing \(u\), accepting the last two spins of the region in their given relative orientation. This is proved in ExteriorV.md. We then complete the mixed edge \(px\) by \(t=-ubc\) using \(u\) for the saturated spin, and \(y\) accepts \(t\).

## The contact \(a\) belongs to the region

The last slot after counting \(Z,xu,au\) must be a graph edge \(sw\) to an exterior vertex \(w\in B\). Otherwise adding \(u,y\) leaves just \(uv\) toward \(v\). The exterior \(E\) on the other side of \(uv,sw\) is connected, every bridge of \(E\) separates \(v,w\), and \(E\) is an even bipartite tail. If \(v=w\), it is a marked singleton. The interior has no marks. If \(s\notin\{z_1,z_2\}\), flip \(E\) so that \(sw\) becomes the defect. Again the new first terminal is the old \(y\) and is adjacent to neither defect endpoint. Apply DistinctMinority.md, since \(s\) is unmarked.

Thus \(s=z_1\), with spin \(T\) when saturated. Its positions are toward \(y,w\) and one ordinary neighbor. In particular \(s\ne a\), since otherwise it would be isolated in the region. The following two completions will suffice.

* If \(s,u\) are saturated at any specified spins, the tail makes \(w,v\) mixed with those two prescribed inputs. This is the same-color estimate, using complementation for the absolute signs.
* If \(s\) is saturated at \(T\) and \(u\) isolated mixed with its last bit to choose, it can join the tail with \(w\) mixed toward \(s\). With the other inputs at \(u\) constant use its minority position of capacity four and with these inputs split choose the accepted majority bit. This is the same estimate, normalizing \(T\) to bit zero if needed.

In particular, if \(z_1=z_2=T\) and one of \(b,c\) equals \(T\), we may take \(X=-T\) as above, with \(a\) saturated and the second completion at \(u\). This gives the minority witness of capacity three.

If \(a\) meets both \(p,y\), set \(a=T\) using the single row at \(z_1,z_2\). This is the preceding construction since \(a\) is one of \(b,c\).

Suppose \(a\) meets \(p\) but not \(y\), and name \(b=a\). Let \(m\) be its remaining neighbor. Saturate \(u\) and all \(A\) vertices of the region except \(x,a\). Omit the triple at \(m\). The row splitting \(z_1,z_2\) is still possible. Let \(D,F'\) be the other two spins at \(m\), and \(C\) the spin at \(c\). The path \(x,p,a,m\) has lists
\[
                       (U,t),\ (C),\ (U),\ (D,F').
\]
If \(D=F'\) use \(U=-D,t=C\), and if the pair is split use \(U=t=-C\). The path works and the first tail completion applies.

Suppose \(a\) meets \(y\) but not \(p\), so \(a=z_2\). Let \(m\) again be its remaining neighbor. In the same orientation omit the triple at \(m\). Choose its two other spins \(D,F'\) so that they are not both \(T\). One of their phases must differ from that of \(z_1\) since \(z_1\) already uses two positions toward \(y,w\). One row suffices.

If \(b\ne c\), return \(a\) to saturation with spin \(T\). The triple at \(m\) is nonconstant and the second tail completion gives the minority witness. If \(b=c\), take \(u\) saturated at \(U\) and \(t=-U\), giving the mixed edge \(px\). For \(D=F'=-T\) take \(U=T\), and for \(D=-F'\) take \(U=-T\). The path \(m,a,y\) with lists \((D,F'),(U),(T,t)\) works in either case. Use the first tail completion.

The case in which neither neighbor of \(a\) off \(u\) is \(p\) or \(y\) is treated in MarkedV.md. This proves the proposition.
