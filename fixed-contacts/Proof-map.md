# Proof map

The reference text is Fixed.pdf. All page numbers in this table refer to that text. A boundary is an incidence position. Positions can belong to the same physical vertex, and distinct vertices can belong to a common maximal tight part.

~~~text
Six distinct cubic vertices, H bridgeless, opposite terminal colors
    Sections 1 and 2   States, paths, phase contraction and reversal
    Section 3          Balanced two-terminal pieces
        Section 4          A choice of saturated contacts or split pairs
            Section 5          Two ways to restore the exceptional edge
                Sections 6–10      One repeated pair in F
                Section 11         Two pairs, ordinary and terminal attachments
        Section 12         Rigid triples and four shared parts
            Section 13         Crossed pairing with two saturated boundaries
                Section 14         Both attachments at the branches
    Repeated.pdf, Theorem 1   F distinct with W repeated or at most two shared
    Repeated.pdf, Section 3 + Sections 3–4 here
        Section 15         Three shared parts
    Section 16         Additional marked branches
    Section 17         Central piece with two odd tails or same-side terminals
    Sections 18–20     Available branches and adjacent terminals in the core
    Section 21         Two marked neighbors and all deletions with bridges
    Section 22         Complete finite examples and scope
~~~

| Pages | Mathematical step | Check or supporting result |
|---|---|---|
| 1–5 | Terminal alternatives, slack on paths, independent differences and reversal law | The 74-word relation is supplied in base.py. OneEdge.py implements the local mixed-path predicate. |
| 5–10 | Signed matchings and the balanced-piece theorem. Two-edge cuts and the two matching classes at the missing edge | Boundary.py checks 510 deletions in the Heawood graph and six sums, four forced-opposite constructions and 195,222 labelled incidence systems. The arbitrary-order step uses [Funk, Jackson, Labbate and Sheehan](https://webspace.maths.qmul.ac.uk/b.jackson/detext.pdf), Theorem 2.2 and Lemma 4.9. |
| 11–14 | Disjunction (E), comparing two three-row tests for distinct W | Boundary.py checks paths. Layouts.py lists possible multiplicities for the outside columns. Exclusion 3 invokes OddEdge.pdf, Section 9. |
| 15–21 | One or two repeated pairs in W, a direct branch-to-defect contact, and a free input at p, q or y | BranchDefect.py and Layouts.py check local choices. The contracted subgraphs and union counts are structural arguments. |
| 21–29 | Two repeated pairs in F, four shared parts, a prescribed switch and the two branch attachments | Saturated.py checks word and switching rules and small examples. The kernel rotation and marked path argument are analytic. The four-shared-part proof also uses Repeated.pdf, Sections 3–4. |
| 29–34 | Three shared parts. Private vertex inside or outside the minimal obstructing subgraph | Repeated.pdf, Section 3, provides the two roots and the first structural reduction. Three.py checks the five layouts with the private phase active. Literal.py reconstructs the eight assignments with the private phase outside. |
| 34–36 | Extra marked cases and bridge consequences | Layouts.py checks 38 further branch choices. The bipartite inputs are in OddEdge.zip inside Repeated.zip. See BipartiteTails.md, OddTails.md, Orientation.md and EvenDoubleMark.md there. |
| 37–40 | Central piece with an available branch and no second pair row | Central.md uses Sections 3–14 and the path test from Repeated.pdf, Section 4. Central.py checks the local choices. |
| 40–44 | One or both central terminals adjacent to the defect | OneNear.py checks paths and the two endpoints of the affine moment calculation. Central.py checks the common-neighbor table in BothNear.md. |
| 44–46 | Induction on a central piece and restoration of two marked neighbors | Induction.md uses Sections 17–20, Double.pdf Theorem 1, OddEdge.pdf Section 4, and the earlier tail supplements. Peel.py checks the local freedom of the restored bit. The induction requires only smaller central pieces. |
| 47–48 | Examples, scope and references | Examples.py and Verifier.py check 32 complete certificates on eight graphs of orders 29, 35, 39 and 41. BridgeExamples.py verifies 5,760 marked instances on 20 graphs with bridged deletions by direct search on the word relation. |

Sections 3–10 prove the case of a single repeated pair in F without the later overlap arguments. A successful parity test gives sufficient conditions. A failed test alone never establishes nonexistence of a coloring. The programs check finite identities, assignments and small examples. They do not verify proofs about all graph orders.
