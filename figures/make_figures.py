#!/usr/bin/env python3
"""Generate publication figures for Paired Reentrant Resonance Turns in the 1D Massive Dirac Heterojunction.
Pure matplotlib + numpy (no scipy).
"""
import json
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.06,
})


def load_data(base_dir: str) -> dict:
    path = os.path.join(base_dir, "results", "spectral_sweep_data.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def make_fig1(base_dir: str, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1), gridspec_kw={"wspace": 0.25})

    d_b = np.array(data["d_dense"])
    v_b = np.array(data["v_birth_dense"])

    # Panel (a): Birth threshold v_birth(d) with v = 2/5 witness
    ax1.plot(d_b, v_b, color="#1f5a8a", lw=2.0, label=r"$v_{\mathrm{birth}}(d)$ ($E=+1, P=-1$)")
    d_line = np.linspace(0.0, 4.8, 100)
    ax1.plot(d_line, d_line, color="#64748b", lw=1.1, ls=":", label=r"Soluble line $v = d$")
    ax1.axhline(0.4, color="#b45309", lw=1.3, ls="--", label=r"Witness $v = 2/5$")
    ax1.fill_between(d_b, v_b, 0.4, where=(v_b < 0.4), color="#1f5a8a", alpha=0.14)

    # Highlight d=0, 0.5, 1, 8
    pts_b = [(0.0, v_b[0]), (1.0, float(np.interp(1.0, d_b, v_b))), (8.0, v_b[-1])]
    ax1.scatter([p[0] for p in pts_b], [p[1] for p in pts_b], color="#1f5a8a", s=34, zorder=5)
    ax1.scatter([0.5], [0.5], color="#0f766e", marker="D", s=36, zorder=6, label=r"Soluble $(1/2, 1/2)$")

    ax1.annotate(r"$d=0$ ($>2/5$)", xy=(0.0, v_b[0]), xytext=(0.45, 1.35),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.9), fontsize=8.0, color="#1f5a8a")
    ax1.annotate(r"$d=1$ ($<2/5$)", xy=(1.0, pts_b[1][1]), xytext=(1.5, 0.08),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.9), fontsize=8.0, color="#1f5a8a")
    ax1.annotate(r"$d=8$ ($>2/5$)", xy=(8.0, v_b[-1]), xytext=(5.6, 3.85),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.9), fontsize=8.0, color="#1f5a8a")

    ax1.set_xlim(-0.2, 8.3)
    ax1.set_ylim(-0.05, 4.75)
    ax1.set_xlabel(r"Mass-dip depth $d$")
    ax1.set_ylabel(r"Electrostatic depth $v$")
    ax1.set_title(r"(a) Birth threshold curve $v_{\mathrm{birth}}(d)$")
    ax1.legend(loc="lower right", bbox_to_anchor=(0.99, 0.11), fontsize=7.3, frameon=True, framealpha=0.94)
    ax1.grid(alpha=0.22, lw=0.5)

    # Panel (b): Diving threshold v_dive(d) with v = 20/7 witness
    d_d = np.array(data["d_dive_dense"])
    v_d = np.array(data["v_dive_dense"])

    ax2.fill_between(d_d, 0.0, d_d, color="#64748b", alpha=0.14, label=r"Excluded region $v \leq d$")
    ax2.plot(d_d, d_d, color="#475569", lw=1.2, ls="-.")
    ax2.plot(d_d, v_d, color="#b91c1c", lw=2.0, label=r"$v_{\mathrm{dive}}(d)$ ($E=-1, P=+1$)")
    ax2.axhline(20.0 / 7.0, color="#b45309", lw=1.3, ls="--", label=r"Witness $v = 20/7$")
    ax2.fill_between(d_d, v_d, 20.0 / 7.0, where=(v_d < 20.0 / 7.0), color="#b91c1c", alpha=0.14)

    pts_d = [(0.0, v_d[0]), (1.0, float(np.interp(1.0, d_d, v_d))), (3.0, float(np.interp(3.0, d_d, v_d)))]
    ax2.scatter([p[0] for p in pts_d], [p[1] for p in pts_d], color="#b91c1c", s=34, zorder=5)
    ax2.scatter([3.0], [3.0], color="#475569", marker="^", s=36, zorder=6)

    ax2.annotate(r"$d=0$ ($>20/7$)", xy=(0.0, v_d[0]), xytext=(0.4, 3.65),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=0.9), fontsize=8.0, color="#b91c1c")
    ax2.annotate(r"$d=1$ ($<20/7$)", xy=(1.0, pts_d[1][1]), xytext=(1.15, 2.20),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=0.9), fontsize=8.0, color="#b91c1c")
    ax2.annotate(r"$v_{\mathrm{dive}}(3) > 3 > 20/7$", xy=(3.0, 3.0), xytext=(3.15, 2.15),
                 arrowprops=dict(arrowstyle="->", color="#475569", lw=0.9), fontsize=8.0, color="#475569")

    ax2.set_xlim(-0.15, 5.15)
    ax2.set_ylim(0.0, 5.4)
    ax2.set_xlabel(r"Mass-dip depth $d$")
    ax2.set_ylabel(r"Electrostatic depth $v$")
    ax2.set_title(r"(b) Supercritical diving curve $v_{\mathrm{dive}}(d)$")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94)
    ax2.grid(alpha=0.22, lw=0.5)

    out_pdf = os.path.join(base_dir, "figures", "fig1_threshold_curves_reentrant_turns.pdf")
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_pdf}")


