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

## Proofs added in v0.3.0

```mermaid
flowchart TD
    P["SmallPorts · hidden pieces with 2 or 3 positions"] --> I["ThroughSix §2 · index 6 reductions"]
    I --> L["§3 · 1,024,868 layouts and all parity masks"]
    I --> S["§§4–7 · extension plans and failure branches"]
    L --> R["§8 · 19,493,767 roots closed by the first program"]
    S --> R
    R --> A["ThroughSix Thm 1 · index exactly 6"]
    B["ThroughFive Thm 1 · index at most 5"] --> C["Combined conclusion through index 6"]
    A --> C
    P --> F["FourPorts · four-position restrictions"]
```

The [index-six proof](../through-six/Proof-map.md) uses the [small-piece result](../small-ports/Proof-map.md). The [four-position paper](../four-ports/Proof-map.md) is separate. Its bound of eight counts vertices removed to reach a core and gives no absolute bound on the core. The [complete first computation](../through-six/Reproduction.txt) supplies the exclusions. The [partial second run](../through-six/SecondStatus.txt) checks acceptance by other routines while sharing candidate generation.

The [two-sided proof](../mixed-leaves/Proof-map.md) combines a leaf change, end-block counts and the tree of regions. It applies to an induced matching with nonempty connected remainder if at most one terminal meets two cut contacts, or if there are at most seven cut contacts. The [70-vertex example](../mixed-leaves/Example70.txt) and its infinite family attain the bound of three exceptions.

The [one-sided proof](../three-changes/Proof-map.md) allows unrestricted cut contacts. The [multiple-component argument](../five-and-six/Proof-map.md) uses different hypotheses and may switch the chosen maximum cut. Its thresholds count components, independently of the index-six enumeration.

## Proofs added in v0.2.0

```mermaid
flowchart TD
    S["Bipartite substitution and lifting"] --> K["ThroughFive §2 · minimal counterexample"]
    K --> L["§3 · layout and parity description"]
    L --> A["§§4–6 · plans, failure branches, Tait alternatives"]
    L --> B["§7 · input lists and masks"]
    A --> R["197,299 initial states excluded"]
    B --> R
    R --> C["§8 · last state excluded by cut switches"]
    C --> T["ThroughFive Thm 1 · bipartite index at most 5"]
    E["One-edge deletion hypothesis"] --> D["AfterExit Thm 1 · saturation alternative"]
    E --> H["AfterExit §§14–31 · other capacities and mixed exit"]
    D --> P["AfterExit Thm 3 · offer P or N"]
    H --> P
```

* The [index proof](../index-bounds/ThroughFive/Proof-map.md) needs a proof that the initial states and failure branches cover the candidate graphs. The [run log](../index-bounds/ThroughFive/Reproduction.txt) records the computations. Section 8 uses the exclusions at index five in a separate argument. This result supersedes the earlier small-cut hypothesis for index five.
* The [exit proof](../after-exit/Proof-map.md) works when deletion of the chosen port and at most one other edge suffices for bipartiteness. It does not assume that all three prescribed trials work.
* The [flow argument](../index-bounds/FlowCriterion/README.md) and [component notes](../index-bounds/OneSide/README.md) provide independent sufficient conditions with no index limit. They do not extend the enumeration to arbitrary index.

```mermaid
flowchart TD
    O["Ordinary attachment words"] --> D["UnifiedSelection Thm 1 · distance bound"]
    O --> U["Thm 2 · joint exception choices"]
    L["Local star assignments and tree parity completion"] --> U
    U --> F["§3 · refined rank after disconnection"]
    S["Lemma 3 · switch a maximum cut"] --> T["Thm 4 · rank h minus 1"]
    K["Region count in the ring"] --> W["Thm 5 · all optimal triples"]
    A["Four local patterns and seed witnesses"] --> W
```

The [selection proof map](../unified-selection/Proof-map.md) includes the connected, one-crossing and rank-deficient cases. The [interior exception results](../interior-exceptions/Proof-map.md) and [restrictions on terminal changes](../beyond-endpoints/Proof-map.md) use different families. The optimal triples in Theorem 5 refer only to its own family. Neither the optional [two-terminal computation](../unified-selection/EdgePieces.md) nor the [fragment construction](../unified-selection/PairPoles.md) is needed for that theorem.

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

1. Does every triangle-free snark admit a locally irregular two-edge-coloring? The combined index argument leaves the cases from index seven onward.
2. Can one always bound the order of each mixed path by five?
3. Can every eligible block offer P or N without the deletion hypothesis in AfterExit?
4. Can the exceptions always be chosen when the reserved regions overlap or the refined rank gain falls short?
5. What is the minimum order of a block failing the original three trials? The current interval is 19 through 60, or 20 through 60 for two ports.
