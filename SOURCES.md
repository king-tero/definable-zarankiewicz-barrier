# Sources and proof dependencies

The mathematical arguments in this article use the three fixed versions below. The page references are to the printed page numbers in the cited versions. For the first two works, the repository links also give the section files.

## The incidence model

[Zarankiewicz exponents for graphs definable over finite fields, v2.1.0](https://doi.org/10.5281/zenodo.25717021) · [source tree](https://github.com/king-tero/definable-zarankiewicz-exponents/tree/1c7213b64763c0122c5e98f1598d30b26153817f) · [article](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/definable.pdf)

The earlier paper forbids complete bipartite graphs in both orientations. In the present article only the number of common rows of $s$ columns is bounded. We use the following arguments from the earlier paper.

| Earlier result | Use in the present article |
| --- | --- |
| Sections 2.1 and 3.1 | The construction in Corollary 1.3 and the convention for fields and fixed presentations. |
| Lemma 3.1, Theorem 3.2 and Sections 4–5, pp. 7–16 | Finite certificates, changes of the vertex spaces, label and projection maps. The counting replacements for a single orientation are in Proposition 3.2 here. |
| Lemma 6.1, Theorem 6.2 and Lemma 6.4, pp. 17–19 | The bound for common rows of fixed columns, integral proper cuts and fields of independent lists. Section 3 constructs the required lists first on the row side. |
| Lemmas 7.1 and 7.3 and Theorem 7.4 | The column estimate and the exterior-product degree argument. Lemma 3.1 here replaces the low-rank estimate for row forms. |
| Lemmas 8.1–8.5, pp. 25–28 | Splitting a line bundle on a product, detecting its mixed class, and the trace argument. The class maps in Sections 6 and 7 use the product formula (8.1). |
| Proposition 9.1 and Lemma 9.2, pp. 28–30 | Restrictions of sections to a general curve, selection and descent on a fibre. The target is fixed before the fibre is selected. |
| Lemma 10.1 and Theorem 10.2, pp. 30–32 | Derivative sections and the two ordinary degrees. This use requires the independent lists in both orientations. |
| Sections 16.2–16.4 | Descent of configurations and rational projective links. For solution rows, Section 3 here replaces the earlier collision argument with an induction inside a full neighbourhood. |
| Lemma 18.1 and Section 19 | Position actions, exceptional permutation groups and the alternating conclusion for $s\ge7$. This argument uses the classification of finite simple groups. |
| Theorem 21.1 (alternating case) and Lemma 25.1 (pp. 64–65) | Simultaneous correction in a marked cover and persistence of the alternating action under the label cover. |
| Proposition 26.2, Proposition 27.1 and Corollary 27.2, pp. 69–70 | One Frobenius representative fixes compatible marks at all but at most two solution positions. |
| Lemma 28.1 and Theorem 28.2, pp. 72–74 | Realization over the ground field for the full labelled relation. The part names are exchanged here. |

The new exponential estimate uses one specified degree. It does not require the genus comparison of Sections 11–15 of the earlier paper.

## Choosing a definable cell

[Zarankiewicz bounds on arbitrary vertex subsets of definable graphs over finite fields, v1.1.0](https://doi.org/10.5281/zenodo.25717788) · [source tree](https://github.com/king-tero/definable-incidence-power-savings/tree/027a9f39b21297e72a49b819310c550a704423c9) · [article](https://github.com/king-tero/definable-incidence-power-savings/blob/027a9f39b21297e72a49b819310c550a704423c9/subsets.pdf)

Theorem 1.1 there allows arbitrary subsets on both sides for $s\le t\le2s-4$ and a different edge scale. The proof of Proposition 4.1, p. 16, explains how to choose new certificates after restricting a full labelled graph to definable cells. Lemmas 8.1 and 8.2 give that argument in the orientation and range required here. The proof of Theorem 1.2 then centres one input coordinate at a time.

## Constructions

[Smaller exponential thresholds for Zarankiewicz, Turán and multicolour Ramsey numbers](https://doi.org/10.5281/zenodo.25502630) · [source](https://github.com/king-tero/exponential-zarankiewicz-thresholds/blob/3ffed36a5ec82e0281eeda5cf4db7c39b37f0bed/thresholds.tex) · [article](https://github.com/king-tero/exponential-zarankiewicz-thresholds/blob/3ffed36a5ec82e0281eeda5cf4db7c39b37f0bed/thresholds.pdf)

- Lemmas 5–6 and Section 2.1 give the cut parameters, the terminal product and the failure probability. Section 9 here changes the last substitution when the characteristic divides a weight.
- Theorem 1 gives the prescribed construction. Proposition 9.1 here uses polynomials in the column label to obtain a bounded description of the entire family.
- Lemmas 8–11 and Theorem 3 give the flag count, the removal of dependent evaluation tuples and the symmetric colour construction. Proposition 9.2 here includes the loss in counting isotropic extensions in characteristic two and writes the removal as a fixed formula.
- Theorem 12 there bounds a particular weighted-degree argument. It does not state a lower bound for arbitrary definable graphs.

## Other primary sources

- [Bukh, Theorems 1 and 2(a)](https://arxiv.org/pdf/2107.04167#page=2) for the two earlier exponential construction bounds. [Milojević, Sudakov and Tomon, Theorem 1.3](https://arxiv.org/pdf/2403.08756v1#page=3) for the comparison with arbitrary point sets and polynomial tests.
- Chatzidakis, van den Dries and Macintyre give the uniform point count in [Main Theorem 3.7, p. 122](https://people.maths.ox.ac.uk/bays/mtpsf/ChDrMa92.pdf#page=16) and definability of the alternatives in [Proposition 3.8, p. 125](https://people.maths.ox.ac.uk/bays/mtpsf/ChDrMa92.pdf#page=19).
- [Poonen and Slavov, Theorem 1.5](https://arxiv.org/html/2001.08672v3) bounds the exceptional hyperplanes when nonempty fibres have equal dimension. Section 6 uses the theorem on irreducible supports. It does not infer reducedness of a pullback.
- [Pillay and Starchenko, Corollary 1.3, p. 2](https://arxiv.org/pdf/1310.7538v1#page=2) gives the definable partitions and cut discrepancy over fields of sufficiently large cardinality, including fixed characteristic.
- [Samuel, pp. 23–24](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr36.pdf#page=31) introduces Chow coordinates. Lemma 7.3 proves the extension across the normalization used here, including in positive characteristic.
- The Stacks Project covers [geometric irreducibility](https://stacks.math.columbia.edu/tag/054Q), [spreading it to fibres](https://stacks.math.columbia.edu/tag/0559), [geometric reducedness](https://stacks.math.columbia.edu/tag/0578), [fibre dimensions](https://stacks.math.columbia.edu/tag/05F6), [generic flatness](https://stacks.math.columbia.edu/tag/0529), [going down](https://stacks.math.columbia.edu/tag/00HS), [flatness of a relative Cartier divisor](https://stacks.math.columbia.edu/tag/00MF), [openness](https://stacks.math.columbia.edu/tag/01UA), [upper semicontinuity for proper maps](https://stacks.math.columbia.edu/tag/0D4I), [proper quasi-finite morphisms](https://stacks.math.columbia.edu/tag/02LS), [finite birational morphisms to normal schemes](https://stacks.math.columbia.edu/tag/0AB1) and [multiplicities](https://stacks.math.columbia.edu/tag/0AZU).
