# Sources and proof dependencies

This guide separates the earlier results from the arguments that have to be proved for a prescribed orientation. Links to earlier papers are pinned to the versions cited. Page references in the table refer to those papers.

## A route through the proofs

- [Theorem 1.1](barrier.pdf#page=2) follows from Theorem 1.2 and Proposition 9.1. Proposition 9.2 supplies the separate assertion for both orientations.
- For Theorem 1.2, [Section 2](sections/scheme.tex) isolates a dense survivor and states the required degree in Theorem 2.1. [Proposition 3.2](sections/model.tex) supplies the terminal model. Only the bound on common rows of columns is imposed.
- [Theorem 5.1](sections/tangent.tex) is a separate geometric result, with field orders tending to infinity. [Section 4](sections/isolate.tex) translates a loss of tangent rank into local multiplicity. [Proposition 6.1](sections/large.tex) uses the span alternative of Theorem 5.1. [Proposition 7.1](sections/small.tex) uses the degree alternative. Together these prove Theorem 2.1.
- [Section 8](sections/transfer.tex) converts the alternating action and the degree into rational tuples with compatible marks. The last step works on the full labelled relation. It incorporates the selected columns and bounds the costs of the deleted edges and missing rows.
- [Section 9](sections/examples.tex) is independent of Sections 2–8. Its two point-counting constructions are probabilistic existence arguments.

## The incidence model

[Zarankiewicz exponents for graphs definable over finite fields, v2.1.0](https://doi.org/10.5281/zenodo.25717021) · [source tree](https://github.com/king-tero/definable-zarankiewicz-exponents/tree/1c7213b64763c0122c5e98f1598d30b26153817f) · [article](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/definable.pdf)

The earlier paper forbids complete bipartite graphs in both orientations. In the present article only the number of common rows of $s$ columns is bounded. We use the following arguments from the earlier paper.

| Earlier result | Use in the present article |
| --- | --- |
| Sections 2.1 and 3.1 | The construction in Corollary 1.3 and the convention for fields and fixed presentations. |
| [Lemma 3.1 and Sections 3–5](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/reduction.tex#L23-L255), pp. 7–16 | Lemma 2.2 gives the certificate proof. Section 3.1 builds the matched covers and gives the two incidence counts needed to start the reduction. The bilateral theorem in that paper is not assumed for a single orientation. |
| [Lemma 6.1, Theorem 6.2 and Lemma 6.4](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/cuts.tex#L55-L176), pp. 17–19 | The bound for common rows of fixed columns, integral proper cuts and fields of independent lists. Section 3 constructs the required lists first on the row side. |
| [Lemmas 7.1 and 7.3 and Theorem 7.4](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/linear.tex#L19-L355) | Section 3.2 here proves the column-fibre estimate and a shorter rank estimate for the exterior product. It uses the projective span argument of Theorem 7.4. The estimate $R\ge 3s+1$ suffices here, even though the earlier rank estimate is stronger. Lemma 3.1 here treats row fibres. |
| [Lemmas 8.1–8.5](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/divisors.tex#L19-L272), pp. 25–28 | Splitting a line bundle on a product, detecting its mixed class, and the trace argument. The class maps in Sections 6 and 7 use the product formula (8.1). |
| [Proposition 9.1 and Lemma 9.2](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/divisors.tex#L273-L435), pp. 28–30 | Restrictions of sections to a general curve, selection and descent on a fibre. The target is fixed before the fibre is selected. |
| [Lemma 10.1 and Theorem 10.2](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/divisors.tex#L437-L573), pp. 30–32 | Derivative sections and the two ordinary degrees. This use requires the independent lists in both orientations. |
| Sections 16.2–16.4 | Descent of configurations and rational projective links. For solution rows, Section 3 here replaces the earlier collision argument with an induction inside a full neighbourhood. |
| [Theorem 21.1, alternating case](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/correction.tex#L18-L120) | Lemma 8.1 proves the required special case, including central differences and the lift from abelian to group projections. |
| [Lemma 25.1 and Section 26.1](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/marks.tex#L14-L97) | Lemma 8.1 proves persistence under the new label cover and controls the residual action after fixing a whole block. |
| [Sections 27–28](https://github.com/king-tero/definable-zarankiewicz-exponents/blob/1c7213b64763c0122c5e98f1598d30b26153817f/sections/marks.tex#L159-L305) | Lemma 8.1 uses one element of the Frobenius coset to fix marks on at least $D-2$ positions and one twist to realize all of them. |

### Why six solutions suffice

Section 3.3 replaces the exceptional group analysis of Sections 18–19 of the earlier article. The following are the group classification inputs. The classification of finite simple groups is a dependency.

- [Kantor, Theorem 2, p. 66](https://pages.uoregon.edu/kantor/PAPERS/homogeneousdes.pdf#page=1) concerns geometric lattices with an action transitive on ordered bases. The independent-list argument gives this hypothesis for the rank-six truncation. In part (ii) of that theorem, the lattices of $S(3,6,22)$, $S(4,7,23)$ and $S(5,8,24)$ have ranks four, five and six, respectively. The 65-point unital in part (iii) has rank three. Only the Steiner system on 24 points reaches rank six. Its exclusion uses closure in the original field, where there is an independent seventh point.
- [Araújo and Cameron, proof of Theorem 2.5, 2015 version](https://arxiv.org/pdf/1512.05608v1#page=7) gives the Boolean case. Here the action is six-transitive on at least twelve points. The [journal article](https://doi.org/10.1090/tran/7274) also lists Wolfram Bentz.
- [Cameron and Kantor, Theorem I](https://pages.uoregon.edu/kantor/PAPERS/antiflag.pdf) applies to the doubly transitive action on the projective points. An independent list of length $s$ forces vector dimension at least $s$, so the dimension-four exception cannot occur.

The new exponential estimate uses one specified degree. It does not require the genus comparison of Sections 11–15 of the earlier paper.

## Choosing a definable cell

[Zarankiewicz bounds on arbitrary vertex subsets of definable graphs over finite fields, v1.1.0](https://doi.org/10.5281/zenodo.25717788) · [source tree](https://github.com/king-tero/definable-incidence-power-savings/tree/027a9f39b21297e72a49b819310c550a704423c9) · [article](https://github.com/king-tero/definable-incidence-power-savings/blob/027a9f39b21297e72a49b819310c550a704423c9/subsets.pdf)

Theorem 1.1 there allows arbitrary subsets on both sides for $s\le t\le2s-4$ and a different edge scale. The [proof of Proposition 4.1](https://github.com/king-tero/definable-incidence-power-savings/blob/027a9f39b21297e72a49b819310c550a704423c9/sections/grids.tex#L140-L183), p. 16, explains how to choose new certificates after restricting a full labelled graph to definable cells. Lemmas 8.1 and 8.2 give that argument in the orientation and range required here. The proof of Theorem 1.2 then centres one input coordinate at a time.

## Constructions

[Smaller exponential thresholds for Zarankiewicz, Turán and multicolour Ramsey numbers](https://doi.org/10.5281/zenodo.25502630) · [source](https://github.com/king-tero/exponential-zarankiewicz-thresholds/blob/3ffed36a5ec82e0281eeda5cf4db7c39b37f0bed/thresholds.tex) · [article](https://github.com/king-tero/exponential-zarankiewicz-thresholds/blob/3ffed36a5ec82e0281eeda5cf4db7c39b37f0bed/thresholds.pdf)

- [Lemmas 5–6 and Section 2.1](https://github.com/king-tero/exponential-zarankiewicz-thresholds/blob/3ffed36a5ec82e0281eeda5cf4db7c39b37f0bed/thresholds.tex#L141-L246) give the cut parameters, the terminal product and the failure probability. Section 9 here changes the last substitution when the characteristic divides a weight.
- Theorem 1 gives the prescribed construction. Proposition 9.1 here uses polynomials in the column label to obtain a bounded description of the entire family.
- [Lemmas 8–11](https://github.com/king-tero/exponential-zarankiewicz-thresholds/blob/3ffed36a5ec82e0281eeda5cf4db7c39b37f0bed/thresholds.tex#L292-L512) and Theorem 3 give the flag count, the removal of dependent evaluation tuples and the symmetric colour construction. Proposition 9.2 here includes the loss in counting isotropic extensions in characteristic two and writes the removal as a fixed formula.
- Theorem 12 there bounds a particular weighted-degree argument. It does not state a lower bound for arbitrary definable graphs.

## Other primary sources

- [Boissière, Gabber and Serman, Section 3.1 and Remark 5.3](https://arxiv.org/pdf/1104.1861v4#page=8) describe the mixed divisor class on a product of normal projective varieties. The proof of their Theorem 5.1 realizes the mixed term by the Poincaré bundle. Section 3.2 uses this on smooth opens.
- [Bukh, Theorems 1 and 2(a)](https://arxiv.org/pdf/2107.04167#page=2) give the two earlier exponential construction bounds.
- [Milojević, Sudakov and Tomon, Theorem 1.3](https://arxiv.org/pdf/2403.08756v1#page=3) gives the context for the comparison in Section 1. Both parts in our comparison have order $q^s$ in ambient dimension $s$ over the field of order $q$. Section 1 proves the bound directly. See the [correction below](#a-size-restriction-in-the-comparison).
- Chatzidakis, van den Dries and Macintyre give the uniform point count in [Main Theorem 3.7, p. 122](https://people.maths.ox.ac.uk/bays/mtpsf/ChDrMa92.pdf#page=16) and definability of the alternatives in [Proposition 3.8, p. 125](https://people.maths.ox.ac.uk/bays/mtpsf/ChDrMa92.pdf#page=19).
- [Poonen and Slavov, Theorem 1.5](https://arxiv.org/html/2001.08672v3) bounds the exceptional hyperplanes when nonempty fibres have equal dimension. Section 6 uses the theorem on irreducible supports. It does not infer reducedness of a pullback.
- [Pillay and Starchenko, Corollary 1.3, p. 2](https://arxiv.org/pdf/1310.7538v1#page=2) gives the definable partitions and cut discrepancy over fields of sufficiently large cardinality, including fixed characteristic. The constant controls the reciprocal cell proportions and formula complexity. The discrepancy error uses the product of the two original cell sizes, even for arbitrarily small test subsets. This normalization is used in Section 8.
- [Samuel, pp. 23–24](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr36.pdf#page=31) introduces Chow coordinates. Samuel takes one block of coefficients for each of the hyperplanes. The associated multihomogeneous form recovers the variety, and cycle multiplicities enter by taking products with powers. Lemma 7.3 proves the extension across the normalization used here, including in positive characteristic.
- The Stacks Project covers [geometric irreducibility](https://stacks.math.columbia.edu/tag/054Q), [spreading it to fibres](https://stacks.math.columbia.edu/tag/0559), [geometric reducedness](https://stacks.math.columbia.edu/tag/0578), [fibre dimensions](https://stacks.math.columbia.edu/tag/05F6), [generic flatness](https://stacks.math.columbia.edu/tag/0529), [going down](https://stacks.math.columbia.edu/tag/00HS), [flatness of a relative Cartier divisor](https://stacks.math.columbia.edu/tag/00MF), [openness](https://stacks.math.columbia.edu/tag/01UA), [upper semicontinuity for proper maps](https://stacks.math.columbia.edu/tag/0D4I), [proper quasi-finite morphisms](https://stacks.math.columbia.edu/tag/02LS), [finite birational morphisms to normal schemes](https://stacks.math.columbia.edu/tag/0AB1) and [multiplicities](https://stacks.math.columbia.edu/tag/0AZU).

## A size restriction in the comparison

The second version repeated the minimum in the display of [Milojević, Sudakov and Tomon, Theorem 1.3, p. 3](https://arxiv.org/pdf/2403.08756v1#page=3) without restricting the two sizes. The [report on the second version](https://certxiv.org/abs/certxiv:2612.00223v2) pointed out the following obstruction. Over a field with at least $L^2$ elements choose sets $A,B$ of sizes $L,L^2$. Use rows $(a,0)$ for $a\in A$ and columns $(a,b)$ for $(a,b)\in A\times B$. Join equal first coordinates. This is a union of stars with $m=L$, $n=L^3$ and $L^3$ edges, free of $K_{2,2}$. The minimum of $\sqrt m\,n$ and $m\sqrt n$ is only $L^{5/2}$. Thus the displayed estimate cannot hold without qualification. No theorem of this paper uses that estimate.

## Where one orientation suffices

The first step in Section 3.1 takes the quotient of the column labels. Its differential test is in the resulting column variable. The quotient of row labels leaves that variable fixed. Its own differential test is new. The two tests do not require the map on the old labels to be separable.

In Section 3.2 the rank count first constructs two disjoint triples on the **same** hyperplane. The weight uses all column representations of their common sum, independently of that hyperplane. The only use of the common-row bound comes after adding $s-6$ more columns. The class-fibre argument instead groups the rows by their evaluations on a subspace of dimension at most $s$. Its star count again prescribes the columns. Both arguments allow a row set to have many common columns.

