# Exact Logarithmic Asymptotics of Pickands and Piterbarg Constants as $\alpha \uparrow 2$

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-logarithmic-asymptotics.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

The Pickands constants $`\mathcal{H}_\alpha`$, $`0\lt \alpha\le2`$, give the exact leading coefficient in the high-level excursion tail $`\mathrm{P}(\sup_{t\in[0,T]} G(t)\gt u) \sim \mathcal{H}_\alpha T u^{2/\alpha}\bar\Phi(u)`$ of a stationary Gaussian process whose correlation behaves like $`1-|t|^\alpha`$ near the origin, and the Piterbarg constants $`\mathcal{P}_\alpha^{b,\mathbb{R}},\mathcal{P}_\alpha^b`$ govern the analogous tails for non-stationary Gaussian processes with a unique variance maximum. Their exact value is known only at $`\alpha=1`$ ($`\mathcal{H}_1=1`$) and $`\alpha=2`$ ($`\mathcal{H}_2=1/\sqrt{\pi}`$). The [manuscript](paper/pickands-logarithmic-asymptotics.pdf) determines the exact asymptotic behavior of the continuous, discrete, and finite-horizon Pickands constants and of the Piterbarg constants as $`\alpha\uparrow2`$, and gives a closed formula for the discrete constants when the mesh $`\delta`$ is at least $`\sqrt{2-\alpha}`$. It shows that a grid must satisfy $`\delta\ll\sqrt{2-\alpha}`$ to approximate the continuous constant to this order. With $`\varepsilon=2-\alpha`$,

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-asymptotic-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-asymptotic-light.svg">
    <img alt="Expansion of the Pickands constant as alpha tends to 2, up to the term of order epsilon" src="assets/eq-asymptotic-light.svg">
  </picture>
</p>

Here $`\kappa`$ is the renormalized expected maximum of a logarithmically correlated Gaussian perturbation of a parabola. Its simulated value is $`0.291\pm0.002`$. This repository contains the [LaTeX source](paper/pickands-logarithmic-asymptotics.tex), the scripts that draw the figures from published simulated values, and the programs that simulate $`\kappa`$.

## Results

