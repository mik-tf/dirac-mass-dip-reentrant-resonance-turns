#!/usr/bin/env python3
"""Generate companion introduction figure for the 1D massive Dirac mass-dip heterojunction. Pure matplotlib + numpy."""
import json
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


def main() -> None:
    intro_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    base_dir = os.path.dirname(intro_dir)
    data_path = os.path.join(base_dir, "results", "spectral_sweep_data.json")
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8), gridspec_kw={"wspace": 0.28})

    # Panel (a): Spatial profile of mass dip M(x) = 1 - d sech^2 x and electrostatic well -v sech^2 x
    x = np.linspace(-4.0, 4.0, 300)
    sech2 = 1.0 / np.cosh(x) ** 2
    ax1.plot(x, 1.0 - 1.25 * sech2, color="#0f766e", lw=2.0, label=r"Effective mass $M(x) = 1 - 1.25\,\mathrm{sech}^2 x$")
    ax1.plot(x, -0.8 * sech2, color="#1f5a8a", lw=1.8, ls="--", label=r"Electrostatic well $V(x) = -0.8\,\mathrm{sech}^2 x$")
    ax1.axhline(0.0, color="#64748b", lw=0.8, ls=":")
    ax1.axhline(1.0, color="#0f766e", lw=0.7, ls=":")
    ax1.set_xlim(-3.8, 3.8)
    ax1.set_ylim(-1.45, 1.25)
    ax1.set_xlabel(r"Position $x$")
    ax1.set_ylabel(r"Potential / Mass profile")
    ax1.set_title(r"(a) Heterojunction mass dip and electric well")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94)
    ax1.grid(alpha=0.22, lw=0.5)

    # Panel (b): Both reentrant threshold curves on the same (d, v) plane
    d_b = np.array(data["d_dense"])
    v_b = np.array(data["v_birth_dense"])
    d_d = np.array(data["d_dive_dense"])
    v_d = np.array(data["v_dive_dense"])
    mask_b = d_b <= 5.0

    ax2.plot(d_b[mask_b], v_b[mask_b], color="#1f5a8a", lw=2.0, label=r"Birth $v_{\mathrm{birth}}(d)$ ($E=+1$)")
    ax2.plot(d_d, v_d, color="#b91c1c", lw=2.0, label=r"Diving $v_{\mathrm{dive}}(d)$ ($E=-1$)")
    ax2.plot(d_d, d_d, color="#64748b", lw=1.1, ls=":", label=r"Soluble line $v = d$")
    ax2.fill_between(d_d, 0.0, d_d, color="#64748b", alpha=0.10)

    # Mark minima visually
    idx_b = int(np.argmin(v_b[mask_b]))
    idx_d = int(np.argmin(v_d))
    ax2.scatter([d_b[idx_b]], [v_b[idx_b]], color="#1f5a8a", s=38, zorder=5)
    ax2.scatter([d_d[idx_d]], [v_d[idx_d]], color="#b91c1c", s=38, zorder=5)
    ax2.annotate("Birth turn", xy=(d_b[idx_b], v_b[idx_b]), xytext=(1.6, 0.9),
                 arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.9), fontsize=8.2, color="#1f5a8a")
    ax2.annotate("Diving turn", xy=(d_d[idx_d], v_d[idx_d]), xytext=(0.3, 2.05),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=0.9), fontsize=8.2, color="#b91c1c")

    ax2.set_xlim(0.0, 5.0)
    ax2.set_ylim(0.0, 5.2)
    ax2.set_xlabel(r"Mass-dip depth $d$")
    ax2.set_ylabel(r"Electrostatic depth $v$")
    ax2.set_title(r"(b) Paired reentrant threshold turns")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.94)
    ax2.grid(alpha=0.22, lw=0.5)

    out_pdf = os.path.join(intro_dir, "figures", "fig1_dirac_turns_intro.pdf")
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_pdf}")


if __name__ == "__main__":
    main()
