# Proof dependencies

[Paper](SmallPorts.pdf) · [Finite review](Verify.py)

| Result | Mathematical inputs | Finite evidence |
| --- | --- | --- |
| Theorem 1, sharp two-position lists | Degree balance, parity completion, substitution and the filling lemma in the appendix | All requests on the two representatives and the cube with an edge removed |
| Theorem 2, even smaller part | Reduced cuts, three preliminary tests and a mixed-input construction | Comparison with the complete table on K₂,₃ |
| Theorem 2, odd smaller part | Six remaining requests up to permutation and complement | All permutations at sizes 3, 5 and 7, excluding the cube obstruction at 3 |
| Lemma 6, auxiliary R and H | Maximize the root component after deleting a closed neighborhood. Two failures force a three-leaf star. Reattaching that star increases the parameter by four. | 37 weightings in R and 25 in H. Intermediate cases are retained whenever the direct test fails. |
| Requests 001, 011, 114 | R or H after the fixed contact choices | Bases in [Weights.txt](Weights.txt) |
| Request 012 | Separate common-neighbor construction. Otherwise use the maximizing choice to obtain singleton or star cases. | [Four proof trees](Plans.json), checked by [Branches.py](Branches.py) |
| Theorem 3, minimum-order counterexamples | Theorems 1 and 2, the substitution proposition, index preservation, Tait lifting, and the small-cut arguments in Section 7 | The small boundary tables above |

## Review points

- The exact pattern 011 on the cube is excluded. An odd smaller part alone does not ensure universality.
- The root in H has one input of bit one, unlike the six inputs of bit zero in R.
- In the last mixed case a six-position component with r vertices on the smaller side of the original three-position piece and k marked positions fails exactly when r + k is odd. The tree checker discards the provisional assignment and reconstructs all comparisons from the original three requests.
- All finite counts use the specified matrix or diagram generation order. They need not count distinct isomorphism classes.
- Size reduction of the whole graph requires minimality at fixed index. The two local extension theorems have no such hypothesis.

