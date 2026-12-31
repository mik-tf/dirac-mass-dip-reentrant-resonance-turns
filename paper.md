---
title: "Paired Reentrant Resonance Turns in the 1D Massive Dirac Mass-Dip and Electrostatic Heterojunction"
author: "Michaël Perreault"
description: "Singular Dirichlet pencils B(d, v) and D(d, v), exact Hardy-Riccati rational witnesses, and half-line Volterra determinant slopes prove that both the birth threshold v_birth(d) and supercritical diving threshold v_dive(d) turn through interior minima away from v = d for the 1D massive Dirac mass-dip heterojunction, with Lean 4 kernel certificates."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Dirac mass-dip reentrant resonance turns"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We study threshold resonances and bound-state emergence and diving for the one-dimensional massive Dirac Hamiltonian $H(d, v) = -i\sigma_2 \partial_x + (1 - d\,\mathrm{sech}^2 x)\sigma_3 - v\,\mathrm{sech}^2 x\,I_2$ on $L^2(\mathbb{R}; \mathbb{C}^2)$ with independent mass-dip depth $d \ge 0$ and electrostatic well depth $v \ge 0$. Spatial-spinor parity $P = \sigma_3 R_x$ commutes with $H(d, v)$, and the compactification $t = \tanh x \in (-1, 1)$, $W(t) = (1 - t^2)^{-1}$ establishes a bijection between bounded threshold resonances at $E = +1$ ($v + d > 0$, $P = -1$ birth) and $E = -1$ ($v > d$, $P = +1$ supercritical diving) and zero eigenvalues of the singular Dirichlet pencils $B(d, v) = -\partial_t^2 - 2(v + d)W + d^2 - v^2$ and $D(d, v) = -\partial_t^2 + 2(v - d)W + d^2 - v^2$ on $H_0^1(-1, 1)$. Fixed-$v$ quadratic-form comparison proves initial decrease on $[0, 1]$, and exact rational ground-level witnesses at $v = 2/5$ ($\lambda_1(B(0, 2/5)) \ge 1/25$, $\lambda_1(B(1, 2/5)) \le -4/25$, $\lambda_1(B(8, 2/5)) \ge 633/20$) and $v = 20/7$ ($\lambda_1(D(0, 20/7)) > 7801/490000$, $\lambda_1(D(1, 20/7)) \le -1/49$, $v_{\mathrm{dive}}(3) > 3$) prove unconditionally that both $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$ attain interior minima away from $v = d$ and cross $2/5$ and $20/7$ at least twice. Differentiating the rescaled half-line Volterra solution on $|\kappa| < 1/2$ along $E = \pm\sqrt{1 - \kappa^2}$ proves $d\kappa/dv > 0$ at $E = +1$ and $d\kappa/dv < 0$ at $E = -1$. Core algebraic, rational, monotonicity, slope-algebra, and intermediate-value steps are checked in Lean 4.

**Keywords.** Dirac operator, Pöschl-Teller potential, supercritical diving, threshold resonance, reentrant bound states, Hardy inequality, Volterra integral equation, Lean 4.

