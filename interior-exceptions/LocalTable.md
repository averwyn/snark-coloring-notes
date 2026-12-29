# The eleven-vertex piece

Write the two triples of edges at the degree-three vertices of
\(Y\) as \(d(x,u_1,u_2)\) and \(e(x,v_1,v_2)\). The four
contacts \(y_{ij}\) of \(Y\) join \(u_i\) to \(v_j\) by paths
of length two. A state is (exterior bit, exterior sum). Use
\[
  1=(0,1),\quad 2=(0,2),\quad 3=(1,1),\quad 4=(1,2).
\]
Allow \(1,2,4\) at \(x\) and \(1,3,4\) at each \(y_{ij}\), with
at most one occurrence of state 1 among the four. All
\(3(2^4+4\cdot 2^3)=144\) lists extend.

Initially put both internal edges at each \(y_{ij}\) equal to
its exterior bit and all other edges zero. Thus a contact of
state 1 there has sum zero and all others sum three.

* If \(x\) has state 4, keep this assignment. The sums at
  \(x,d,e\) are \(1,0,0\), and each \(u_i,v_j\) has sum one or two.
* Otherwise, if some \(y_{ij}\) has state 1, mark it. If there is
  no such contact but one has state 4, mark any such contact and
  change its two internal bits to zero. In either case give
  \(du_i,ev_j\) bit one. Each \(u_k,v_k\) now has sum two, the
  sums at \(x,d,e\) are \(0,1,1\), and the marked sum is zero
  or one, respectively.
* Only four occurrences of state 3 remain to consider. For
  state 1 at \(x\), give \(xd,xe\) bit one. The sums at
  \(x,d,e\) are \(2,1,1\), and all \(u_i,v_j\) have sum two.
  For state 2 at \(x\), start afresh and give bit one only to
  \[
      xe,\ ev_1,\ v_1y_{11},\ v_1y_{21},\ u_1y_{12},\
      u_2y_{22},\ v_2y_{22}.
  \]
  The sums at \(x,d,e\) are \(1,0,2\), at \(u_1,u_2,v_1,v_2\)
  they are \(1,1,3,1\), and the four contact sums are two
  except for sum three at \(y_{22}\).

These sums differ on every internal edge and avoid all exterior
forbidden sums.
