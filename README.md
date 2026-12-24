# Exact Logarithmic Asymptotics of Pickands and Piterbarg Constants as $\alpha \uparrow 2$

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-logarithmic-asymptotics.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

The Pickands constants $\mathcal{H}_\alpha$, $0\lt \alpha\le2$, give the leading coefficient in the tail of the maximum of a stationary Gaussian process whose correlation behaves like $1-|t|^\alpha$ near the origin. Their exact value is known only at $\alpha=1$ ($\mathcal{H}_1=1$) and $\alpha=2$ ($\mathcal{H}_2=1/\sqrt{\pi}$). The [manuscript](paper/pickands-logarithmic-asymptotics.pdf) determines the exact asymptotic behavior of the continuous, discrete, and finite-horizon Pickands constants and of the Piterbarg constants as $\alpha\uparrow2$. With $\varepsilon=2-\alpha$,

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-asymptotic-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-asymptotic-light.svg">
    <img alt="Logarithmic expansion of the Pickands constant as alpha tends to 2" src="assets/eq-asymptotic-light.svg">
  </picture>
</p>

This repository contains the [LaTeX source](paper/pickands-logarithmic-asymptotics.tex) and the scripts that draw the figures from published simulated values.

## Results

| Constant | Asymptotic expansion as <i>ε</i> = 2 − <i>α</i> ↓ 0 | Reference |
| :--- | :--- | :--- |
| Discrete ℋ<sub>2−<i>ε</i></sub><sup><i>δ</i></sup>, uniformly in <i>δ</i> ∈ [0, 1] (<i>δ</i> = 0 is the continuous constant) | ℋ<sub>2</sub><sup><i>δ</i></sup> + <i>ε</i> log(1/max(<i>δ</i>, √<i>ε</i>))/(2√π) + <i>O</i>(<i>ε</i> (log(1/<i>ε</i>))<sup>1/2</sup> log log(1/<i>ε</i>)); at fixed <i>δ</i> > 0 the correction is <i>O</i><sub><i>δ</i></sub>(<i>ε</i>) | Theorem&nbsp;1.2 |
| Continuous ℋ<sub>2−<i>ε</i></sub> | the expansion displayed above; infinite left slope at <i>α</i> = 2, and ℋ<sub><i>α</i></sub> > 1/Γ(1/<i>α</i>) for all <i>α</i> < 2 close enough to 2 | Corollary&nbsp;1.3 |
| Discrete, with a mesh <i>δ</i>(<i>ε</i>) → 0 | (ℋ<sub>2−<i>ε</i></sub><sup><i>δ</i></sup> − ℋ<sub>2</sub><sup><i>δ</i></sup>)/(<i>ε</i> log(1/<i>ε</i>)) → min(2<i>θ</i>, 1)/(4√π), where <i>θ</i> = lim log(1/<i>δ</i>)/log(1/<i>ε</i>); the limits in <i>δ</i> and in <i>ε</i> do not commute | Corollary&nbsp;1.4 |
| Finite horizon ℋ<sub>2−<i>ε</i></sub>(<i>T</i>), Piterbarg constants 𝒫<sub>2−<i>ε</i></sub><sup><i>b</i>,ℝ</sup> and 𝒫<sub>2−<i>ε</i></sub><sup><i>b</i></sup> | correction <i>κ</i> <i>ε</i> log(1/<i>ε</i>) with <i>κ</i> = <i>T</i>/(4√π), 1/(4√(<i>b</i>(1 + <i>b</i>))), and 1/(8√(<i>b</i>(1 + <i>b</i>))) | Theorem&nbsp;1.5 |
| Supremum of exp(√2 <i>B</i><sub><i>α</i></sub>(<i>t</i>) − <i>c</i> &#124;<i>t</i>&#124;<sup><i>α</i></sup>) over a fixed interval [<i>A</i>, <i>B</i>], <i>c</i> ≥ 1 | correction <i>ε</i> log(1/<i>ε</i>)/(4√π) · ∫<sub><i>A</i></sub><sup><i>B</i></sup> e<sup>−<i>c</i>(<i>c</i>−1)<i>t</i><sup>2</sup></sup> d<i>t</i> | Theorem&nbsp;1.6 |

**Vertical tangent at $\alpha=2$ (Corollary 1.3).** The derivative of $\varepsilon\log(1/\varepsilon)$ is $\log(1/\varepsilon)-1$, which tends to infinity. The function $\alpha\mapsto\mathcal{H}_\alpha$ therefore has no finite derivative at $\alpha=2$: its graph reaches the point $(2,1/\sqrt{\pi})$ with a vertical tangent. Whether the left derivative at $\alpha=2$ is finite was an open question. The answer also rules out, near $\alpha=2$, every candidate formula with a finite slope there, such as the former conjecture $1/\Gamma(1/\alpha)$, whose slope at $\alpha=2$ is $-0.277$. The slope grows only like a logarithm: by the two-term formula it reaches $1$ at $2-\alpha\approx3\times10^{-4}$ and $3.8$ at $2-\alpha=10^{-12}$.

![The vertical tangent at alpha = 2](assets/vertical-tangent.png)

> Made for this page. (a) Near $\alpha=2$: the two-term expansion (proved), the same curve plus $0.2\\,(2-\alpha)$ (suggested by the estimates, not proved), the former conjecture $1/\Gamma(1/\alpha)$, and the published estimates of Dieker and Yakir with their bounds. (b) The steepness $-d\mathcal{H}_\alpha/d\alpha$ of the two-term formula against the distance $2-\alpha$, on a logarithmic scale. It is infinite at $\alpha=2$ but grows slowly. The dashed line is the finite slope of $1/\Gamma(1/\alpha)$.

The proofs combine the Dieker–Yakir expectation representation with a spectral decomposition of fractional Brownian motion into four independent frequency bands.

![Structure of the proofs (Figure 3 of the manuscript)](assets/proof-structure.png)

## Illustration

This figure complements the manuscript. It compares the two-term expansion with published simulated values, and it is not used in the proofs.

![Known values and the expansion near 2](assets/known-values-near-2.png)

> Figure 1 of the manuscript. Left: exact values at $\alpha=1$ and $\alpha=2$, simulated values of Dieker and Yakir (2014), and the disproved curve $1/\Gamma(1/\alpha)$. Right: detail near $\alpha=2$ with the two-term expansion.

**What the simulated values are.**

- The points are Monte Carlo estimates published by Dieker and Yakir (2014): 1500 simulated paths for each value of $\alpha$, on a grid of mesh $2^{-18}$ over $[-128,128]$, about three days of computation per value. They estimate a constant on a grid and on a finite horizon, not $\mathcal{H}_\alpha$ itself.
- The bars are neither confidence intervals nor certified enclosures. They are the authors' deterministic bounds on the errors of discretization and truncation, evaluated at the Monte Carlo estimate. The authors state that these bounds rest on Monte Carlo experiments, so nothing guarantees that the exact value lies inside. They give no bars below $\alpha=1$. At $\alpha=1$, where the exact value $1$ is known, it lies inside the bar.
- These are all the published values between $\alpha=1.85$ and $\alpha=2$: Dieker and Yakir used a step of $0.05$, plus the index $1.998$. The manuscript runs no simulation. Near $\alpha=2$, a simulation of the continuous constant needs a mesh much finer than $\sqrt{2-\alpha}$ (Theorem 1.2): on a coarser grid it estimates the discrete constant, whose correction is smaller (Example 1.1).

**How far the expansion can be trusted.** The expansion is a statement about the limit $\alpha\to2$. Its remainder is smaller than the main term only by the factor $\log\log(1/\varepsilon)/\sqrt{\log(1/\varepsilon)}$, which tends to zero slowly. Against the published values:

| *α* | Two-term formula | Dieker–Yakir estimate | Their bounds | Estimate minus formula |
| :---: | ---: | ---: | :---: | ---: |
| 1.998 | 0.56594 | 0.56635 | [0.56539, 0.56921] | 0.00040 (0.07 %) |
| 1.95 | 0.58532 | 0.59442 | [0.59318, 0.59814] | 0.00910 (1.5 %) |
| 1.90 | 0.59667 | 0.61762 | [0.61608, 0.62227] | 0.02096 (3.4 %) |
| 1.85 | 0.60433 | 0.63843 | [0.63658, 0.64404] | 0.03411 (5.3 %) |

The formula falls inside the bounds only at $\alpha=1.998$. From $\alpha=1.95$ down, the estimates exceed it by $0.18$ to $0.23$ times $2-\alpha$, as a third term of order $2-\alpha$ would. That term is not proved, and its coefficient is not known. Proven bounds that hold for every $\alpha$, with certified numerical values, are in the companion repository [pickands-explicit-bounds](https://github.com/AdrienPortier/pickands-explicit-bounds).

## Reproduce the figure

| Script | What it does |
| :--- | :--- |
| [`make_figure.py`](figure/make_figure.py) | Draws Figure 1 from the published simulated values in [`dieker_yakir.csv`](figure/dieker_yakir.csv). |
| [`concept_figure.py`](figure/concept_figure.py) | Draws the figure of the vertical tangent on this page from the same values. |

```sh
cd figure
python -m pip install -r requirements.txt
python make_figure.py
python concept_figure.py
```

The proofs use no numerical computation.

## Build the manuscript

```sh
cd paper
latexmk -pdf pickands-logarithmic-asymptotics.tex
```

## Citation

```bibtex
@misc{portier2026pickandslog,
  title  = {Exact Logarithmic Asymptotics of {P}ickands and {P}iterbarg Constants as $\alpha \uparrow 2$},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