**MSC 2020.** 34L40, 81Q10, 47E05, 34B24.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822308](https://doi.org/10.5281/zenodo.25822308). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

One-dimensional massive Dirac operators combining a spatially localized Lorentz-scalar mass modulation with a localized electrostatic well model gap-edge defect states and supercritical pair-creation thresholds in relativistic quantum mechanics and narrow-gap heterojunctions [Tha92]. Along the equal-coupling diagonal $v = d$ of the Hamiltonian

$$H(d, v) = -i\sigma_2 \partial_x + \bigl(1 - d\,\mathrm{sech}^2 x\bigr)\sigma_3 - v\,\mathrm{sech}^2 x\,I_2 \qquad (d \ge 0,\; v \ge 0)$$

on $L^2(\mathbb{R}; \mathbb{C}^2)$, Castro, de Castro, and Hott [CCH07] eliminated the lower spinor component for $E \ne -1$ to obtain the scalar Schrödinger equation $-u'' - 2d(1 + E)\,\mathrm{sech}^2 x\,u = (E^2 - 1)u$, yielding the discrete upper-threshold points $d = v = n(n + 1)/4$ ($n \ge 1$) in the limit $E \to +1$ while excluding $E = -1$. Related exactly solvable models and supersymmetric factorizations are surveyed by Cooper, Khare, and Sukhatme [CKS95], and transparent or separable one-dimensional Dirac potentials are analyzed by Nogami and Toyama [NT92] and Calkin, Kiang, and Nogami [CKN88].

Off the soluble diagonal $v = d$, squaring the first-order Dirac operator introduces derivative coupling terms between the mass gradient and the electrostatic profile, obscuring the global behavior of threshold curves in the $(d, v)$ plane. A partial literature search conducted on 30 December 2026 across arXiv, Crossref, GitHub, partial Zenodo, partial Hexagon, and the static Lean Zulip archive through 25 October 2026 found no prior proof establishing nonmonotonicity of both the upper birth threshold and the lower supercritical diving threshold in independent $(d, v)$ coordinates.

In this paper, we bypass squaring in $x$ and convert the two threshold problems at $E = +1$ and $E = -1$ directly on the compactified variable $t = \tanh x \in (-1, 1)$ into two self-adjoint Dirichlet pencils $B(d, v)$ and $D(d, v)$ with singular weight $W(t) = (1 - t^2)^{-1}$. This representation yields three main theorems.

```{=latex}
\begin{theorem}[Singular Dirichlet pencils and unique threshold curves]\label{thm.pencils}
For every $d \ge 0$ and $v \ge 0$, the Dirac operator $H(d, v)$ on $H^1(\mathbb{R}; \mathbb{C}^2)$ is self-adjoint with essential spectrum $(-\infty, -1] \cup [1, \infty)$ and commutes with the parity involution $P = \sigma_3 R_x$, $(P\psi)(x) = (u(-x), -w(-x))^T$ for $\psi = (u, w)^T$. Under $t = \tanh x \in (-1, 1)$ and $W(t) = (1 - t^2)^{-1}$:
\begin{enumerate}[label=(\arabic*)]
\item The subspace $H_0^1(-1, 1)$ satisfies the strict Hardy inequality
\[\begin{aligned}
T(f) := \int_{-1}^1 |f'(t)|^2\,dt &= \int_{-1}^1 |f'(t) + t W(t) f(t)|^2\,dt + \int_{-1}^1 W(t)^2 |f(t)|^2\,dt \\
&> \int_{-1}^1 W(t)^2 |f(t)|^2\,dt
\end{aligned}\]
for all nonzero $f \in H_0^1(-1, 1)$, so $H_0^1(-1, 1) \subset L^2((-1, 1), W^2 dt)$ and $W$ is infinitesimally form-bounded with respect to $-\partial_t^2$. Consequently, the two quadratic forms
\[B(d, v) = -\partial_t^2 - 2(v + d)W + d^2 - v^2, \qquad D(d, v) = -\partial_t^2 + 2(v - d)W + d^2 - v^2\]
define self-adjoint operators on $L^2(-1, 1)$ with compact resolvent and simple, strictly positive, even ground states.
\item For $v + d > 0$, bounded threshold solutions of $H(d, v)\psi = +\psi$ correspond bijectively via $w \in H_0^1(-1, 1)$ and $u = -(v+d)^{-1} w_t$ to zero eigenfunctions of $B(d, v)$, with the simple ground state lying in the odd-upper / even-lower sector $P = -1$ (at $d = v = 0$, $E = +1$ supports the constant $P = +1$ upper spinor $(1, 0)^T$). For $v > d$, bounded threshold solutions of $H(d, v)\psi = -\psi$ correspond bijectively via $u \in H_0^1(-1, 1)$ and $w = (v-d)^{-1} u_t$ to zero eigenfunctions of $D(d, v)$, with the simple ground state lying in the even-upper / odd-lower sector $P = +1$; at $0 \le v \le d$, $D(d, v) > 0$ strictly (while $v = d$, $E = -1$ supports only the constant $P = -1$ lower spinor $(0, 1)^T$).
\item For every $d \ge 0$, there exist unique continuous threshold curves $v_{\mathrm{birth}}(d) > 0$ (where $\lambda_1(B(d, v_{\mathrm{birth}}(d))) = 0$) and $v_{\mathrm{dive}}(d) > d$ (where $\lambda_1(D(d, v_{\mathrm{dive}}(d))) = 0$). Along the soluble line $v = d$, $v_{\mathrm{birth}}(1/2) = 1/2$ with exact ground state $w(t) = 1 - t^2$, while higher eigenvalues of the full diagonal pencil $B(d, d) = -\partial_t^2 - 4d W$ (and its dual Legendre elimination in $u$) reproduce the discrete Castro-de Castro-Hott points $d = v = n(n + 1)/4$ ($n \ge 1$) across alternating parities.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm-pencils
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

Our second theorem proves unconditionally that deepening the mass dip $d$ initially lowers both thresholds on $[0, 1]$ before forcing both curves to turn upward.

```{=latex}
\begin{theorem}[Unconditional paired reentrant resonance turns]\label{thm.turns}
Both $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$ are strictly decreasing on $d \in [0, 1]$. Moreover, testing the ground-state Rayleigh quotients of $B(d, v)$ at $v = 2/5$ and $D(d, v)$ at $v = 20/7$ against the Hardy bound $T(f) \ge \max(A(f)^2, \pi^2/4)$ (where $A(f) = \int_{-1}^1 W|f|^2\,dt \ge 1$ for $\|f\|_2 = 1$), the normalized trial profile $f_1(t) = \sqrt{15/16}\,(1 - t^2)$ ($T(f_1) = 5/2$, $A(f_1) = 5/4$), and the large-$d$ Riccati lower bound ($g = 2tW - bt$, $2b = v + d - 1$, yielding $g' - g^2 = 2(v+d)W - 5b - b^2 t^2$) yields the exact rational witnesses:
\begin{align*}
\lambda_1\bigl(B(0, 2/5)\bigr) &\ge \frac{1}{25} > 0, & \lambda_1\bigl(B(1, 2/5)\bigr) &\le -\frac{4}{25} < 0, \\
\lambda_1\bigl(B(8, 2/5)\bigr) &\ge \frac{633}{20} > 0, & \lambda_1\bigl(D(0, 20/7)\bigr) &> \frac{7801}{490000} > 0, \\
\lambda_1\bigl(D(1, 20/7)\bigr) &\le -\frac{1}{49} < 0, & v_{\mathrm{dive}}(3) &> 3 > \frac{20}{7}.
\end{align*}
Consequently, $v_{\mathrm{birth}}(d)$ attains an interior minimum on $(0, 8)$ strictly below $2/5$ (and distinct from the soluble crossing $v_{\mathrm{birth}}(1/2) = 1/2$), crosses $v = 2/5$ at least twice, and satisfies $\lim_{d \to \infty} v_{\mathrm{birth}}(d) = \infty$. Likewise, $v_{\mathrm{dive}}(d)$ attains an interior minimum on $(0, 3)$ strictly below $20/7$ (and strictly above $d$ everywhere), crosses $v = 20/7$ at least twice, and satisfies $\lim_{d \to \infty} v_{\mathrm{dive}}(d) = \infty$.
\end{theorem}
```

<!-- statement
id: thm-turns
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

Figure 1 displays threshold curves obtained by half-line Dirac shooting continuation. Table 1 compares sampled shooting roots, whose brackets are initialized from finite-element estimates, against the corresponding finite-element pencil roots.

![Threshold curves $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$ for $H(d, v)$. Panel (a) plots the $P = -1$ birth curve $v_{\mathrm{birth}}(d)$ at $E = +1$ (solid blue) across $d \in [0, 8]$, showing the soluble crossing $(1/2, 1/2)$ (teal diamond) on $v = d$ (dotted gray) and the witness line $v = 2/5$ (dashed amber) separated strictly by $d = 0$, $d = 1$ (shaded blue dip), and $d = 8$. Panel (b) plots the $P = +1$ supercritical diving curve $v_{\mathrm{dive}}(d)$ at $E = -1$ (solid red) above the excluded region $v \le d$ (shaded slate with dash-dot boundary), showing the witness line $v = 20/7$ (dashed amber) separated by $d = 0$, $d = 1$ (shaded red dip), and the domain barrier $v_{\mathrm{dive}}(3) > 3 > 20/7$.](figures/fig1_threshold_curves_reentrant_turns.pdf)

<!-- audio-description
Two-panel threshold curve plot. Panel (a) displays the P = -1 birth threshold curve v_birth(d) (solid blue) across d from 0 to 8 descending from 0.765 at d = 0 through the soluble crossing (1/2, 1/2) (teal diamond) on the dotted diagonal line v = d, dipping below the amber dashed witness line v = 2/5 around d = 1 (shaded blue dip), and climbing back above 2/5 to 4.337 at d = 8. Panel (b) displays the P = +1 supercritical diving curve v_dive(d) (solid red) strictly above the shaded excluded wedge v <= d across d from 0 to 5, descending from 3.153 at d = 0 below the amber dashed witness line v = 20/7 around d = 1 (shaded red dip), and rising strictly above v = d past v_dive(3) > 3 > 20/7.
-->

Our third theorem connects the half-bound threshold curves $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$ rigorously to eigenvalues entering and leaving the spectral gap $(-1, 1)$.

```{=latex}
\begin{theorem}[Half-line Volterra spectral passage]\label{thm.passage}
Fix $d \ge 0$, set $E = s\sqrt{1 - \kappa^2}$ ($s \in \{+1, -1\}$) on the open interval $|\kappa| < \varepsilon := 1/2$, and let $\psi(x; \kappa, v) = (u, w)^T$ be the unique half-line Volterra solution on $[0, \infty)$ asymptotic to $e^{-\kappa x} e_s(\kappa)$ as $x \to \infty$, where $e_+(\kappa) = (1, -\kappa/(1 + E))^T$ and $e_-(\kappa) = (-\kappa/(1 - E), 1)^T$. Then $\tilde{\psi}(x; \kappa, v) := e^{\kappa x}\psi(x; \kappa, v)$ is $C^1$ on $(-\varepsilon, \varepsilon) \times (0, \infty)$, and at any threshold $(\kappa, v) = (0, v_{\mathrm{th}})$:
\begin{enumerate}[label=(\arabic*)]
\item The Wronskians at $x = 0$ satisfy the exact identities
\[\begin{aligned}
\det(\psi, \partial_\kappa \psi)\big|_{x=0, \kappa=0} &= -\frac{s}{2}, \\
\det(\psi, \partial_v \psi)\big|_{x=0, \kappa=0} &= \int_0^\infty \mathrm{sech}^2 x\,\|\psi(x; 0, v_{\mathrm{th}})\|^2\,dx =: I_s > 0.
\end{aligned}\]
\item By the parity boundary conditions $u(0; \kappa, v) = 0$ ($P = -1$ at $E = +1$, $v_{\mathrm{th}} = v_{\mathrm{birth}}(d)$) and $w(0; \kappa, v) = 0$ ($P = +1$ at $E = -1$, $v_{\mathrm{th}} = v_{\mathrm{dive}}(d)$), the implicit function theorem on $(-\varepsilon, \varepsilon) \times (0, \infty)$ yields a unique local $C^1$ branch $\kappa(v)$ near $v_{\mathrm{th}}$ with strictly signed threshold slopes
\[\frac{d\kappa}{dv}\Big|_{v = v_{\mathrm{birth}}(d)} = +2 I_+ > 0, \qquad \frac{d\kappa}{dv}\Big|_{v = v_{\mathrm{dive}}(d)} = -2 I_- < 0.\]
\end{enumerate}
Hence a $P = -1$ bound state ($\kappa > 0$) enters the spectral gap $(-1, 1)$ downward from $E = +1$ as $v$ increases past $v_{\mathrm{birth}}(d)$, while a $P = +1$ bound state reaches $E = -1$ and exits $L^2(\mathbb{R}; \mathbb{C}^2)$ as $v$ increases past $v_{\mathrm{dive}}(d)$, continuing locally as a $C^1$ non-$L^2$ branch for $\kappa < 0$.
\end{theorem}
```

<!-- statement
id: thm-passage
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

The remainder of the paper is organized as follows. Section 2 proves Theorem 1.1 via the Hardy identity on $H_0^1(-1, 1)$ and an endpoint contraction using $C^1$ regularity establishing bijection with bounded Dirac threshold resonances. Section 3 proves Theorem 1.2 from the initial monotonicity identity and exact rational trial and Riccati bounds. Section 4 proves Theorem 1.3 via the rescaled half-line Volterra equation on $(-\varepsilon, \varepsilon)$ and Wronskian identities. Section 5 summarizes the Lean 4 lemmas and pure-Python cross-checks, and Section 6 states the scope of the results.

# Singular Dirichlet pencils and threshold curves {#sec.pencils}

We begin by verifying the operator domain, essential spectrum, symmetry, and reduction to $B(d, v)$ and $D(d, v)$.

## Parity and threshold ODE reduction {#sec.ode-reduction}

The potential matrix $Q(x) := -d\,\mathrm{sech}^2 x\,\sigma_3 - v\,\mathrm{sech}^2 x\,I_2$ is bounded and smooth and decays exponentially as $|x| \to \infty$, so $H(d, v) = -i\sigma_2 \partial_x + \sigma_3 + Q(x)$ is self-adjoint on $H^1(\mathbb{R}; \mathbb{C}^2)$ by Kato-Rellich [Kat95]. Moreover, multiplication by $Q$ is compact from $H^1(\mathbb{R}; \mathbb{C}^2)$ to $L^2(\mathbb{R}; \mathbb{C}^2)$ by local Rellich compactness on bounded intervals combined with uniform exponential tail decay; Weyl's theorem therefore gives $\sigma_{\mathrm{ess}}(H(d, v)) = (-\infty, -1] \cup [1, \infty)$ [Tha92]. Writing $\psi = (u, w)^T$ and $(P\psi)(x) = \sigma_3 \psi(-x) = (u(-x), -w(-x))^T$, spatial reflection reverses $\partial_x$ while conjugation by $\sigma_3$ reverses $\sigma_2$, restoring the kinetic term $-i\sigma_2\partial_x$; since $M(x) = 1 - d\,\mathrm{sech}^2 x$ and $V(x) = -v\,\mathrm{sech}^2 x$ are even, we have $P^2 = I_2$ and $P H(d, v) = H(d, v) P$. Thus $L^2(\mathbb{R}; \mathbb{C}^2)$ decomposes orthogonally into $P = +1$ ($u$ even, $w$ odd) and $P = -1$ ($u$ odd, $w$ even).

With $-i\sigma_2 = \bigl(\begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix}\bigr)$, the eigenvalue equation $H(d, v)\psi = E\psi$ is equivalent to the first-order system

$$u'(x) = \bigl(E + 1 + (v - d)\,\mathrm{sech}^2 x\bigr)w(x), \qquad w'(x) = -\bigl(E - 1 + (v + d)\,\mathrm{sech}^2 x\bigr)u(x).$$

Under $t = \tanh x \in (-1, 1)$, we have $dt/dx = \mathrm{sech}^2 x = 1 - t^2 =: W(t)^{-1}$ and $\partial_x = W(t)^{-1}\partial_t$. Consequently:

- At $E = +1$, $u_t = (2W + v - d)w$ and $w_t = -(v + d)u$.
- At $E = -1$, $u_t = (v - d)w$ and $w_t = (2W - v - d)u$.

Eliminating the complementary component converts these threshold systems into the singular Sturm-Liouville pencils analyzed below.

## Hardy inequality on $H_0^1(-1, 1)$ {#sec.hardy}

We now establish the strict Hardy inequality and form-domain properties on $(-1, 1)$.

```{=latex}
\begin{lemma}[Hardy identity and form-boundedness of $W$]\label{lem.hardy}
For every $f \in H_0^1(-1, 1)$, we have $W f \in L^2(-1, 1)$ and
\[T(f) = \int_{-1}^1 |f'(t) + t W(t) f(t)|^2\,dt + \int_{-1}^1 W(t)^2 |f(t)|^2\,dt.\]
Moreover, if $f \ne 0$, then $\int_{-1}^1 |f' + tWf|^2\,dt > 0$, so $T(f) > \int_{-1}^1 W^2 |f|^2\,dt > \|f\|_2^2$, and for $\|f\|_2 = 1$,
\[A(f) := \int_{-1}^1 W(t)|f(t)|^2\,dt > 1, \qquad T(f) > A(f)^2 > 1, \qquad T(f) \ge \frac{\pi^2}{4}.\]
\end{lemma}
```

<!-- statement
id: lem-hardy
label: PROVED
certificate: [results/verify_analytic.txt]
-->

*Proof of Lemma \ref{lem.hardy}.* Set $g(t) := t W(t) = t/(1 - t^2)$. Since $W'(t) = 2t W(t)^2$ and $t^2 W(t) = W(t) - 1$, direct differentiation gives

$$g'(t) - g(t)^2 = W(t) + 2t^2 W(t)^2 - t^2 W(t)^2 = W(t) + (W(t) - 1)W(t) = W(t)^2.$$

For $\phi \in C_c^\infty(-1, 1)$, expanding $|\phi' + g\phi|^2 = |\phi'|^2 + g(|\phi|^2)' + g^2|\phi|^2$ and integrating by parts yields $T(\phi) = \|\phi' + g\phi\|_2^2 + \|W\phi\|_2^2 \ge \|W\phi\|_2^2$. Given $f \in H_0^1(-1, 1)$, pick $\phi_n \in C_c^\infty(-1, 1)$ with $\phi_n \to f$ in $H_0^1(-1, 1)$ and pointwise a.e.; Fatou's lemma gives $\|Wf\|_2^2 \le \liminf_{n\to\infty} \|W\phi_n\|_2^2 \le \lim_{n\to\infty} T(\phi_n) = T(f) < \infty$. Applying the same bound to $\phi_n - f \in H_0^1(-1, 1)$ shows $\|W(\phi_n - f)\|_2^2 \le T(\phi_n - f) \to 0$, so $W\phi_n \to Wf$ in $L^2(-1, 1)$ and the full identity passes to $H_0^1(-1, 1)$.

If $f' + tWf = 0$ a.e. on $(-1, 1)$, then differentiating $(1 - t^2)^{-1/2} f(t)$ gives $(1 - t^2)^{-1/2}(f' + tWf) = 0$, so $f(t) = c(1 - t^2)^{1/2}$. Then $\int_{-1}^1 W^2 |f|^2\,dt = |c|^2 \int_{-1}^1 (1 - t^2)^{-1}\,dt = \infty$ unless $c = 0$. Hence $\|f' + tWf\|_2^2 > 0$ for every nonzero $f \in H_0^1(-1, 1)$. Since $W(t) > 1$ for $t \ne 0$, Cauchy-Schwarz for $\|f\|_2 = 1$ gives $A(f) > 1$ and $T(f) > \int_{-1}^1 W^2 |f|^2\,dt \ge A(f)^2 > 1$, while Dirichlet Poincaré gives $T(f) \ge \pi^2/4$. Finally, for any $\delta > 0$, $\int_{-1}^1 W|f|^2\,dt \le \delta \|Wf\|_2^2 + (4\delta)^{-1}\|f\|_2^2 \le \delta T(f) + (4\delta)^{-1}\|f\|_2^2$, proving infinitesimal form-boundedness. $\square$

By the KLMN theorem and compact embedding $H_0^1(-1, 1) \hookrightarrow L^2(-1, 1)$ [RS78], both $B(d, v)$ and $D(d, v)$ define self-adjoint operators bounded from below with compact resolvent and discrete eigenvalues $\lambda_1 < \lambda_2 \le \dots \to \infty$. Because $B$ and $D$ have real even potentials, ground-state minimization may be restricted to real-valued $f \in H_0^1(-1, 1; \mathbb{R})$ (while $T(|f|) \le T(f)$ holds generally on $H_0^1(-1, 1)$). Replacing a real ground state $f$ by $|f|$ preserves $T$, $A$, and $\|f\|_2$, and since $W \in L^\infty_{\mathrm{loc}}(-1, 1)$, a nonnegative ground state cannot vanish at an interior point without vanishing identically; thus $\lambda_1$ is simple and its eigenfunction may be chosen strictly positive and even on $(-1, 1)$.

## Proof of Theorem 1.1 {#sec.proof-thm1}

We now prove parts (2) and (3) of Theorem 1.1.

*Proof of Theorem \ref{thm.pencils} (2)-(3).* Suppose $\psi = (u, w)^T \in C^1(\mathbb{R}; \mathbb{C}^2) \cap L^\infty(\mathbb{R}; \mathbb{C}^2)$ solves $H(d, v)\psi = +\psi$ with $v + d > 0$. Then $w_t = -(v + d)u \in L^\infty(-1, 1)$, so $w \in H^1(-1, 1)$ extends continuously to $[-1, 1]$. From $u_t = (2W + v - d)w$, since $\int_0^1 W(t)\,dt = \int_{-1}^0 W(t)\,dt = \infty$ while $u$ is bounded, we must have $w(\pm 1) = 0$. Therefore $w \in H_0^1(-1, 1)$ and $|w(t)| \le \|w_t\|_\infty(1 - |t|) \le \|w_t\|_\infty(1 - t^2) = \|w_t\|_\infty W(t)^{-1}$. Differentiating $w_t = -(v + d)u$ gives $-w_{tt} = (v + d)(2W + v - d)w$, so $B(d, v)w = 0$. (At $d = v = 0$, $w_t = 0$ and $w(\pm 1) = 0$ force $w \equiv 0$, leaving the constant $P = +1$ spinor $(1, 0)^T$.)

Conversely, suppose $w \in H_0^1(-1, 1)$ is a nonzero weak solution of $B(d, v)w = 0$. By Lemma 2.1, $Ww \in L^2(-1, 1)$, so $w'' = -2(v + d)Ww + (d^2 - v^2)w \in L^2(-1, 1)$, giving $w \in H^2(-1, 1) \cap H_0^1(-1, 1) \subset C^1([-1, 1])$. Defining $u := -(v + d)^{-1} w_t \in C([-1, 1])$, we have $w_t = -(v + d)u$ and $u_t = (2W + v - d)w$, so $\psi = (u, w)^T$ is a bounded $C^1(\mathbb{R}; \mathbb{C}^2)$ solution of $H(d, v)\psi = +\psi$. To verify that $\psi \notin L^2(\mathbb{R}; \mathbb{C}^2)$, note that if $w(1) = w'(1) = 0$, then $M(s) := \sup_{0 < r \le s} |w(1 - r)|/r \to 0$ as $s \to 0^+$. Since $|w''(r)| \le C_1 |w(r)|/(1 - r) \le C_1 M(s)$ on $[1 - s, 1]$, integrating twice from $1$ yields $|w(1 - r)| \le \frac{1}{2} C_1 M(s) r^2$, hence $M(s) \le \frac{1}{2} C_1 s M(s)$, forcing $w \equiv 0$ near $1$ and thus identically. Hence $w'(1) \ne 0$, so $u(x) \to -(v + d)^{-1} w'(1) \ne 0$ as $x \to \infty$. Since the ground state $w$ of $B(d, v)$ is even, $u = -(v + d)^{-1} w_t$ is odd, placing $\psi$ in $P = -1$.

At $E = -1$, boundedness of $w$ and $u_t = (v - d)w$ forces $u(\pm 1) = 0$ via $w_t = (2W - v - d)u$. For $0 \le v \le d$ and any nonzero $f \in H_0^1(-1, 1)$ with $\|f\|_2 = 1$, Lemma 2.1 gives

$$\begin{aligned}
\langle f, D(d, v) f \rangle &> \int_{-1}^1 \bigl(W^2 - 2(d - v)W + d^2 - v^2\bigr)|f|^2\,dt \\
&= \int_{-1}^1 \bigl[(W - (d - v))^2 + 2v(d - v)\bigr]|f|^2\,dt \ge 0,
\end{aligned}$$

so $D(d, v) > 0$ strictly. At $v = d$, $u_t = 0$ and $u(\pm 1) = 0$ force $u \equiv 0$, leaving only the constant $P = -1$ spinor $(0, 1)^T$. For $v > d$, the exact same $H^2 \cap H_0^1$ regularity and endpoint contraction argument gives a bijection between bounded $E = -1$ resonances and zero eigenfunctions of $D(d, v)$, with the even ground state $u > 0$ and odd $w = (v - d)^{-1} u_t$ lying in $P = +1$.

For part (3), write $\beta(d, v) := \lambda_1(B(d, v))$. At $v = 0$, $\langle f, B(d, 0)f \rangle > \int_{-1}^1 (W - d)^2|f|^2\,dt \ge 0$ evaluated on the normalized ground state gives $\beta(d, 0) > 0$. For $0 \le v_1 < v_2$, evaluating at the normalized ground state of $B(d, v_1)$ gives $\beta(d, v_1) - \beta(d, v_2) \ge 2(v_2 - v_1) + v_2^2 - v_1^2 > 0$, while the trial $f_1(t) = \sqrt{15/16}(1 - t^2)$ gives $\beta(d, v) \le 5/2 - \frac{5}{2}(v + d) + d^2 - v^2 \to -\infty$ as $v \to \infty$. On any compact parameter box, uniform coercivity $T(f) - 2(v+d)A(f) \ge \frac{1}{2}T(f) - C$ implies uniform bounds on $T$ and $A$ for normalized ground states, so $(d, v) \mapsto \beta(d, v)$ is locally Lipschitz. Thus $\beta(d, v_{\mathrm{birth}}(d)) = 0$ defines a unique positive continuous function $v_{\mathrm{birth}}(d) > 0$.

For $D(d, v)$ on $v > d$, set $r := v - d > 0$ and define the divided ground level

$$\tilde{\delta}(d, r) := \frac{\lambda_1(D(d, d + r))}{r} = \inf_{\|f\|_2 = 1,\, f \in H_0^1} F_r(f), \qquad F_r(f) := \frac{T(f)}{r} + 2A(f) - 2d - r.$$

For $0 < r < s$ and any normalized $f \in H_0^1(-1, 1)$,

$$\begin{aligned}
F_r(f) - F_s(f) &= (s - r)\left(1 + \frac{T(f)}{rs}\right) > s - r > 0.
\end{aligned}$$

Evaluating at the normalized ground state $f_r$ of $D(d, d + r)$ gives

$$\tilde{\delta}(d, r) - \tilde{\delta}(d, s) \ge F_r(f_r) - F_s(f_r) = (s - r)\left(1 + \frac{T(f_r)}{rs}\right) > s - r > 0.$$

Moreover, $\tilde{\delta}(d, r) \ge \pi^2/(4r) + 2 - 2d - r \to +\infty$ as $r \to 0^+$ and $\tilde{\delta}(d, r) \le 5/(2r) + 5/2 - 2d - r \to -\infty$ as $r \to \infty$. Local Lipschitz continuity of $\tilde{\delta}$ on $[0, \infty) \times (0, \infty)$ gives a unique continuous $r_{\mathrm{dive}}(d) > 0$, hence $v_{\mathrm{dive}}(d) = d + r_{\mathrm{dive}}(d) > d$. Finally, along the diagonal $v = d$, eliminating $w = u_t/(2W)$ at $E = +1$ yields the Legendre equation $((1 - t^2)u_t)_t + 4du = 0$, whose polynomial solutions $u = P_n(t)$, $w = \frac{1 - t^2}{2} P_n'(t)$ at $4d = n(n + 1)$ ($n \ge 1$) recover the Castro-de Castro-Hott threshold points [CCH07]; only $n = 1$ ($d = v = 1/2$, $w(t) = 1 - t^2$) is nodeless and hence the ground state of $B$, whereas $n \ge 2$ correspond to excited states of $B$ across both parities. $\square$

# Paired reentrant turns via rational witnesses {#sec.turns}

We next derive the large-$d$ Riccati lower bound and prove Theorem 1.2.

```{=latex}
\begin{lemma}[Large-$d$ Riccati lower bound]\label{lem.riccati}
For any $a > 1$, set $b := (a - 1)/2 > 0$. Then for every $f \in H_0^1(-1, 1)$ with $\|f\|_2 = 1$,
\[T(f) \ge 2a A(f) - 5b - b^2.\]
In particular, whenever $v + d > 1$ and $b = (v + d - 1)/2$, the ground level of $B(d, v)$ satisfies
\[\lambda_1(B(d, v)) \ge d^2 - v^2 - 5b - b^2.\]
\end{lemma}
```

<!-- statement
id: lem-riccati
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

*Proof of Lemma \ref{lem.riccati}.* Set $g(t) := 2tW(t) - bt$. Since $W' = 2tW^2$ and $t^2 W = W - 1$,

$$\begin{aligned}
g'(t) - g(t)^2 &= (2W + 4t^2 W^2 - b) - (2tW - bt)^2 \\
&= 2W - b + 4b(W - 1) - b^2 t^2 = 2aW - 5b - b^2 t^2.
\end{aligned}$$

Integrating $|f' + gf|^2$ by parts on $C_c^\infty(-1, 1)$ and passing to $H_0^1(-1, 1)$ via Lemma 2.1 (since $|g(t)| \le 2W(t) + b$) gives

$$T(f) = \|f' + gf\|_2^2 + \int_{-1}^1 (2aW - 5b - b^2 t^2)|f|^2\,dt \ge 2aA(f) - 5b - b^2,$$

because $t^2 \le 1$ on $(-1, 1)$. Setting $a = v + d$ cancels $-2(v+d)A(f)$ in $\langle f, B(d, v)f \rangle$. $\square$

*Proof of Theorem \ref{thm.turns}.* First, for any fixed $v \ge 0$ and $0 \le d_1 < d_2 \le 1$, the difference of normalized quadratic forms for either $B(d, v)$ or $D(d, v)$ on any normalized $f \in H_0^1(-1, 1)$ is

$$q_{d_2, v}(f) - q_{d_1, v}(f) = (d_2 - d_1)\bigl(d_1 + d_2 - 2A(f)\bigr) < 0,$$

because $A(f) > 1$ by Lemma 2.1 and $d_1 + d_2 < 2$. Evaluating at the normalized ground state of $B(d_1, v_{\mathrm{birth}}(d_1))$ strictly lowers $\lambda_1(B(d_2, v_{\mathrm{birth}}(d_1)))$ below zero, so $v_{\mathrm{birth}}(d_2) < v_{\mathrm{birth}}(d_1)$. For the diving curve, any normalized $f \in H_0^1(-1, 1)$ satisfies $\langle f, D(d_1, 1)f \rangle = T(f) + 2(1 - d_1)A(f) + d_1^2 - 1 > \pi^2/4 + (1 - d_1)^2 > 0$, forcing $v_1 := v_{\mathrm{dive}}(d_1) > 1 \ge d_2$. Letting $f_1$ be the normalized ground state of $D(d_1, v_1)$ gives $\lambda_1(D(d_2, v_1)) \le q_{d_2, v_1}(f_1) < q_{d_1, v_1}(f_1) = 0$; since $D(d_2, v) > 0$ for $v \le d_2$ and $r \mapsto \tilde{\delta}(d_2, r)$ is strictly decreasing on $r > 0$, this implies $v_{\mathrm{dive}}(d_2) < v_1 = v_{\mathrm{dive}}(d_1)$. Thus both curves decrease strictly on $[0, 1]$.

For the normalized trial function $f_1(t) = \sqrt{15/16}(1 - t^2) \in H_0^1(-1, 1)$, direct integration yields $\int_{-1}^1 (1 - t^2)^2\,dt = 16/15$, $\int_{-1}^1 4t^2\,dt = 8/3$, and $\int_{-1}^1 (1 - t^2)\,dt = 4/3$, so

$$T(f_1) = \frac{15}{16}\cdot\frac{8}{3} = \frac{5}{2}, \qquad A(f_1) = \frac{15}{16}\cdot\frac{4}{3} = \frac{5}{4}.$$

We evaluate $B(d, 2/5)$ at $d = 0, 1, 8$:

- At $d = 0, v = 2/5$: since $A(f) \ge 1$ and $T(f) \ge A(f)^2$, we have $\langle f, B(0, 2/5)f \rangle \ge A^2 - \frac{4}{5}A - \frac{4}{25} \ge 1 - \frac{4}{5} - \frac{4}{25} = \frac{1}{25} > 0$, because $A \mapsto A^2 - \frac{4}{5}A$ increases on $[2/5, \infty)$. Thus $\lambda_1(B(0, 2/5)) \ge 1/25 > 0$, giving $v_{\mathrm{birth}}(0) > 2/5$.
- At $d = 1, v = 2/5$: $\lambda_1(B(1, 2/5)) \le \langle f_1, B(1, 2/5)f_1 \rangle = \frac{5}{2} - 2\cdot\frac{7}{5}\cdot\frac{5}{4} + 1 - \frac{4}{25} = -\frac{4}{25} < 0$, giving $v_{\mathrm{birth}}(1) < 2/5$.
- At $d = 8, v = 2/5$: with $a = 42/5$ and $b = 37/10$, Lemma 3.1 gives $\lambda_1(B(8, 2/5)) \ge 64 - \frac{4}{25} - \frac{185}{10} - \frac{1369}{100} = \frac{633}{20} > 0$, giving $v_{\mathrm{birth}}(8) > 2/5$.

Next we evaluate $D(d, 20/7)$ at $d = 0, 1, 3$:

- At $d = 0, v = 20/7$: using $\pi > 314/100$, Lemma 2.1 gives $\lambda_1(D(0, 20/7)) \ge \frac{\pi^2}{4} + \frac{40}{7} - \frac{400}{49} > \frac{(314/100)^2}{4} - \frac{120}{49} = \frac{7801}{490000} > 0$, so $v_{\mathrm{dive}}(0) > 20/7$.
- At $d = 1, v = 20/7$: $\lambda_1(D(1, 20/7)) \le \langle f_1, D(1, 20/7)f_1 \rangle = \frac{5}{2} + 2\left(\frac{20}{7} - 1\right)\frac{5}{4} + 1 - \frac{400}{49} = -\frac{1}{49} < 0$, so $v_{\mathrm{dive}}(1) < 20/7$.
- At $d = 3$: Theorem 1.1(3) forces $v_{\mathrm{dive}}(3) > 3 = 21/7 > 20/7$.

By continuity of $v_{\mathrm{birth}}$ on $[0, 8]$ and $v_{\mathrm{dive}}$ on $[0, 3]$, the extreme value theorem and intermediate value theorem imply that each curve attains an interior minimum strictly below its witness threshold and crosses $2/5$ (respectively $20/7$) at least twice. Finally, for any fixed $v \ge 0$, Lemma 3.1 gives $\lambda_1(B(d, v)) \ge \frac{3}{4}d^2 + O(d) \to +\infty$ as $d \to \infty$, forcing $v_{\mathrm{birth}}(d) \to \infty$, while $v_{\mathrm{dive}}(d) > d \to \infty$. $\square$

Figure 2(a) plots the computed ground eigenvalues $\lambda_1(B(d, 2/5))$ and $\lambda_1(D(d, 20/7))$ together with the one-sided rational witness bounds across $d = 0, 1, 8$, while Figure 2(b) displays the half-line Volterra passage slopes proved in the next section.

![Witness slices, rational ground-level bounds, and half-line Volterra passage slopes. Panel (a) plots the finite-element ground eigenvalues $\lambda_1(B(d, 2/5))$ (solid blue) and $\lambda_1(D(d, 20/7))$ (dashed red) together with the one-sided exact rational lower bounds (upward triangles) and upper bounds (downward triangles) on a symmetric logarithmic scale. Panel (b) compares the analytic Volterra determinant slopes $+2 I_+$ at $E = +1$ (solid blue) and $-2 I_-$ at $E = -1$ (dashed red) against central finite-difference slopes $d\kappa/dv$ (open markers), including the exact soluble-point value $14/15$ at $d = 1/2$ (teal diamond).](figures/fig2_volterra_passage_and_witnesses.pdf)

<!-- audio-description
Two-panel verification figure. Panel (a) plots finite-element ground eigenvalues lambda_1(B(d, 2/5)) (solid blue) and lambda_1(D(d, 20/7)) (dashed red) on a symmetric logarithmic scale across d from -2.85 to 8.5, annotated with rational lower-bound upward triangles (>= 1/25 at d = 0 and >= 633/20 at d = 8 in blue, >= 7801/490000 at d = 0 in red) and upper-bound downward triangles (<= -4/25 at d = 1 in blue, <= -1/49 at d = 1 in red). Panel (b) plots analytic Volterra determinant slopes +2 I_+ at E = +1 (solid blue, rising from 0.905 to 1.228) and -2 I_- at E = -1 (dashed red, rising from -16.981 to -2.042) across d in [0, 2] overlaid with central finite-difference markers and a teal diamond at d = 1/2 marking the exact soluble slope 14/15.
-->

All rational witness inequalities established in Theorem 1.2 match the finite-element eigenvalue slices shown in Figure 2(a), while the threshold slopes in Figure 2(b) are proved analytically next.

# Half-line Volterra spectral passage {#sec.volterra}

We now prove Theorem 1.3 to show that crossing $v_{\mathrm{birth}}(d)$ or $v_{\mathrm{dive}}(d)$ corresponds to a genuine bound-state entry into or exit from $(-1, 1)$.

*Proof of Theorem \ref{thm.passage}.* Write $J = -i\sigma_2 = \bigl(\begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix}\bigr)$, $Q_0 = \sigma_3$, and $V(x) = -v\,\mathrm{sech}^2 x\,I_2 - d\,\mathrm{sech}^2 x\,\sigma_3$, so $H\psi = E\psi$ becomes $\psi'(x) = (A_0(\kappa) + V_J(x))\psi(x)$ with $A_0(\kappa) = J^{-1}(E I_2 - Q_0)$ and $V_J(x) = -J^{-1}V(x)$, where $\mathrm{tr}\,A_0 = \mathrm{tr}\,V_J = 0$. For $E = s\sqrt{1 - \kappa^2}$ on the open interval $|\kappa| < \varepsilon := 1/2$, direct matrix multiplication gives $A_0(\kappa) e_s(\kappa) = -\kappa e_s(\kappa)$ for $e_+(\kappa) = (1, -\kappa/(1 + E))^T$ and $e_-(\kappa) = (-\kappa/(1 - E), 1)^T$.

Let $G_0(z; \kappa) := \cosh(\kappa z)I_2 + \frac{\sinh(\kappa z)}{\kappa} A_0(\kappa)$ be the fundamental matrix of $\phi' = A_0(\kappa)\phi$. Setting $\tilde{\psi}(x; \kappa, v) = e^{\kappa x}\psi(x; \kappa, v)$, the Jost solution (uniquely determined for all $|\kappa| < \varepsilon$, including the non-$L^2$ continued branch $\kappa < 0$, by this integral equation) satisfies the rescaled Volterra equation on $[0, \infty)$,

$$\tilde{\psi}(x; \kappa, v) = e_s(\kappa) - \int_x^\infty K_\kappa(x, y) V_J(y) \tilde{\psi}(y; \kappa, v)\,dy,$$

with kernel $K_\kappa(x, y) = \frac{1 + e^{-2\kappa(y - x)}}{2}I_2 - \frac{1 - e^{-2\kappa(y - x)}}{2\kappa}A_0(\kappa)$ for $y \ge x \ge 0$. For $z = y - x \ge 0$ and $|\kappa| < \varepsilon = 1/2$, we have

$$\left|\frac{1 - e^{-2\kappa z}}{2\kappa}\right| = \left|\int_0^z e^{-2\kappa r}\,dr\right| \le z e^{2\varepsilon z}, \qquad \left|\partial_\kappa \frac{1 - e^{-2\kappa z}}{2\kappa}\right| \le 2z^2 e^{2\varepsilon z},$$

and similarly $\frac{1 + e^{-2\kappa z}}{2} \le e^{2\varepsilon z}$ with $|\partial_\kappa(\dots)| \le z e^{2\varepsilon z}$, while $\partial_\kappa A_0(\kappa) = O(\kappa)$ is smooth on $(-\varepsilon, \varepsilon)$. Since $\|V_J(y)\| \le C(d, v)\,\mathrm{sech}^2 y \le 4 C(d, v) e^{-2y}$ and $2\varepsilon = 1 < 2$, on any compact $(d, v)$ box the kernel and its first $(\kappa, v)$-derivatives admit a uniform integrable majorant $h(y) := C_0(1 + y^2)e^{2\varepsilon y}\mathrm{sech}^2 y \in L^1(0, \infty)$. By ordered-simplex iteration, the $n$-th Picard difference is bounded uniformly on $[0, \infty)$ by $\|e_s(\kappa)\| M^n / n!$ (where $M = \int_0^\infty h(y)\,dy$), and its $\kappa$- and $v$-derivatives are bounded uniformly by $C_1(n + 1) M^n / n!$. Hence the Picard series and its termwise derivatives converge uniformly on $[0, \infty) \times (-\varepsilon, \varepsilon) \times K$ for every compact $K \subset (0, \infty)$, proving $\tilde{\psi} \in C^1$ on $(-\varepsilon, \varepsilon) \times (0, \infty)$ with $\lim_{x\to\infty}\tilde{\psi}(x; 0, v) = e_s(0)$, $\lim_{x\to\infty}\partial_\kappa \tilde{\psi}(x; 0, v) = e_s'(0)$, and $\lim_{x\to\infty}\partial_v \tilde{\psi}(x; 0, v) = 0$.

At $\kappa = 0$, $\partial_\kappa E|_{\kappa=0} = 0$, so $\partial_\kappa \psi$ satisfies the same traceless homogeneous ODE as $\psi$. Consequently, $\det(\psi, \partial_\kappa \psi)|_{\kappa=0}$ is independent of $x$ and equals

$$\lim_{x\to\infty} \det\bigl(\tilde{\psi}(x; 0, v), -x\tilde{\psi}(x; 0, v) + \partial_\kappa\tilde{\psi}(x; 0, v)\bigr) = \det\bigl(e_s(0), e_s'(0)\bigr) = -\frac{s}{2},$$

because $e_+(0) = (1, 0)^T$, $e_+'(0) = (0, -1/2)^T$ gives $-1/2$ and $e_-(0) = (0, 1)^T$, $e_-'(0) = (-1/2, 0)^T$ gives $+1/2$.

For the $v$-derivative, differentiating $\psi' = (A_0 + V_J)\psi$ yields $(\partial_v \psi)' = (A_0 + V_J)(\partial_v \psi) + \mathrm{sech}^2 x\,J^{-1}\psi$. Using $\mathrm{tr}(A_0 + V_J) = 0$ and $\det(\psi, J^{-1}\psi) = -\|\psi\|^2$, we obtain

$$\frac{d}{dx}\det(\psi, \partial_v \psi) = -\mathrm{sech}^2 x\,\|\psi(x)\|^2.$$

Since $\psi(x; 0, v) \to e_s(0)$ and $\partial_v \psi(x; 0, v) \to 0$ as $x \to \infty$, integrating over $[0, \infty)$ gives $\det(\psi, \partial_v \psi)|_{x=0, \kappa=0} = I_s > 0$.

Finally, at $v_{\mathrm{birth}}(d)$ ($s = +1$, $P = -1$), the parity condition is $u(0; \kappa, v) = 0$ with $w(0; 0, v_{\mathrm{birth}}) \ne 0$ (since $\psi \not\equiv 0$). Hence $-w(0)\,\partial_\kappa u(0) = -1/2$ and $-w(0)\,\partial_v u(0) = I_+$, so the implicit function theorem on the open domain $(-\varepsilon, \varepsilon) \times (0, \infty)$ yields $d\kappa/dv = -\partial_v u(0)/\partial_\kappa u(0) = +2I_+ > 0$. At $v_{\mathrm{dive}}(d)$ ($s = -1$, $P = +1$), the parity condition is $w(0; \kappa, v) = 0$ with $u(0; 0, v_{\mathrm{dive}}) \ne 0$, giving $u(0)\,\partial_\kappa w(0) = +1/2$, $u(0)\,\partial_v w(0) = I_-$, and $d\kappa/dv = -\partial_v w(0)/\partial_\kappa w(0) = -2I_- < 0$. $\square$

# Lean 4 formalization and Python verification {#sec.verification}

The analytic proofs in Sections 2 to 4 are supplemented by Lean 4 (`v4.36.0`) formalizations in `lean/DiracMassDip/Core.lean` (paired with the 57-line statement file `lean/Challenge.lean`) covering six core algebraic, rational-inequality, monotonicity, slope-algebra, and abstract intermediate-value lemmas:

- `hardy_pair`: proves the two algebraic Riccati identities $(W + 2t^2 W^2) - (tW)^2 = W^2$ and $(2W + 4t^2 W^2 - b) - (2tW - bt)^2 = 2aW - 5b - b^2 t^2$ under $(1 - t^2)W = 1$ and $2b = a - 1$.
- `birth_dive_separation`: verifies positivity of the three scalar lower-bound expressions and the two exact trial equalities $-4/25$ and $-1/49$ under $A \ge 1$, $A^2 \le T$, and $(314/100)^2/4 \le T$.
- `dive_strict_order` and `dive_subsoluble_positivity`: prove the pointwise divided-form difference $(T/r - r) - (T/s - s) = (s - r)(1 + T/(rs)) > s - r$ and the completed-square identity on $0 \le v \le d$.
- `threshold_orientation` and `reentrant_double_crossing`: deduce $\pm 2 I_\pm$ from assumed determinant/implicit equations and abstract intermediate-value double crossings from continuity and separating values.

All six declarations compile with zero `sorry`, pass `lake env leanchecker DiracMassDip.Core`, match `lean/Challenge.lean`, and depend solely on `[propext, Classical.choice, Quot.sound]` (`lean/AxiomsCheck.lean`). The $H_0^1(-1, 1)$ Sobolev density, KLMN spectral theory, construction of the continuous curves $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$, and Volterra Picard iteration are proved analytically in Sections 2 to 4 rather than in Lean. Independently, `code/verify_analytic.py` verifies parity commutation, symbolic reductions, exact rational witnesses, and the soluble-point slope $14/15$ in 50-digit `mpmath` working precision (integral within $10^{-45}$, yielding slope tolerance $2 \times 10^{-45}$); `code/boundary_scan.py` checks boundary regimes including charge conjugation and constant spinors; and `code/verify_spectral_sweep.py` compares mapped even-subspace piecewise-linear finite-element roots ($N_{\mathrm{half}} = 180$) against half-line classical RK4 shooting across $d \in [0, 8]$ (Tables 1 and 2).

| $d$ | $v_{\mathrm{birth}}$ (pencil) | $v_{\mathrm{birth}}$ (shooting) | $v_{\mathrm{dive}}$ (pencil) | $v_{\mathrm{dive}}$ (shooting) |
|---:|---:|---:|---:|---:|
| $0.00$ | $0.7650906$ | $0.7650862$ | $3.1531396$ | $3.1531322$ |
| $0.50$ | $0.5000055$ | $0.5000000$ | $2.9082618$ | $2.9082546$ |
| $1.00$ | $0.3493791$ | $0.3493720$ | $2.7811483$ | $2.7811416$ |
| $1.25$ | $0.3271618$ | $0.3271536$ | $2.7721849$ | $2.7721786$ |
| $2.00$ | $0.4740662$ | $0.4740522$ | $2.9664773$ | $2.9664724$ |
| $3.00$ | $1.0112370$ | $1.0112027$ | $3.5917912$ | $3.5917878$ |
| $5.00$ | $2.4043107$ | $2.4041023$ | $5.3129812$ | $5.3129793$ |
| $8.00$ | $4.3377748$ | $4.3366150$ |  |  |

: Comparison of mapped piecewise-linear finite-element ground roots of $B(d, v)$ and $D(d, v)$ against half-line Dirac shooting (`code/verify_spectral_sweep.py`). All differences stay below $1.2 \times 10^{-3}$ (and below $1.4 \times 10^{-5}$ for $d \le 2$), with blank entries above $d = 5$ indicating parameters omitted from the $v_{\mathrm{dive}}$ sweep.

Table 2 compares the analytic Volterra determinant slopes $\pm 2 I_\pm$ of Theorem 1.3 against central finite differences of the decaying ($\kappa > 0$) and continued ($\kappa < 0$) half-line branch $\kappa(v)$ across $d \in [0, 2]$.

| $d$ | $+2I_+$ (analytic) | $d\kappa/dv$ at $E=+1$ (FD) | $-2I_-$ (analytic) | $d\kappa/dv$ at $E=-1$ (FD) |
|---:|---:|---:|---:|---:|
| $0.00$ | $+0.905170$ | $+0.905170$ | $-16.981110$ | $-16.981489$ |
| $0.50$ | $+0.933333$ | $+0.933333$ | $-8.632205$ | $-8.632242$ |
| $1.00$ | $+0.997834$ | $+0.997834$ | $-4.654106$ | $-4.654111$ |
| $2.00$ | $+1.227707$ | $+1.227707$ | $-2.041917$ | $-2.041917$ |

: Half-line Volterra spectral passage slopes $\pm 2I_\pm$ compared against central finite-difference slopes (`dv = 1e-5`) from decaying ($\kappa > 0$) and continued ($\kappa < 0$) half-line integration (`code/verify_spectral_sweep.py`).

Both Table 1 and Table 2 show quantitative agreement across all sampled parameter values.

# Concluding remarks {#sec.concluding}

We have proved unconditionally that both the $P = -1$ birth threshold $v_{\mathrm{birth}}(d)$ at $E = +1$ and the $P = +1$ supercritical diving threshold $v_{\mathrm{dive}}(d)$ at $E = -1$ turn through interior minima away from the soluble diagonal $v = d$ in the massive Dirac mass-dip heterojunction $H(d, v)$. Compactification onto $(-1, 1)$ via $t = \tanh x$ converts both threshold equations into self-adjoint singular Dirichlet pencils $B(d, v)$ and $D(d, v)$, where Hardy-Riccati inequalities produce explicit rational witnesses separating $d = 0$, $d = 1$, and $d = 8$ (respectively $d = 3$), while half-line Volterra Wronskian identities establish local spectral passage into and out of the gap $(-1, 1)$.

Two mathematical scope boundaries apply to these results. First, our fixed-$v$ comparison proves initial decrease on $[0, 1]$, and our rational witnesses prove interior minima on $(0, 8)$ and $(0, 3)$ and double crossings of $2/5$ and $20/7$, without proving global unimodality (uniqueness of the stationary point) on $[0, \infty)$. Second, the finite-element and RK4 values in Tables 1 and 2 serve as numerical diagnostics rather than interval enclosures.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/dirac-mass-dip-reentrant-resonance-turns (DOI: 10.5281/zenodo.25822308).

To reproduce all symbolic, rational, spectral, boundary, and Lean 4 checks from the repository root:

```bash
python3 -I code/verify_analytic.py
python3 -I code/verify_spectral_sweep.py
python3 -I code/boundary_scan.py
(cd lean && lake exe cache get && lake build)
(cd lean && lake env lean AxiomsCheck.lean \
  && lake env leanchecker DiracMassDip.Core)
```

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to L. B. Castro, A. S. de Castro, and M. B. Hott, whose exact equal-coupling solution of the modified Pöschl-Teller Dirac well in *Bounded solutions of fermions in the background of mixed vector-scalar Pöschl-Teller-like potentials* [CCH07] is the starting point of the present two-parameter analysis.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, Lean 4 formalization, checks, literature search, refereeing and drafting.

# References {#sec.refs .unnumbered}

**[CCH07]** L. B. Castro, A. S. de Castro, and M. B. Hott, *Bounded solutions of fermions in the background of mixed vector-scalar Pöschl-Teller-like potentials*, EPL **77** (2007), 20009, arXiv:hep-th/0611162.

**[CKN88]** M. G. Calkin, D. Kiang, and Y. Nogami, *Nonlocal separable potential in the one-dimensional Dirac equation*, Phys. Rev. C **38** (1988), 1076-1077, doi:10.1103/PhysRevC.38.1076.

**[CKS95]** F. Cooper, A. Khare, and U. Sukhatme, *Supersymmetry and quantum mechanics*, Phys. Rep. **251** (1995), 267-385, arXiv:hep-th/9405029.

**[Kat95]** T. Kato, *Perturbation Theory for Linear Operators*, Springer, Berlin, 1995, doi:10.1007/978-3-642-66282-9.

**[NT92]** Y. Nogami and F. M. Toyama, *Transparent potential for the one-dimensional Dirac equation*, Phys. Rev. A **45** (1992), 5258-5261, doi:10.1103/PhysRevA.45.5258.

**[RS78]** M. Reed and B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press, New York, 1978.

**[Tha92]** B. Thaller, *The Dirac Equation*, Springer, Berlin, 1992, doi:10.1007/978-3-662-02753-0.
