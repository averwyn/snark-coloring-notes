# How the verification supports Theorem 1

## Logical order

```text
Appendix A (substitution) ────┐
§2 (indices below three)      ├─> smallest counterexample at fixed b = 3, 4 or 5
§2 (reduction and lifting) ───┘                │
                                               v
                            §3  maximum cut, boundary words, parities
                                               │
                ┌──────────────────────────────┼───────────────────┐
                v                              v                   v
     §§4–5 weighting plan             §6 Tait alternatives      §7 input lists
     and all failure children        and Hall fallback          and masks
                └──────────────────────────────┼───────────────────┘
                                               v
                     §7 soundness + finite run, 197,299 states excluded
                                               │
                                               v
                     §8 every maximum cut would have the paired stars
                                               │
                                               v
                         contradiction by switching the last star
```

The induction is over successfully completed checks. A refinement can keep the same boundary length. No appeal to a bound on graph order, on the number of vertices in the hidden pieces, or on the depth of a hypothetical failed search is made.

## Review points

| Obligation | Material to inspect | What has to hold |
|---|---|---|
| Reduction | §2, Appendix A, [standalone proof](Substitution.md) | Both possible conclusions must lift. The replacement preserves graph hypotheses and the exact bipartite index. |
| Inputs | §3, §7, `three.py`, `four.py`, `layouts.cpp` | Each actual maximum cut of a smallest counterexample occurs up to the stated symmetries. The lists can also contain unrealizable states. |
| Independent input coverage | `check_three.py`, `check_four.py`, `check_layouts.cpp`, [four](FourAudit.md), [five](LayoutAudit.md) | Compare with enumerations using different representations. Use both values of every free parity bit even when reversing the sides of a cut. |
| Normalization | `cover.cpp`, `literal` and `Engine::check` | Expose forced singletons, keep separate two-position links and reject only structural contradictions. |
| Local choices | §4 and `local.hpp` | Check agreement and unequal sums on explicit edges, boundary states on links and triples, and parity plus prescribed bits on larger pieces. The routine `audit` recomputes the consequences of the chosen plan. |
| Failure cases | §5 and `Engine::split` in `cover.cpp` | A failed extension must have a child in the enumeration. Check the two shores, repeated contacts, incompatible adjacent pins and the exceptional three-position branches. |
| Tait alternatives | §6, `tait.hpp`, `Engine::hall` | For a fixed choice of closures every allowed tuple of patterns must extend. The balanced eight-position Hall case at index four checks all required children. |
| Reuse and termination | §7 and `exactKey` | Store completed checks only. Compare all encoded types and adjacencies. Any resource assertion failure invalidates the run. |
| Exceptional root | §8, end of `cover.cpp` and [second account](LayoutAudit.md) | Only the displayed layout with its four specified parity bits is reserved. After switching, the new maximum cut has to be exceptional too. Connectedness rules out a closed chain. |

## Scope of the additional checks

The `--audit` option runs the following tests in addition to regeneration and coverage. They exercise the rules and implementations. Only the enumerations described in Section 7 have the role of exhaustive input coverage for the main theorem.

* `CheckBonds.py` checks failures against 211 small contracted diagrams, with 9,118 pin inputs plus separate repeated-label and parity tests.
* `CheckSplits.py` compares split descriptions with 8,163,996 labeled nontrivial subsets across 95,572 small tests and 78 larger samples.
* `CheckTables.py` checks 432 triple table entries, 35,454 Tait families and 4,233 colorability tests.
* `CheckSubstitution.py` checks 2,868 boundary lists on small pieces. The unrestricted assertion is proved in Appendix A.
* `check_four.py --mutations` and `test_audit.py` test order changes and require rejection of intentional omissions, duplicate orbits and other malformed input.

The independent programs do not constitute a second full implementation of the recursive cover. The run log gives the exact coverage figures and the expected exception count for each index.
