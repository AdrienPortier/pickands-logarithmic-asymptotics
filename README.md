# Exact Logarithmic Asymptotics of Pickands and Piterbarg Constants as $\alpha \uparrow 2$

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/pickands-logarithmic-asymptotics.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

The Pickands constants $\mathcal{H}_\alpha$, $0<\alpha\le2$, give the leading coefficient in the tail of the maximum of a stationary Gaussian process whose correlation behaves like $1-|t|^\alpha$ near the origin. Their exact value is known only at $\alpha=1$ ($\mathcal{H}_1=1$) and $\alpha=2$ ($\mathcal{H}_2=1/\sqrt{\pi}$). The [manuscript](paper/pickands-logarithmic-asymptotics.pdf) determines the exact asymptotic behavior of the continuous, discrete, and finite-horizon Pickands constants and of the Piterbarg constants as $\alpha\uparrow2$. With $\varepsilon=2-\alpha$,

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-asymptotic-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-asymptotic-light.svg">
    <img alt="Logarithmic expansion of the Pickands constant as alpha tends to 2" src="assets/eq-asymptotic-light.svg">
  </picture>
</p>

This repository contains the [LaTeX source](paper/pickands-logarithmic-asymptotics.tex) and the script that draws Figure 1 from published simulated values.

## Results

| Constant | Asymptotic expansion as $\varepsilon=2-\alpha\downarrow0$ | Reference |
| :--- | :--- | :--- |
| Discrete $\mathcal{H}_{2-\varepsilon}^\delta$, uniformly in $\delta\in[0,1]$ ($\delta=0$ is the continuous constant) | $\mathcal{H}_2^\delta+(2\sqrt{\pi})^{-1}\varepsilon\log(1/\max(\delta,\sqrt{\varepsilon}))+O(\varepsilon\sqrt{\log(1/\varepsilon)}\,\log\log(1/\varepsilon))$; at fixed $\delta>0$ the correction is $O_\delta(\varepsilon)$ | Theorem 1.2 |
| Continuous $\mathcal{H}_{2-\varepsilon}$ | the expansion displayed above; infinite left slope at $\alpha=2$, and $\mathcal{H}_\alpha>1/\Gamma(1/\alpha)$ for all $\alpha<2$ close enough to $2$ | Corollary 1.3 |
| Discrete, with a mesh $\delta(\varepsilon)\to0$ | $(\mathcal{H}_{2-\varepsilon}^{\delta}-\mathcal{H}_2^{\delta})/(\varepsilon\log(1/\varepsilon))\to\min(2\theta,1)/(4\sqrt{\pi})$, where $\theta=\lim\log(1/\delta)/\log(1/\varepsilon)$; the limits in $\delta$ and in $\varepsilon$ do not commute | Corollary 1.4 |
| Finite horizon $\mathcal{H}_{2-\varepsilon}(T)$, Piterbarg constants $\mathcal{P}_{2-\varepsilon}^{b,\mathbb{R}}$ and $\mathcal{P}_{2-\varepsilon}^b$ | correction $\kappa\,\varepsilon\log(1/\varepsilon)$ with $\kappa=T/(4\sqrt{\pi})$, $(4\sqrt{b(1+b)})^{-1}$, and $(8\sqrt{b(1+b)})^{-1}$ | Theorem 1.5 |
| Supremum of $e^{\sqrt2B_\alpha(t)-c\lvert t\rvert^\alpha}$ over a fixed interval $[A,B]$, $c\ge1$ | correction $(4\sqrt{\pi})^{-1}\varepsilon\log(1/\varepsilon)\int_A^Be^{-c(c-1)t^2}\,dt$ | Theorem 1.6 |

The proofs combine the Dieker–Yakir expectation representation with a spectral decomposition of fractional Brownian motion into four independent frequency bands.

![Structure of the proofs (Figure 3 of the manuscript)](assets/proof-structure.png)

## Illustration

This figure complements the manuscript. It compares the two-term expansion with published simulated values and is not used in the proofs.

![Known values and the expansion near 2](assets/known-values-near-2.png)

> Figure 1 of the manuscript. Left: exact values at $\alpha=1,2$, simulated values (Dieker–Yakir), and the disproved curve $1/\Gamma(1/\alpha)$. Right: behavior near $\alpha=2$. The two-term curve describes the vertical slope at $\alpha=2$.

## Reproduce the figure

| Script | What it does |
| :--- | :--- |
| [`make_figure.py`](figure/make_figure.py) | Draws Figure 1 from the published simulated values in [`dieker_yakir.csv`](figure/dieker_yakir.csv). |

```sh
cd figure
python -m pip install -r requirements.txt
python make_figure.py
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
