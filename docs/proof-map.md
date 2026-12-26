# Selected proof dependencies

[Reading guide](../README.md#reading-guide) · [How to verify](../REPRODUCTION.md)

A solid arrow points from a supporting result or computation to a result that uses it. A dotted arrow gives motivation only. Each paper numbers its own results. The diagram omits intermediate arguments. In particular, no path here settles the general snark conjecture.

```mermaid
flowchart TD
    Q["Joint p. 14 · prescribed exit question"] -.-> N["Exit Thm 2 · obstruction family"]
    L["Exit Lemma 1 · local rules"] --> N
    R["Exact relation for G60"] --> N
    S["Repeated pair of pieces"] --> N
    N --> C["Exit Cor 6 · no such ordering for Gm"]
    W["Exit Thm 5 · bipolar order of width at most 4"] --> C
    Q -.-> E["Exit Cor 12 · all blocks through order 18"]
    B["Exit Thm 4 · bounded kernels"] --> E
    F["Order 18 two-port projections"] --> E
    D["Residual enumeration and count"] --> E
```

## What the computations establish

- [Exit, Theorem 2](../prescribed-exits/Exit.pdf). The [edge list](../prescribed-exits/obstruction/G60.txt) gives the first block. [check.py](../prescribed-exits/obstruction/check.py) computes the two-terminal relation and checks a coloring after closing the ports. [series.py](../prescribed-exits/obstruction/series.py) checks the repeat identity used in the proof for arbitrary m. The RUP certificate provides a second check of failure at state 7 for the first block.
- **Exit, Corollary 6** uses the obstruction and Theorem 5 to rule out a particular bipolar order with the specified endpoints. The width calculation concerns a restricted class.
- **Exit, Corollary 12** uses Theorem 4, the order-18 frame tables with [projection.py](../prescribed-exits/obstruction/projection.py), and [order18.cpp](../prescribed-exits/order18.cpp) with [audit.cpp](../prescribed-exits/audit.cpp). The two residual counts are 5,289,515 and 4,028,754. This does not establish minimality of the 60-vertex obstruction.

## Other proofs in the collection

```mermaid
flowchart LR
    A["Five Thm 2 · partial assignment"] --> B["Five Cor 4 · combined criterion"]
    O["Five Thm 3 · orientation criterion"] --> B
    M["Mixed Thm 2 · mixed extension"] --> T["Mixed Thm 6 · bipartite cores"]
    H["Mixed Lemma 5 · wide offers"] --> T
    J["Joint Lemma 5 · rank condition"] --> K["Joint Thm 4 · cycle case"]
    P["ShortPaths Lemma 2 · excludes order four"] --> U["ShortPaths Thm 1 · sharp examples"]
    V["Explicit upper-bound colorings"] --> U
    I["IndexFive Thm 1 · small cuts"] --> Z["IndexFive Cor 2 · cyclic connectivity"]
```

See [Five](../capacities/Five.pdf), [Mixed](../mixed-edges/Mixed.pdf), [Joint](../joint-extension/Joint.pdf), [ShortPaths](../short-paths/ShortPaths.pdf) and [IndexFive](../independent-sets/index-five/IndexFive.pdf) for the full hypotheses. Two further starting points are [Independent, Proposition 1](../independent-sets/independent/Independent.pdf) for the feasible-set criterion and [Width, Theorem 1](../independent-sets/cutwidth/Width.pdf) for a sufficient ordering condition. Neither is assumed as a prerequisite for checking the 60-vertex example.

## Open in this collection

1. Does every triangle-free snark admit a locally irregular two-edge-coloring?
2. Can one always bound the order of each mixed path by five?
3. Can every eligible block offer P or N under the hypotheses needed in Exit, Theorem 3?
4. What is the minimum order of a block failing the original three trials? The current interval is 19 through 60, or 20 through 60 for two ports.
