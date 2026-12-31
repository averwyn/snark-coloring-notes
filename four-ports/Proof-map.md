# Proof dependencies

Use [the paper](FourPorts.pdf) and the [companion](SmallPorts/SmallPorts.pdf) together.

```text
SmallPorts, Theorems 1 to 3 and Section 7
       |
       +-- Local replacement at two and three positions
       |      +-- Sections 2 and 3, Narrow.py  --> Theorem 2
       |      +-- Central bridge and two halves
       |             +-- Section 4, Bridge.py --> Theorem 1, part 1
       |
       +-- Section 5, reduced pieces and four-position replacement
               |
               +-- Section 6, deleting vertices / separating two shores
               +-- Section 7, parity and the additional list 0333
                        |
                        +-- Section 8, Verify.py --> Theorem 1, part 2

Section 9, Examples.py --> limits of two uniform substitutions
```

The 144 bridge tests can use the longer lists from the companion without relying on Theorem 2. The 8,836 joins use a separate enumeration.

## What to check

1. The bridge in Section 4 belongs to a hidden piece, even though the full graph is bridgeless. In LL the extra joining edge connects two vertices whose sums can both change. Its comparison must be checked explicitly.
2. The all-equal boundary pattern of a Tait coloring in Section 5 uses bridgelessness and Hall's theorem on the graph after deleting all contacts.
3. In Section 6 a two-vertex child of D would put two original contacts next to one another. This rules out the exceptional child before applying the reduced-piece lemma.
4. In Section 7 the extra local row is used only with even class size. The pin at the zero input from the vertex called p may share its contact with another position, whose bit is one.
5. Tables are sufficient lists. Every time a list is identified up to permuting its positions, all orders are restored before the next operation. An inclusion permits replacement only if the target graph is smaller. Applying A to a four-cycle merely reproduces the six-vertex starting graph.

