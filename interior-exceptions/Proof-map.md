# Guide to the proofs

The [manuscript](InteriorExceptions.pdf) uses binary edge weights in a simple cubic graph. A vertex sum includes all incident bits. Distinct sums at adjacent vertices are equivalent to a locally irregular two-edge-coloring since the two degrees are \(s\) and \(3-s\). A parity change is measured relative to a specified cut. The claims concern existence, impossibility under additional restrictions and exact costs on specified families.

## Filling a component

1. In Section 2, Lemma 2 is the necessary and sufficient test for a sole degree-three exception in a deficient component. The same test extends to sets of centers at distance at least four. [Centers.py](Centers.py) constructs witnesses.
2. In Sections 3–5, Lemmas 3–5 yield Theorem 1. A failure forces a separating pair at each deep vertex. Splitting these pairs gives the tree bounds. A direct two-contact argument and a choice of bridge bits handle general connected graphs. [Deep.md](Deep.md) gives a more detailed local test. [TwoContacts.md](TwoContacts.md) expands the two-contact proof.
3. [DeepFamily.md](DeepFamily.md) exhibits unbounded distance to the nearest contact with no single-exception filling for fixed exterior bits. It also shows why a bound on depth alone cannot replace the hypotheses. [Simultaneous.md](Simultaneous.md) gives different assignments on those same cubic completions and extends the rank argument of Section 6.
4. Section 6 proves Corollary 6 and Proposition 7. Use the part equations only together with the structural hypotheses used to derive them. Any omitted components must work for every allowed role choice. Section 7, Proposition 8, tests an arbitrary specified exception set directly on the full cubic graph. It imposes the exact integer comparisons through parity and two additional affine equations per same-parity edge.

## Additional results with few contacts

* [ThreeContacts.md](ThreeContacts.md) gives the three-contact theorem including the unique obstruction on \(K_{2,3}\) with its specified exterior data.
* [FourOrdinary.md](FourOrdinary.md) proves the four-contact result by first isolating a small cut, then treating a reduced component. It uses a matching choice for the restrictive components. [LargeFour.md](LargeFour.md) allows arbitrary four-cycles in reduced four-contact components of order at least twelve.
* [FiveContacts.md](FiveContacts.md) gives the five-contact classification without four-cycles, using the two-contact theorem. Its only exceptional graph is \(J\) of Section 8. The four bad ordinary lists fail even with unrestricted parities inside the graph, as shown on page 17.

**One consequence for mixtures.** Suppose the uncut edges form an induced matching and the nonempty remainder has minimum degree two and contains no four-cycle. Suppose every component has at most five contacts and none is \(J\). All components can be filled at once with at most one noncontact change per component. Choose distinct labels for all four-contact components by counting four attachments per label and four positions per such component. Orient each chosen label to give its assigned component one favorable contact. Finish other labels arbitrarily. The four-contact proof needs no more than this choice, and every other component works for any ordinary input. The same argument permits components of higher contact count that work for every ordinary input, for example those of Corollary 6.

## Changing the rule

Section 8, Theorem 9, uses Lemma 10 and Hall's theorem to handle any assembly consisting exclusively of copies of \(J\). [LocalTable.md](LocalTable.md) gives the 144 basic lists as explicit cases. Lemma 10 extends them to 192. The last page of Section 8 gives a sufficient matching condition for mixed components. [RingSnarks.md](RingSnarks.md) supplies a family of genuine snarks for the uniform case.

**Limit on wholesale substitution.** Consider the bipartite graph with rows \(0,\ldots,5\) and columns \(0,\ldots,6\). Row neighborhoods in column coordinates are
\[
 (4,5),\ (0,1,4),\ (0,2,6),\ (1,5,6),\ (2,3,5),\ (3,4,6).
\]
The ordered contacts are row zero followed by columns zero through three. This simple connected graph has no four-cycle and its contacts are independent. With the state numbers of Section 8 the list \((1,1,3,3,4)\) meets the restrictions in Lemma 10. [Assembly.py](Assembly.py) checks all \(2^{17}\) assignments and finds no extension on this thirteen-vertex graph. The example excludes uniform use of the same list rule. Other inputs remain available. Each contact's forbidden terminal sum is part of this test.

## Lower bounds and matching constructions

1. [FixedParity.md](FixedParity.md) and the earlier [BeyondEndpoints.pdf](BeyondEndpoints.pdf) supply the four-square obstruction, the ring and the expanded Petersen graph. The latter's [source](BeyondEndpoints.tex) and original construction scripts are included. This package uses the earlier structural proofs. The earlier paper's separate independent audit of its order-194 instance is outside this package.
2. [Contacts.md](Contacts.md) replaces each intervening cube by two twisted pieces. Each of the \(m\) ring groups forces a contact change at every maximum cut, even with no restrictions elsewhere. [Sharp.md](Sharp.md) shows that separate terminal sets force \(13m\) terminal changes on the same cuts. A single valid weighting realizes both counts and changes no noncontact in the remainder.
3. [HardFive.md](HardFive.md) gives the closed 108-vertex core, its terminal obstruction and the order-58 Petersen expansion. The 54-vertex example uses a nonmaximum cut. The 108-vertex graph is Tait-colorable. The 166-vertex example is a snark. Its statement about ordinary roles concerns induced maximum cuts.
4. Section 9, Theorem 11, uses both bases. The core is opened in row 5. A subdivision of \(K_4\) controls the new cut. Every induced optimum projects to the requisite base optimum and forces the canonical core. Counting odd inputs on intact rows gives the total lower bound. Parity adds one for odd \(k\). The fourteen words on page 22 realize all required choices on the opened core. [Frontier.py](Frontier.py) decodes the actual TeX appendix, compares [CoreWords.txt](CoreWords.txt) and recomputes every sum. Each constructed pair is minimal in terminal changes and total remainder changes, with the least possible number of contact changes. The theorem does not assert classification of all nonminimal triples.

The families in this note have small edge cuts. We use the convention that a snark is a connected bridgeless cubic graph with no proper three-edge-coloring. The unrestricted question of [Botler and Lomenha, Conjecture 2](https://arxiv.org/pdf/2612.37965#page=15) is not settled by these results.