| Constant | Asymptotic expansion as <i>ε</i> = 2 − <i>α</i> ↓ 0 | Reference |
| :--- | :--- | :--- |
| Discrete ℋ<sub><i>α</i></sub><sup><i>δ</i></sup>, <i>δ</i> ≥ √<i>ε</i> | closed formula <i>J</i><sub><i>α</i></sub>(<i>δ</i>) = (2Φ(<i>δ</i><sup><i>α</i>/2</sup>/√2) − 1)/<i>δ</i>, with 0 ≤ <i>J</i><sub><i>α</i></sub>(<i>δ</i>) − ℋ<sub><i>α</i></sub><sup><i>δ</i></sup> ≤ <i>K</i> <i>ε</i> exp(−<i>δ</i><sup><i>α</i></sup>/(16<i>ε</i>)); the upper bound ℋ<sub><i>α</i></sub><sup><i>δ</i></sup> ≤ <i>J</i><sub><i>α</i></sub>(<i>δ</i>) holds for all <i>α</i> ∈ ]0, 2] and <i>δ</i> > 0 | Theorem&nbsp;1.4 |
| Discrete ℋ<sub>2−<i>ε</i></sub><sup><i>δ</i></sup>, uniformly in <i>δ</i> ∈ [0, 1] (<i>δ</i> = 0 is the continuous constant) | ℋ<sub>2</sub><sup><i>δ</i></sup> + <i>ε</i> log(1/max(<i>δ</i>, √<i>ε</i>))/(2√π) + <i>O</i>(<i>ε</i>); at fixed <i>δ</i> > 0, ℋ<sub>2</sub><sup><i>δ</i></sup> + <i>ε</i> e<sup>−<i>δ</i>²/4</sup> log(1/<i>δ</i>)/(2√π) + <i>O</i><sub><i>δ</i></sub>(<i>ε</i>²) | Corollary&nbsp;1.5 |
| Grid constant <i>κ</i>(<i>θ</i>) | <i>κ</i>(<i>θ</i>) ≤ −<i>θ</i>²/12 − (log <i>θ</i>)/2 for all <i>θ</i> > 0, with equality up to <i>O</i>(e<sup>−<i>θ</i>²/16</sup>) for <i>θ</i> ≥ 1 | Corollary&nbsp;1.6 |
| Continuous ℋ<sub>2−<i>ε</i></sub> | the first two terms displayed above; infinite left slope at <i>α</i> = 2, and ℋ<sub><i>α</i></sub> > 1/Γ(1/<i>α</i>) for all <i>α</i> < 2 close enough to 2 | Corollary&nbsp;1.7 |
| Discrete, with a mesh <i>δ</i>(<i>ε</i>) → 0 | (ℋ<sub>2−<i>ε</i></sub><sup><i>δ</i></sup> − ℋ<sub>2</sub><sup><i>δ</i></sup>)/(<i>ε</i> log(1/<i>ε</i>)) → min(2<i>p</i>, 1)/(4√π), where <i>p</i> = lim log(1/<i>δ</i>)/log(1/<i>ε</i>); the limits in <i>δ</i> and in <i>ε</i> do not commute | Corollary&nbsp;1.8 |
| Finite horizon ℋ<sub>2−<i>ε</i></sub>(<i>T</i>), Piterbarg constants 𝒫<sub>2−<i>ε</i></sub><sup><i>b</i>,ℝ</sup> and 𝒫<sub>2−<i>ε</i></sub><sup><i>b</i></sup> | expansion up to <i>o</i>(<i>ε</i>), with leading logarithmic terms <i>T</i>/(4√π), 1/(4√(<i>b</i>(1 + <i>b</i>))), and 1/(8√(<i>b</i>(1 + <i>b</i>))) times <i>ε</i> log(1/<i>ε</i>) | Theorem&nbsp;1.2(ii)–(iii) |
| Supremum of exp(√2 <i>B</i><sub><i>α</i></sub>(<i>t</i>) − <i>c</i> &#124;<i>t</i>&#124;<sup><i>α</i></sup>) over [<i>A</i>, <i>B</i>], <i>c</i> ≥ 1, and expected supremum over ℝ | expansion up to <i>o</i>(<i>ε</i>), with leading logarithmic term <i>ε</i> log(1/<i>ε</i>)/(4√π) · ∫<sub><i>A</i></sub><sup><i>B</i></sup> e<sup>−<i>c</i>(<i>c</i>−1)<i>t</i><sup>2</sup></sup> d<i>t</i> | Theorem&nbsp;1.2(iv)–(v) |
| All the constants above, including the discrete ones with the mesh <i>δ</i> = <i>θ</i>√<i>ε</i> | unified expansion up to <i>o</i>(<i>ε</i>); the only constant that is not explicit is <i>κ</i>, or <i>κ</i>(<i>θ</i>) on the grid | Theorem&nbsp;1.2 |
| ℋ<sub><i>α</i></sub> − 1/Γ(1/<i>α</i>) | <i>ε</i>/√π · (log(1/<i>ε</i>)/4 + <i>κ</i> − (<i>γ</i><sub>E</sub> + 2 log 2)/4) + <i>o</i>(<i>ε</i>) | Corollary&nbsp;1.3 |

**Vertical tangent at $`\alpha=2`$ (Corollary 1.7).** The derivative of $`\varepsilon\log(1/\varepsilon)`$ is $`\log(1/\varepsilon)-1`$, which tends to infinity. The function $`\alpha\mapsto\mathcal{H}_\alpha`$ therefore has no finite derivative at $`\alpha=2`$: its graph reaches the point $`(2,1/\sqrt{\pi})`$ with a vertical tangent. Whether the left derivative at $`\alpha=2`$ is finite was an open question. The answer also rules out, near $`\alpha=2`$, every candidate formula with a finite slope there, such as the former conjecture $`1/\Gamma(1/\alpha)`$, whose slope at $`\alpha=2`$ is $`-0.277`$. The slope grows only like a logarithm: by the two-term formula it reaches $`1`$ at $`2-\alpha\approx3\times10^{-4}`$ and $`3.8`$ at $`2-\alpha=10^{-12}`$.

![The vertical tangent at alpha = 2](assets/vertical-tangent.png)

> Made for this page. (a) Near $`\alpha=2`$: the two-term expansion (proved), the same curve with the term of order $`2-\alpha`$ (proved, drawn with the simulated value $`\kappa=0.291`$), the former conjecture $`1/\Gamma(1/\alpha)`$, and the published estimates of Dieker and Yakir with their bounds. (b) The steepness $`-d\mathcal{H}_\alpha/d\alpha`$ of the two-term formula against the distance $`2-\alpha`$, on a logarithmic scale. It is infinite at $`\alpha=2`$ but grows slowly. The dashed line is the finite slope of $`1/\Gamma(1/\alpha)`$.

The proofs of the expansions combine the Dieker–Yakir expectation representation with a splitting of fractional Brownian motion into two independent frequency bands, with a cutoff that does not depend on $`\varepsilon`$. The formula on the grid comes from a telescoping identity and an estimate of the record increments.

![Structure of the proofs](assets/proof-structure.png)

## Figures

The simulated values in these figures are not used in the proofs.

![Known values and the expansion near 2](assets/known-values-near-2.png)

> Figure 1 of the manuscript. (a) Simulated values of Dieker and Yakir (2014) near $`\alpha=2`$, the exact value at $`\alpha=2`$, the expansion with the simulated value $`\kappa=0.291`$, its logarithmic part alone, and the former conjecture $`1/\Gamma(1/\alpha)`$. (b) The same quantities after subtraction of $`1/\sqrt\pi`$ and division by $`\varepsilon/\sqrt\pi`$, as functions of $`\log(1/\varepsilon)`$. The expansion becomes a line of slope $`1/4`$, while the former conjecture tends to a constant.

![The lattice formula and the grid constant](assets/lattice-constants.png)

> Figure 2 of the manuscript. (a) The function $`J_\alpha`$ of Theorem 1.4 for $`\alpha=1.9`$ (solid), $`1.95`$ (dashed), and $`1.99`$ (dash-dotted) on $`\delta\ge\sqrt\varepsilon`$, where the theorem applies. Vertical ticks mark $`\delta=\sqrt\varepsilon`$, and the dotted continuation is only an upper bound. Markers: simulated values of $`\mathcal{H}_\alpha^\delta`$. (b) The upper bound $`-\theta^2/12-\frac12\log\theta`$ of Corollary 1.6, which is also the asymptotic form of $`\kappa(\theta)`$ for large $`\theta`$, and simulated values of $`\kappa(\theta)`$. The value at $`\theta=0`$ is $`\kappa`$, the constant of the continuous case.

![Uniform grid regimes and joint limit](assets/mesh-regimes.png)

> Additional illustration, not in the manuscript. (a) The regimes of Corollary 1.5 in the $`(\varepsilon,\delta)`$ plane, on logarithmic scales, separated by the critical mesh $`\delta=\sqrt\varepsilon`$, with a grid of mesh $`1/4`$ and the grid of Dieker and Yakir (mesh $`2^{-18}`$). (b) The joint limit of Corollary 1.8: the limits $`\delta\downarrow0`$ and $`\varepsilon\downarrow0`$ do not commute at scale $`\varepsilon\log(1/\varepsilon)`$.

**What the simulated values are.**

- The points are Monte Carlo estimates published by Dieker and Yakir (2014): 1500 simulated paths for each value of $`\alpha`$, on a grid of mesh $`2^{-18}`$ over $`[-128,128]`$, about three days of computation per value. They estimate a constant on a grid and on a finite horizon, not $`\mathcal{H}_\alpha`$ itself.
- The bars are neither confidence intervals nor certified enclosures. They are the authors' deterministic bounds on the errors of discretization and truncation, evaluated at the Monte Carlo estimate. The authors state that these bounds rest on Monte Carlo experiments, so nothing guarantees that the exact value lies inside. They give no bars below $`\alpha=1`$. At $`\alpha=1`$, where the exact value $`1`$ is known, it lies inside the bar.
- These are all the published values between $`\alpha=1.85`$ and $`\alpha=2`$: Dieker and Yakir used a step of $`0.05`$, plus the index $`1.998`$. Near $`\alpha=2`$, a simulation of the continuous constant needs a mesh much finer than $`\sqrt{2-\alpha}`$ (Corollary 1.5): on a coarser grid it estimates the discrete constant, whose correction is smaller: with the mesh $`1/4`$, the grid keeps only about $`60\%`$ of the increase at $`\alpha=1.95`$ (simulated value).

**How far the expansion can be trusted.** The expansion is a statement about the limit $`\alpha\to2`$. The term of order $`\varepsilon`$ is smaller than the logarithmic term only by the factor $`4\kappa/\log(1/\varepsilon)`$, which tends to zero slowly, so it matters for every value of $`\alpha`$ that has been simulated. Against the published values:

| *α* | Up to the logarithmic term | Up to the order *ε*, with *κ* = 0.291 | Dieker–Yakir estimate | Their bounds |
| :---: | ---: | ---: | ---: | :---: |
| 1.998 | 0.56594 (−0.07 %) | 0.56627 (−0.01 %) | 0.56635 | [0.56539, 0.56921] |
| 1.95 | 0.58532 (−1.5 %) | 0.59353 (−0.2 %) | 0.59442 | [0.59318, 0.59814] |
| 1.90 | 0.59667 (−3.4 %) | 0.61308 (−0.7 %) | 0.61762 | [0.61608, 0.62227] |
| 1.85 | 0.60433 (−5.3 %) | 0.62895 (−1.5 %) | 0.63843 | [0.63658, 0.64404] |

In parentheses: relative difference from the estimate. The existence of the third term is proved; its coefficient $`\kappa/\sqrt\pi\approx0.164`$ is known only by simulation.

## Reproduce the figures and the simulations

| Script | What it does |
| :--- | :--- |
| [`make_figure.py`](figure/make_figure.py) | Draws Figure 1 from the published simulated values in [`dieker_yakir.csv`](figure/dieker_yakir.csv). |
| [`lattice_figure.py`](figure/lattice_figure.py) | Draws Figure 2 from [`lattice_constants.csv`](simulation/lattice_constants.csv). |
| [`mesh_regimes.py`](figure/mesh_regimes.py) | Draws the figure of the grid regimes on this page (needs LaTeX). |
| [`concept_figure.py`](figure/concept_figure.py) | Draws the figure of the vertical tangent on this page from the same values. |
| [`kappa.py`](simulation/kappa.py) | Simulates <i>κ</i> and the grid function <i>κ</i>(<i>θ</i>). |
| [`kappa_pickands.py`](simulation/kappa_pickands.py) | Covariance functions used by the previous program. |
| [`grids.py`](simulation/grids.py) | Simulates the constants on a grid of mesh 1/4 and <i>κ</i>(<i>θ</i>) for large <i>θ</i>. |
| [`lattice_constants.py`](simulation/lattice_constants.py) | Simulates the discrete constants of Figure 2(a). |
| [`direct_simulation.py`](simulation/direct_simulation.py) | Simulates the supremum with a fractional Brownian motion and compares it with the expansion. |

```sh
cd figure
python -m pip install -r requirements.txt
python make_figure.py
python lattice_figure.py
python mesh_regimes.py
python concept_figure.py
cd ../simulation
python kappa.py
python direct_simulation.py
python lattice_constants.py
python grids.py H 1
python grids.py kappa 1
```

The simulations take several minutes. The proofs use no numerical computation.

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