def make_fig2(base_dir: str, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.9), gridspec_kw={"wspace": 0.26})

    # Panel (a): Continuous FEM ground eigenvalues along v = 2/5 and v = 20/7 plus one-sided rational witnesses
    ax1.axhline(0.0, color="#475569", lw=0.9, ls=":")
    d_wb = np.array(data["d_wit_B"])
    l_wb = np.array(data["lam1_B_wit"])
    d_wd = np.array(data["d_wit_D"])
    l_wd = np.array(data["lam1_D_wit"])

    ax1.plot(d_wb, l_wb, "-", color="#1f5a8a", lw=1.8,
             label=r"$\lambda_1(B(d, 2/5))$ (FEM)")
    ax1.plot(d_wd, l_wd, "--", color="#b91c1c", lw=1.8,
             label=r"$\lambda_1(D(d, 20/7))$ (FEM)")

    # One-sided witness markers (upward triangles = lower bounds, downward triangles = upper bounds)
    ax1.scatter([0.0, 8.0], [1.0 / 25.0, 633.0 / 20.0], color="#1f5a8a", marker="^", s=46, zorder=6,
                label=r"Exact rational lower / upper bounds")
    ax1.scatter([1.0], [-4.0 / 25.0], color="#1f5a8a", marker="v", s=46, zorder=6)
    ax1.scatter([0.0], [7801.0 / 490000.0], color="#b91c1c", marker="^", s=46, zorder=6)
    ax1.scatter([1.0], [-1.0 / 49.0], color="#b91c1c", marker="v", s=46, zorder=6)

    ax1.axvline(0.0, color="#cbd5e1", lw=0.7, zorder=1)
    ax1.annotate(r"$\geq 1/25$", xy=(0.0, 0.04), xytext=(-1.75, 0.22),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.8), fontsize=8.0, color="#1f5a8a")
    ax1.annotate(r"$\leq -4/25$", xy=(1.0, -0.16), xytext=(2.1, -0.42),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.8), fontsize=8.0, color="#1f5a8a")
    ax1.annotate(r"$\geq 633/20$", xy=(8.0, 31.65), xytext=(6.0, 14.0),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.8), fontsize=8.0, color="#1f5a8a")
    ax1.text(-0.22, 0.01592, r"$\geq 7801/490000$", ha="right", va="center",
             fontsize=7.5, color="#b91c1c")
    ax1.annotate(r"$\leq -1/49$", xy=(1.0, -1.0 / 49.0), xytext=(2.3, -0.055),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=0.8), fontsize=8.0, color="#b91c1c")

    ax1.set_yscale("symlog", linthresh=0.1)
    ax1.set_yticks([-0.2, 0.0, 0.1, 1.0, 10.0, 100.0])
    ax1.set_xlim(-3.55, 8.5)
    ax1.set_ylim(-0.8, 350.0)
    ax1.set_xlabel(r"Mass-dip depth $d$")
    ax1.set_ylabel(r"Ground eigenvalue & witness bound (symlog)")
    ax1.set_title(r"(a) Witness slices and exact rational bounds")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=7.6)
    ax1.grid(alpha=0.22, lw=0.5)

    # Panel (b): Volterra determinant slopes dkappa/dv at E = +1 and E = -1
    srows = data["slope_rows"]
    ds_s = np.array([r["d"] for r in srows])
    sb_an = np.array([r["birth_slope_analytic"] for r in srows])
    sb_fd = np.array([r["birth_slope_fd"] for r in srows])
    sd_an = np.array([r["dive_slope_analytic"] for r in srows])
    sd_fd = np.array([r["dive_slope_fd"] for r in srows])

    ax2.axhline(0.0, color="#475569", lw=0.9, ls=":")
    ax2.plot(ds_s, sb_an, "-", color="#1f5a8a", lw=1.8, label=r"$+2 I_+$ at $E=+1$ (analytic)")
    ax2.plot(ds_s, sb_fd, "o", color="#1f5a8a", ms=6.0, mfc="white", mew=1.4, label=r"FD $d\kappa/dv$ ($E=+1$)")
    ax2.plot(ds_s, sd_an, "--", color="#b91c1c", lw=1.8, label=r"$-2 I_-$ at $E=-1$ (analytic)")
    ax2.plot(ds_s, sd_fd, "s", color="#b91c1c", ms=5.5, mfc="white", mew=1.4, label=r"FD $d\kappa/dv$ ($E=-1$)")
    ax2.scatter([0.5], [14.0 / 15.0], color="#0f766e", marker="D", s=34, zorder=6, label=r"Exact $14/15$ at $d=1/2$")

    ax2.set_yscale("symlog", linthresh=1.0)
    ax2.set_xlim(-0.1, 2.15)
    ax2.set_ylim(-30.0, 3.0)
    ax2.set_xlabel(r"Mass-dip depth $d$")
    ax2.set_ylabel(r"Threshold slope $d\kappa / dv$ (symlog)")
    ax2.set_title(r"(b) Half-line Volterra passage slopes")
    ax2.legend(loc="center right", bbox_to_anchor=(0.98, 0.44), frameon=True, framealpha=0.94, ncol=1, fontsize=7.6)
    ax2.grid(alpha=0.22, lw=0.5)

    out_pdf = os.path.join(base_dir, "figures", "fig2_volterra_passage_and_witnesses.pdf")
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_pdf}")


def main() -> None:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = load_data(base_dir)
    make_fig1(base_dir, data)
    make_fig2(base_dir, data)


if __name__ == "__main__":
    main()
