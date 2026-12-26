# A logarithmic cut threshold for high.md

This note uses the entire setup and definitions of high.md. Under its other assumptions, the same conclusions hold if the cyclic cut threshold \(3b+4a+1\) is replaced by
\[
                      24a+28\lceil\log_2(b+1)\rceil.
\]
In particular, when \(a=0\), a cut threshold logarithmic in the number of uncut edges suffices for \(P_2\). As the two sufficient conditions are independent, one can take their minimum.

Write \(l=\lceil\log_2(b+1)\rceil\), so that \(l\ge2\). The girth is at least the new threshold by the same shortest-cycle argument. The independent set and the reduction to (2) in high.md remain valid. If any selected component has a forest as its complement, the matching proof there establishes (2) outright. We may therefore suppose this does not occur.

For a fixed subfamily \(I\), write \(D\) for the space of dependencies between the \(b-u\) projected mandatory rows. Let \(J\) be the coordinates of \(D\) not identically zero. Give each link of a path in \(J\) weight \(4/h\), where \(h\) is its number of links (4 or 6), and all other links zero. Each path in \(J\) contributes four units to the weights at selected components. Call the weight of a component minus \(4(r_C-1)\) its excess.

## Small ordinary trees

An ordinary tree is a tree component formed from singleton paths and variables only. If it uses \(s_C\) singleton paths its boundary size is \(3s_C+3\), and its excess is at most \(3-s_C\). Consider the ordinary trees of positive excess, necessarily with \(s_C\le2\). Take their parity rows on \(J\), obtained by counting the active links at the component modulo two without the numerical weights. Let \(F\) be the matrix of these rows. We claim
\[
       \sum_{\text{ordinary trees of positive excess}}\text{excess}
                            \le 4\operatorname{rank}F.                  \tag{3}
\]

Indeed, a path in \(J\) cannot occur twice at such a tree, since that gives a cycle of length at most \(5+4=9\). Each row has at least two active links, since a single active coordinate cannot vanish on all of \(D\). It suffices that in every nonempty subfamily some occurring column meets rows of total excess at most four. Pivot on that column and delete its rows. Repetition proves (3), as the pivot rows are independent.

If this is impossible, the incidence graph of the offending subfamily has minimum degree at least two on both sides. Each column of degree two has an adjacent row of degree at least three, since two rows of degree two each have excess at most two. Start at a column and take nonbacktracking steps to new columns through rows. Within two steps one always has at least two choices of continuation. Indeed, if the current column has just one available row and that row has degree two, at the next column either there are at least two available rows or its only remaining row has degree at least three. In the absence of a cycle on at most \(4l\) columns, distinct continuations out to depth \(2l\) never reach the same column, even at different depths. Otherwise a repeated vertex or two colliding walks yield a cycle of the stated size. This gives at least \(2^l>b\) columns. Consequently a cycle exists on at most \(4l\) columns. Lifting as in high.md costs at most four edges per ordinary tree, three per two-vertex path and five per four-vertex path. Its length is at most \(28l+2c\), less than the girth when \(a>0\). For \(a=0\), the nonbacktracking argument can be stopped earlier. Starting from the root gives at least two different next columns, and depth \(2l-1\) already gives at least \(2^l\) columns by the same two-step growth. Hence the bound there is at most \(7(4l-2)<28l\). This proves (3).

## Excess outside the small trees

Since \(F\) annihilates \(D\), the dimension of \(D\) is at most \(|J|-\operatorname{rank}F\). If (2) fails, the total excess is greater than \(4\operatorname{rank}F\). Hence the components outside the ordinary trees of positive excess must have positive total excess.

A nonordinary tree has boundary \(3s_C+7t_C+9u_C+3\) by its tree count. Its excess is thus at most
\[
             3-s_C+3t_C+5u_C
             \ \le\ 6t_C+8u_C-\max(0,s_C-3).
\]
The total possible positive contribution is at most \(6(a-c)+8c=6a+2c\). A cyclic component has boundary at least the cut threshold by assumption on its complement. Since this equals \(3r_C+4t_C+6u_C\), it has
\[
                  r_C\ge 6a+2c+4-2t_C-2u_C.
\]
In fact failure of this inequality would give boundary at most \(18a+6c+9-2t_C\). Its excess is at most \(4t_C+6u_C+4-r_C\), hence at most
\[
              -6(a-c-t_C)-8(c-u_C).
\]
One such component absorbs every possible positive excess of the nonordinary trees, and every other cyclic component has nonpositive excess. Therefore all components must be trees and
\[
                      \sum_C\max(0,s_C-3)<6a+2c.                     \tag{4}
\]
For \(a=0\) this is already impossible.

## A short lifted cycle

Take a nonzero dependency in \(D\), which exists if (2) fails for tree components. The same incidence multigraph as in high.md has minimum degree four at its path vertices and positive even degree at its used component vertices. A double edge already gives a cycle. Otherwise, from a path vertex, nonbacktracking two-edge steps to a path vertex offer at least three choices at every stage. In the absence of a cycle on at most \(2l\) path vertices, walking for \(l\) such steps gives at least \(3^l>b\) distinct destinations. Thus such a cycle exists.

Each traversed selected tree contributes at most \(2s_C+4t_C+5u_C\) edges when lifted. By (4), the total over the visited trees is at most \(6(2l)+2(6a+2c-1)+4(a-c)+5c\). The mandatory paths contribute at most \(3(2l)+2c\). Summing yields a cycle of length at most
\[
                    18l+16a+7c-2<24a+28l.
\]
This contradiction proves (2).
