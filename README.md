# Exact Logarithmic Asymptotics of Pickands and Piterbarg Constants as $\alpha \uparrow 2$

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-logarithmic-asymptotics.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2612.09830v1-0d7a72.svg)](https://hexagonmath.org/2612.09830v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25869436.svg)](https://doi.org/10.5281/zenodo.25869436)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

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

| Constant | Expansion as $`\varepsilon=2-\alpha\downarrow0`$ | Result |
| :--- | :--- | :--- |
| $`\mathcal{H}_\alpha^\delta`$, $`\delta\ge\sqrt\varepsilon`$ | $`J_\alpha(\delta)+O(\varepsilon e^{-\delta^\alpha/(16\varepsilon)})`$ <sup>a</sup> | Theorem&nbsp;1.4 |
| $`\mathcal{H}_\alpha^\delta`$, uniformly in $`0\le\delta\le1`$ | $`\mathcal{H}_2^\delta+\dfrac{\varepsilon}{2\sqrt\pi}\log\dfrac{1}{\max(\delta,\sqrt\varepsilon)}+O(\varepsilon)`$ <sup>b</sup> | Corollary&nbsp;1.5 |
| $`\mathcal{H}_\alpha^\delta`$, fixed $`\delta\gt0`$ | $`\mathcal{H}_2^\delta+\dfrac{e^{-\delta^2/4}}{2\sqrt\pi}\,\varepsilon\log\dfrac1\delta+O_\delta(\varepsilon^2)`$ | Corollary&nbsp;1.5 |
| $`\kappa(\theta)`$, $`\theta\ge1`$ | $`-\dfrac{\theta^2}{12}-\dfrac12\log\theta+O(e^{-\theta^2/16})`$ <sup>c</sup> | Corollary&nbsp;1.6 |
| $`\mathcal{H}_\alpha`$ | $`\dfrac{1}{\sqrt\pi}+\dfrac{\varepsilon}{4\sqrt\pi}\log\dfrac1\varepsilon+O(\varepsilon)`$ <sup>d</sup> | Corollary&nbsp;1.7 |
| $`\mathcal{H}_\alpha^\delta`$, mesh $`\delta(\varepsilon)\to0`$ | $`\mathcal{H}_2^\delta+\left(\dfrac{\min(2p,1)}{4\sqrt\pi}+o(1)\right)\varepsilon\log\dfrac1\varepsilon`$ <sup>e</sup> | Corollary&nbsp;1.8 |
| $`\mathcal{H}_\alpha(T)`$ | logarithmic term $`\dfrac{T}{4\sqrt\pi}\,\varepsilon\log\dfrac1\varepsilon`$ | Theorem&nbsp;1.2(ii) |
| $`\mathcal{P}_\alpha^{b,\mathbb{R}}`$ and $`\mathcal{P}_\alpha^b`$ | logarithmic terms $`\dfrac{1}{4\sqrt{b(1+b)}}\,\varepsilon\log\dfrac1\varepsilon`$ and half of it | Theorem&nbsp;1.2(iii) |
| $`G_\alpha(A,B)`$, $`c\ge1`$ <sup>f</sup> | logarithmic term $`\dfrac{\varepsilon\log(1/\varepsilon)}{4\sqrt\pi}\int_A^B e^{-c(c-1)t^2}\,dt`$ | Theorem&nbsp;1.2(iv) |
| $`M_\alpha(c)`$, $`c\gt0`$ <sup>f</sup> | logarithmic term $`\dfrac{1}{4c}\,\varepsilon\log\dfrac1\varepsilon`$ | Theorem&nbsp;1.2(v) |
| $`\mathcal{H}_\alpha-1/\Gamma(1/\alpha)`$ | $`\dfrac{\varepsilon}{\sqrt\pi}\left(\dfrac14\log\dfrac1\varepsilon+\kappa-\dfrac{\gamma_{\mathrm{E}}+2\log2}{4}\right)+o(\varepsilon)`$ | Corollary&nbsp;1.3 |

For the rows of Theorem 1.2, the paper gives the full expansion up to $`o(\varepsilon)`$; the table shows its logarithmic term.

- <sup>a</sup> Here $`J_\alpha(\delta)=\dfrac{1}{\delta}\left(2\Phi\left(\dfrac{\delta^{\alpha/2}}{\sqrt2}\right)-1\right)`$. The bound $`\mathcal{H}_\alpha^\delta\le J_\alpha(\delta)`$ holds for all $`\alpha\le2`$ and $`\delta\gt0`$.
- <sup>b</sup> The case $`\delta=0`$ is the continuous constant.
- <sup>c</sup> Without the error term, this is an upper bound for all $`\theta\gt0`$.
- <sup>d</sup> The left slope at $`\alpha=2`$ is infinite, and $`\mathcal{H}_\alpha\gt1/\Gamma(1/\alpha)`$ for $`\alpha\lt2`$ close to $`2`$.
- <sup>e</sup> Here $`p=\lim\dfrac{\log(1/\delta)}{\log(1/\varepsilon)}`$. The limits in $`\delta`$ and $`\varepsilon`$ do not commute.
- <sup>f</sup> Here $`G_\alpha(A,B)=\mathrm{E}\left[\sup_{A\le t\le B}e^{\sqrt2B_\alpha(t)-c\lvert t\rvert^\alpha}\right]`$ and $`M_\alpha(c)=\mathrm{E}\left[\sup_{t\in\mathbb{R}}(\sqrt2B_\alpha(t)-c\lvert t\rvert^\alpha)\right]`$.

In these expansions, the only constant that is not explicit is $`\kappa`$, or $`\kappa(\theta)`$ on the grid of mesh $`\delta=\theta\sqrt\varepsilon`$ (Theorem&nbsp;1.2).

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
| 1.998 | 0.56594 (−0.07 %) | 0.56627 (−0.01 %) | 0.56635 | [0.56539,&nbsp;0.56921] |
| 1.95 | 0.58532 (−1.5 %) | 0.59353 (−0.2 %) | 0.59442 | [0.59318,&nbsp;0.59814] |
| 1.90 | 0.59667 (−3.4 %) | 0.61308 (−0.7 %) | 0.61762 | [0.61608,&nbsp;0.62227] |
| 1.85 | 0.60433 (−5.3 %) | 0.62895 (−1.5 %) | 0.63843 | [0.63658,&nbsp;0.64404] |

In parentheses: relative difference from the estimate. The existence of the third term is proved; its coefficient $`\kappa/\sqrt\pi\approx0.164`$ is known only by simulation.

## Reproduce the results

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

## Build the paper

```sh
cd paper
latexmk -pdf pickands-logarithmic-asymptotics.tex
```

## Use of AI

This paper was written with extensive help from Claude Opus (Anthropic), an AI tool. It assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood all parts of the paper. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2026pickandslog,
  title  = {Exact Logarithmic Asymptotics of {P}ickands and {P}iterbarg Constants as $\alpha \uparrow 2$},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint, Hexagon 2612.09830v1},
  doi    = {10.5281/zenodo.25869436},
  url    = {https://hexagonmath.org/2612.09830v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
