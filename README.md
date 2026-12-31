# Paired Reentrant Resonance Turns in the 1D Massive Dirac Mass-Dip and Electrostatic Heterojunction

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822308.svg)](https://doi.org/10.5281/zenodo.25822308)

Analytic singular-pencil reduction, rational Hardy-Riccati bracketing, half-line Volterra determinant passage, and Lean 4 formalization package for the one-dimensional massive Dirac Hamiltonian $H(d, v) = -i\sigma_2 \partial_x + (1 - d\,\mathrm{sech}^2 x)\sigma_3 - v\,\mathrm{sech}^2 x\,I_2$ on $L^2(\mathbb{R}; \mathbb{C}^2)$ ($d \ge 0$, $v \ge 0$).

## Main results

- **Singular Dirichlet pencils and unique threshold curves (Theorem 1.1):** Under $t = \tanh x \in (-1, 1)$ and $W(t) = (1 - t^2)^{-1}$, bounded threshold resonances at $E = +1$ ($v + d > 0$, $P = -1$ birth) and $E = -1$ ($v > d$, $P = +1$ supercritical diving) correspond bijectively to zero eigenvalues of $B(d, v) = -\partial_t^2 - 2(v + d)W + d^2 - v^2$ and $D(d, v) = -\partial_t^2 + 2(v - d)W + d^2 - v^2$ on $H_0^1(-1, 1)$, yielding unique continuous positive curves $v_{\mathrm{birth}}(d) > 0$ and $v_{\mathrm{dive}}(d) > d$ (with $v_{\mathrm{birth}}(1/2) = 1/2$ on the soluble line $v = d$, and constant upper spinor $(1, 0)^T$ at $d = v = 0$).
- **Unconditional paired reentrant resonance turns (Theorem 1.2):** Combining the Hardy identity $T(f) \ge \int_{-1}^1 W^2 |f|^2\,dt \ge A(f)^2$, the normalized trial vector $f_1(t) = \sqrt{15/16}(1 - t^2)$ ($T(f_1) = 5/2$, $A(f_1) = 5/4$), and the large-$d$ Riccati lower bound ($g = 2tW - bt$, $2b = v + d - 1$) yields exact rational witnesses at $v = 2/5$ ($\lambda_1(B(0, 2/5)) \ge 1/25$, $\lambda_1(B(1, 2/5)) \le -4/25$, $\lambda_1(B(8, 2/5)) \ge 633/20$) and $v = 20/7$ ($\lambda_1(D(0, 20/7)) \ge 7801/490000$, $\lambda_1(D(1, 20/7)) \le -1/49$, $v_{\mathrm{dive}}(3) > 3$), proving both $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$ attain interior minima away from $v = d$ and cross $2/5$ and $20/7$ at least twice.
- **Half-line Volterra spectral passage (Theorem 1.3):** Differentiating the rescaled half-line Jost solution in $\kappa$ and $v$ on an open neighborhood of $\kappa = 0$ along $E = \pm\sqrt{1 - \kappa^2}$ yields $\det(\psi, \partial_\kappa \psi)|_{x=0, \kappa=0} = \mp 1/2$ and $\det(\psi, \partial_v \psi)|_{x=0, \kappa=0} = \int_0^\infty \mathrm{sech}^2 x \|\psi(x; 0, v_{\mathrm{th}})\|^2\,dx > 0$, proving strictly positive slope $d\kappa/dv > 0$ at $E = +1$ (birth into the gap) and strictly negative slope $d\kappa/dv < 0$ at $E = -1$ (diving out of the gap).

## Contents

- `dirac-mass-dip-reentrant-resonance-turns.pdf` and `paper.md`: the research paper.
- `intro/`: companion plain-language introduction (`intro/intro.md`, `intro/intro.pdf`, and `intro/figures/make_intro_figure.py`).
- `figures/`: manuscript figures and `figures/make_figures.py`.
- `lean/`: Lean 4 formalization (`lean/DiracMassDip/Core.lean`, `lean/Challenge.lean`, `lean/AxiomsCheck.lean`, `lean/lakefile.lean`, `lean/lake-manifest.json`, `lean/lean-toolchain`).
- `code/`: pure-Python verification scripts (`code/verify_analytic.py`, `code/verify_spectral_sweep.py`, `code/boundary_scan.py`).
- `results/`: verification outputs (`results/verify_analytic.txt`, `results/verify_spectral_sweep.txt`, `results/boundary_scan.txt`, `results/lean_build.txt`).
- `PROVENANCE.md` and `Makefile`.

## Verification

With Python 3 (`numpy`, `sympy`, `mpmath`, `matplotlib`) and Lean 4 (`v4.36.0`):

```bash
python3 -I code/verify_analytic.py
python3 -I code/verify_spectral_sweep.py
python3 -I code/boundary_scan.py
(cd lean && lake exe cache get && lake build && lake env lean AxiomsCheck.lean && lake env leanchecker DiracMassDip.Core)
```

## Licenses

The manuscripts and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code and Lean files are under the MIT license (`LICENSE`).
