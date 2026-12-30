# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI)
Priority auditor model family: ChatGPT (OpenAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | `f74ca9a` | Initial formulation, analytic proofs, Lean 4 formalization (`Challenge.lean`), pure-Python verification, figures, and manuscript build. |
| 2026-12-30 | `9b72941` | Round 1 referee revisions (`D(d,d+r)/r` evaluation at $f_r$, open-domain Volterra $|\kappa| < 1/2$ IFT, Weyl compactness, initial $d \in [0, 1]$ decrease, narrowed Lean coverage, updated Figure 2(a), and companion intro fixes). |
| 2026-12-30 | `1548527` | Round 2 referee revisions (fixed-$v$ diving decrease on $[0, 1]$, $C^1$ continued-branch terminology, $v + d > 0$ upper-threshold note, Figure 2(a) label separation, and verification wording). |
| 2026-12-30 | `c073eed` | Round 3 referee polish (Abstract "at least twice", Figure 1 shooting continuation wording, Python module docstrings, and Figure 2(a) red leader adjustment). |
| 2026-12-30 | `eeb470b` | Round 4 referee fixes (exact tolerance/boundary docstring alignment in `code/verify_analytic.py` and `code/boundary_scan.py`, and arrow-free horizontal clearance on Figure 2(a) `>= 7801/490000`). |
| 2026-12-30 | `5f1013d` | Round 5 polish (`paper.md` slope tolerance `2e-45` and `-16.981489` Table 2 rounding, `LICENSE-paper.md` PDF filename fix, and `lean/lake-manifest.json` package name alignment). |
| 2026-12-30 | `4b14283` | Round 6 CFF 1.2.0 schema alignment (`CITATION.cff`) and Round 5 commit recording. |
| 2026-12-30 | `a144fcd` | Layout/prose-bridge, priority-audit header, and build-log path normalization fixes. |
| 2026-12-30 | `5f439cf` | Deduplicated `Table 1:`/`Table 2:` prefixes under Pandoc `: ` captions (`16`-page PDF rebuild). |
| 2026-12-30 | `ad91475` | Added five `statement` layers, two `audio-description` blocks, `\ref{...}` proof anchors, and prerelease metadata alignment. |

## Authorship

- Idea and mathematical direction: Michaël Perreault (ORCID 0009-0003-0017-7658).
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, and `Qwen (Alibaba)`), checked by an independent cross-family referee (`MT-431`).

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Kato-Rellich self-adjointness and Weyl essential spectrum of $H(d, v)$ (`sec.ode-reduction`) | cited ([Tha92], [Kat95]) | Standard operator perturbation and relative-compactness theory on $H^1(\mathbb{R}; \mathbb{C}^2)$ outside Mathlib | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 2.1 (`lem.hardy`, $H_0^1(-1, 1)$ density, Fatou extension, KLMN compactness, ground-state simplicity) | new | Sobolev $H_0^1(-1, 1)$ density and Sturm-Liouville KLMN spectral theory outside Mathlib (Riccati algebraic identity formalized in `hardy_pair`) | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.1 (`thm.pencils`, bijection between bounded Dirac threshold resonances and $B, D$ zero modes, continuous curves $v_{\mathrm{birth}}(d)$ and $v_{\mathrm{dive}}(d)$) | new | $H^2 \cap H_0^1$ contraction regularity and local Lipschitz continuity of spectral infima outside Mathlib (pointwise divided-form identity `dive_strict_order` and completed-square identity `dive_subsoluble_positivity` formalized in Lean 4) | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 3.1 (`lem.riccati`) & Theorem 1.2 (`thm.turns`, initial decrease on $[0, 1]$, large-$d$ Riccati bound, and rational witnesses at $v = 2/5, 20/7$) | new | Trial-function integration by parts on $H_0^1(-1, 1)$ outside Mathlib (Riccati algebraic identities `hardy_pair`, scalar bounds `birth_dive_separation`, and abstract IVT double crossing `reentrant_double_crossing` formalized in Lean 4) | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.3 (`thm.passage`, half-line Volterra Picard $C^1$ regularity on $(-\varepsilon, \varepsilon)$, Wronskian identities, and signed IFT slopes) | new | Rescaled Volterra Picard convergence and ODE differentiation outside Mathlib (determinant-slope algebra `threshold_orientation` formalized in Lean 4) | ChatGPT (OpenAI), Grok (xAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates checked): Castro, de Castro, and Hott (`arXiv:hep-th/0611162`, EPL 77, 2007, 20009); Cooper, Khare, and Sukhatme (`arXiv:hep-th/9405029`, Phys. Rep. 251, 1995); Nogami and Toyama (`doi:10.1103/PhysRevA.45.5258`); Calkin, Kiang, and Nogami (`doi:10.1103/PhysRevC.38.1076`); Thaller (`doi:10.1007/978-3-662-02753-0`); Reed and Simon (`Methods IV`); Kato (`doi:10.1007/978-3-642-66282-9`).
- Scope note: Inspected full proof bodies and intermediate estimates of the equal-coupling reduction in Castro, de Castro, and Hott (2007) and SUSY factorization in Cooper, Khare, and Sukhatme (1995), not merely title/abstract keyword searches.
- Verdict: CLEAR. Castro, de Castro, and Hott solve only the equal-coupling diagonal $v = d$ (where $-u'' - 2d(1+E)\,\mathrm{sech}^2 x\,u = (E^2 - 1)u$ gives discrete points $d = v = n(n+1)/4$ at $E = +1$ and excludes $E = -1$); neither the singular Dirichlet pencils $B(d, v), D(d, v)$ off $v = d$, nor the paired reentrant turns, nor the Volterra passage slopes appear in the audited literature.
