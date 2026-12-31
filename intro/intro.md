---
title: "Why Deepening a Smooth Mass Dip First Lowers and Then Raises Threshold Traps in a 1D Pöschl-Teller Dirac Well"
author: "Michaël Perreault"
description: "A plain-English companion to the singular Dirichlet pencil proof of paired reentrant resonance turns in the 1D massive Dirac mass-dip and electrostatic heterojunction."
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
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** In a one-dimensional relativistic quantum wire, a particle governed by the massive Dirac equation feels both a localized mass dip and an electrostatic potential well. Deepening the electrostatic well captures bound states from the upper continuum and pushes states downward until they dive into the lower continuum. One might expect that carving a local dip in the particle's mass would uniformly make trapping easier. Instead, both the birth threshold and the supercritical diving threshold initially drop and then turn back upward as the mass dip deepens. This companion article explains how a change of coordinates turns both thresholds into elementary Sturm-Liouville problems and why exact rational test cases prove the double turn. It accompanies the research paper *Paired Reentrant Resonance Turns in the 1D Massive Dirac Mass-Dip and Electrostatic Heterojunction*.

**Keywords.** Dirac equation, mass dip, supercritical diving, threshold resonance, reentrant bound states, Lean 4.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822308](https://doi.org/10.5281/zenodo.25822308). Preprint. CC BY 4.0.*

A relativistic fermion moving along a line satisfies the one-dimensional massive Dirac equation $H(d, v)\psi = E\psi$, where $E \in (-1, 1)$ is the spectral gap between the lower Dirac sea $(-\infty, -1]$ and the upper electron continuum $[1, \infty)$ [Tha92]. When a localized heterojunction reduces the effective mass near the origin via $M(x) = 1 - d\,\mathrm{sech}^2 x$ while an attractive electrostatic well $V(x) = -v\,\mathrm{sech}^2 x$ pulls energy levels downward, two critical events govern the threshold behavior: the birth curve $v_{\mathrm{birth}}(d)$, where a $P = -1$ state enters the spectral gap from $E = +1$, and the supercritical diving curve $v_{\mathrm{dive}}(d)$, where a $P = +1$ state exits the gap into the lower continuum at $E = -1$.

# Competing effects of a mass dip {#sec.competing}

At zero mass dip ($d = 0$), a pure electrostatic well must overcome the rest-mass gap to pull a state into $(-1, 1)$ at $v_{\mathrm{birth}}(0)$ or push it down to $E = -1$ at $v_{\mathrm{dive}}(0)$. Carving a shallow mass dip ($d \in [0, 1]$) reduces the effective mass near $x = 0$, lowering both $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$ initially. Yet at larger $d$, the transformed birth problem acquires a positive $d^2$ term that forces $v_{\mathrm{birth}}(d)$ upward, while the supercritical diving condition $v > d$ directly forces $v_{\mathrm{dive}}(d)$ upward.

![Spatial profiles of the mass dip and electrostatic well together with the paired reentrant threshold curves. Panel (a) displays the effective mass profile $M(x) = 1 - 1.25\,\mathrm{sech}^2 x$ (solid teal) alongside the electrostatic well $V(x) = -0.8\,\mathrm{sech}^2 x$ (dashed blue). Panel (b) plots the birth threshold $v_{\mathrm{birth}}(d)$ at $E = +1$ (solid blue) and the supercritical diving threshold $v_{\mathrm{dive}}(d)$ at $E = -1$ (solid red) relative to the soluble line $v = d$ (dotted gray), highlighting the interior minimum of each curve.](figures/fig1_dirac_turns_intro.pdf)

Previously, Castro, de Castro, and Hott [CCH07] obtained closed-form threshold points $d = v = n(n+1)/4$ along the special equal-coupling line $v = d$. Because that diagonal slice meets $v_{\mathrm{birth}}(1/2) = 1/2$ at a single point and misses $v_{\mathrm{dive}}(d) > d$ completely, solving $v = d$ does not reveal the nonmonotonic turns of either curve.

# Compactifying the line into two singular pencils {#sec.pencils-intro}

Replacing position $x \in \mathbb{R}$ by $t = \tanh x \in (-1, 1)$ maps the entire infinite line onto a finite interval with singular weight $W(t) = (1 - t^2)^{-1}$. Bounded half-bound resonances at $E = +1$ ($v + d > 0$) and $E = -1$ ($v > d$) then correspond to zero eigenvalues of two self-adjoint Dirichlet operators on $(-1, 1)$, with the ground states selecting $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$:

$$B(d, v) = -\partial_t^2 - 2(v + d)W + d^2 - v^2, \qquad D(d, v) = -\partial_t^2 + 2(v - d)W + d^2 - v^2.$$

Here $B$ governs the odd-upper / even-lower birth curve ($P = -1$) at $E = +1$ and is strictly decreasing in $v$, while $D$ governs the even-upper / odd-lower diving curve ($P = +1$) at $E = -1$. After dividing $D(d, d+r)$ by $r = v - d > 0$, the rescaled operator is strictly decreasing in $r$, guaranteeing unique continuous threshold curves $v_{\mathrm{birth}}(d) > 0$ and $v_{\mathrm{dive}}(d) > d$.

# Rational witnesses and Lean 4 checks {#sec.witnesses-intro}

Rather than tracking threshold curves numerically across shooting grids, explicit rational witnesses settle nonmonotonicity analytically. At $v = 2/5$, an exact Hardy inequality forces the ground eigenvalue of $B(0, 2/5)$ to be at least $1/25 > 0$, the normalized polynomial $f_1(t) = \sqrt{15/16}(1 - t^2)$ forces the ground level of $B(1, 2/5)$ to be at most $-4/25 < 0$, and a Riccati factorization forces $B(8, 2/5)$ to be at least $633/20 > 0$. Likewise, at $v = 20/7$, $D(0, 20/7)$ exceeds $7801/490000 > 0$, $f_1$ pushes $D(1, 20/7)$ to at most $-1/49 < 0$, and at $d = 3$ the domain constraint $v > d$ forces $v_{\mathrm{dive}}(3) > 3 > 20/7$. Half-line Volterra determinant identities confirm that $v_{\mathrm{birth}}$ marks entry into the spectral gap while $v_{\mathrm{dive}}$ marks exit into the lower continuum, and the core algebraic identities, rational inequalities, divided-form differences, slope algebra, and intermediate-value deductions are verified in Lean 4.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to L. B. Castro, A. S. de Castro, and M. B. Hott, whose equal-coupling study of the modified Pöschl-Teller Dirac well led us to the independent-depth problem on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

The full argument, including every theorem, Lean 4 formalization, and pure-Python verification suite, is given in the accompanying research paper *Paired Reentrant Resonance Turns in the 1D Massive Dirac Mass-Dip and Electrostatic Heterojunction*.

# References {#sec.refs .unnumbered}

**[CCH07]** L. B. Castro, A. S. de Castro, and M. B. Hott, *Bounded solutions of fermions in the background of mixed vector-scalar Pöschl-Teller-like potentials*, EPL **77** (2007), 20009, arXiv:hep-th/0611162.

**[Tha92]** B. Thaller, *The Dirac Equation*, Springer, Berlin, 1992, doi:10.1007/978-3-662-02753-0.
