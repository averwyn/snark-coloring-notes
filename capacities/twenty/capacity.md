# A finite capacity test for paths of order at most five

Write \(P_k\) for a bit labelling of the edges of a cubic graph in which the sums \(d(v)\) of incident bits differ across every edge and the vertices of sums 1 or 2 induce a disjoint union of paths of order at most \(k\). We call vertices of sum 1 or 2 mixed and the others saturated. One-vertex paths are allowed.

## Local encoding

**Lemma.** For \(k\ge2\), the condition on the mixed vertices of a fixed labelling is equivalent to the following local conditions. Give each incidence at a mixed vertex a nonnegative integer capacity. At that vertex the three capacities sum to \(k-1\) and at least one is zero. Use capacity zero at every saturated incidence. At every edge with two mixed endpoints the two capacities sum to at least \(k\).

**Proof.** A zero-capacity incidence cannot belong to a mixed-mixed edge, since the opposite capacity is at most \(k-1\). The mixed graph has maximum degree at most two. Summing over a component with \(m\) vertices and \(e\) edges gives \(ke\le(k-1)m\). Thus cycles are impossible and each path satisfies \(m\le k\). Conversely, on a mixed path \(v_1,\ldots,v_m\), use the capacities \(i-1\) on the left and \(k-i\) on the right at \(v_i\), giving the third incidence zero. At the ends take an unused incidence for a missing direction. All path edges attain equality. This includes isolated mixed vertices. \(\square\)

A port state \((c,d,h)\) gives the incidence bit, vertex sum and capacity. In the next computation \(k=5\). In order of increasing \(c\), then \(d\), then \(h\), there are 22 states. For a fixed bit \(c\), the sum can be \(c,c+1,c+2\). The capacity has five choices at a mixed vertex and one at a saturated vertex. There are 74 vertex words on three ordered incidences, consisting of two saturated words and six mixed bit words with twelve capacity triples per word. A direct edge is represented by the symmetric \(22\times22\) Boolean matrix \(C\). Its entry is one if the bits agree, the sums differ and the capacity condition holds.

