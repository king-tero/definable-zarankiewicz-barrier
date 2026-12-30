# An exponential threshold for definable Zarankiewicz graphs

Bernardo Quintero · Third version, December 2026

[Read the article](barrier.pdf) · [LaTeX source](barrier.tex) · [Sources and proof dependencies](SOURCES.md) · [Finite checks](checks/) · [Citation](CITATION.cff)

Can a polynomial construction keep every common neighbourhood of $s$ prescribed vertices small by putting most of its geometric solutions outside the ground field? We prove that at the Kővári–Sós–Turán density some $s$ vertices must have exponentially many rational common neighbours. This holds for all fixed first-order formulas over finite fields.

## The model and the bounds

Each part has at most $Cq^s$ vertices. Both vertex sets and adjacency are given by fixed formulas in the language of rings. Coefficients can vary with the field. First fix $s$ and the formulas, then let $q$ tend to infinity.

Write $\tau(s)$ for the least $t\ge s$ for which such a family can have $\Omega(q^{2s-1})$ edges along an unbounded sequence while avoiding $s$ distinct columns with $t$ distinct common rows. Write $\tau_p(s)$ for the same minimum in characteristic $p$. For every sufficiently large $s$ and every prime $p$,

$$
2^{\lceil s/48\rceil}-1 \le \tau(s) \le \tau_p(s) \le \lfloor2^{s+40\sqrt{s}}\rfloor+1.
$$

Theorem 1.2 gives a packing of prescribed rectangles for $s\ge7$ and $s\le t\le \max(2s-4,2^{\lceil s/48\rceil}-2)$. It allows an arbitrary choice of columns and the removal of a sufficiently small fraction of the ambient row scale. The hypothesis on the number of edges refers to the chosen sets. For the entire definable graph, Corollary 1.3 gives the sharp exponent $2-2/s$ at $n=q^s$. The sharp exponent for this model does not settle the unrestricted Zarankiewicz problem.

In the range $s\ge7$, the exponential term first exceeds the linear term at $s=433$. It first exceeds $\lfloor s/2\rfloor(s-2)$, a comparison from the problem with both orientations forbidden, at $s=865$. These are first crossings. The thresholds are step functions.

## Changes in this version

The theorems and constants are unchanged. The previous comparison for point sets of unrelated sizes was too broad. Section 1 now proves directly the balanced estimate used for context. Section 3 orders the two divisor quotients explicitly, proves the rank estimates for the prescribed orientation and explains how to count with two disjoint triples. See [details of the correction](SOURCES.md#a-size-restriction-in-the-comparison), [version 2](https://doi.org/10.5281/zenodo.25789051) and [version 1](https://doi.org/10.5281/zenodo.25771389).

## Where to start

- Sections 1–2 give the graph problem and its reduction to one geometric degree.
- Section 3 explains how to use only the prescribed common-neighbour bound. Section 4 compares local intersection lengths with the generic degree.
- Theorem 5.1 is an independent result about the degree and span of subvarieties through a general point of a projective variety with many rational points. Example 5.3 illustrates the role of a linear relation that is no longer a graph after specialization.
- Sections 6–7 prove the degree estimate in the two possible ranges for the dimension of the normal image.
- Section 8 returns to rational points and the chosen columns. Section 9 constructs the upper examples, including the modifications in characteristics two and three. Section 10 discusses the exponential rate and the missing cases.

## Reproduction

Run the following commands at the repository root with Python 3.10 or later and GNU coreutils.

```sh
sha256sum --strict --check SHA256SUMS
python3 -IB verify.py
```

Each script runs in isolated mode with and without Python optimization. Its output must reproduce the corresponding text file exactly.

- `limits.py` computes the six Laurent minors in Example 5.3 before specializing, and detects an incorrect finite graph.
- `weights.py` counts distinct roots over algebraic closures in a test of the substitutions of degrees six, four and three. It also tests the unmodified maps.
- `budgets.py` checks the crossing values, degree comparisons over a finite range and the two construction widths at specified dimensions using integer arithmetic.
- `steiner.py` verifies the Steiner design by its five-point condition. It then checks the six-point closure argument in Section 3.3 on all 113,344 independent six-sets of this example, with a fixed ordering of the anchors.
- `cones.py` computes the quadratic ranks for a conjugate pair of planes and for a three-space with a complementary axis. It counts all binary quadratic forms on four variables that vanish in each example.

These checks illustrate the mathematics. None substitutes for a proof of the asymptotic estimates, monodromy assertions or geometric lemmas. The article is not a formal proof.

To build the article with pdfLaTeX, install the LaTeX base and recommended packages and Latin Modern, then run

```sh
mkdir -p build
for pass in 1 2 3; do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=build barrier.tex
done
```

The manifest covers the distributed PDF. PDF bytes can vary with the TeX installation and build environment. The article includes its bibliography and disclosure of AI assistance.

[Apache License 2.0](LICENSE)
