"""Pure-NumPy spectral crosscheck for the 1D massive Dirac mass-dip paper: no scipy dependency.

Compares:
1. Mapped [-1, 1] P1 finite-element pencil eigenvalues of B(d, v) and D(d, v)
   on the even subspace [0, 1] (f'(0) = 0, f(1) = 0, N_half = 180, equivalent to
   N = 360 on (-1, 1)) computed via numpy.linalg.eigvalsh + bisection, against
2. Direct half-line x in [0, 16] classical RK4 shooting of the Dirac ODE
   at E = +1 (P = -1) and E = -1 (P = +1, v > d), across d in [0, 8].
3. Finite-difference verification of the Volterra spectral-passage slope
   dkappa/dv = +/- 2 * int_0^inf sech^2(x) ||psi(x)||^2 dx at E = +1 and E = -1.
"""

import json
import math
from pathlib import Path
import numpy as np


def bisection(fn, lo: float, hi: float, tol: float = 1e-11, max_iter: int = 80) -> float:
    flo = fn(lo)
    fhi = fn(hi)
    if flo * fhi > 0:
        raise ValueError(f"Root not bracketed on [{lo}, {hi}]: f(lo)={flo}, f(hi)={fhi}")
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if hi - lo <= tol:
            return mid
        fmid = fn(mid)
        if fmid == 0.0:
            return mid
        if flo * fmid <= 0.0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return 0.5 * (lo + hi)


def build_fem_matrices(N_half: int = 180):
    """Assemble even-subspace P1 FEM matrices T, W, M on [0, 1] (f'(0)=0, f(1)=0)."""
    t = np.linspace(0.0, 1.0, N_half + 1)
    dt = 1.0 / N_half
    gp = np.array([-math.sqrt(3.0 / 5.0), 0.0, math.sqrt(3.0 / 5.0)])
    gw = np.array([5.0 / 9.0, 8.0 / 9.0, 5.0 / 9.0])

    # Unknowns at nodes 0, 1, ..., N_half - 1 (node N_half fixed to 0)
    n_dof = N_half
    Tmat = np.zeros((n_dof, n_dof))
    Mmat = np.zeros((n_dof, n_dof))
    Wmat = np.zeros((n_dof, n_dof))

    hl = 0.5 * dt
    for i in range(N_half):
        # Local stiffness matrix on [t_i, t_{i+1}]
        for a in range(2):
            ia = i + a
            if ia >= n_dof:
                continue
            for b in range(2):
                ib = i + b
                if ib >= n_dof:
                    continue
                Tmat[ia, ib] += (1.0 if a == b else -1.0) / dt

        tm = 0.5 * (t[i] + t[i + 1])
        for g, wq in zip(gp, gw):
            tq = tm + hl * g
            Wq = 1.0 / (1.0 - tq * tq)
            phi = (0.5 * (1.0 - g), 0.5 * (1.0 + g))
            wt = hl * wq
            for a in range(2):
                ia = i + a
                if ia >= n_dof:
                    continue
                for b in range(2):
                    ib = i + b
                    if ib >= n_dof:
                        continue
                    Mmat[ia, ib] += wt * phi[a] * phi[b]
                    Wmat[ia, ib] += wt * Wq * phi[a] * phi[b]

    L = np.linalg.cholesky(Mmat)
    Linv = np.linalg.inv(L)
    T_std = 0.5 * (Linv @ Tmat @ Linv.T + (Linv @ Tmat @ Linv.T).T)
    W_std = 0.5 * (Linv @ Wmat @ Linv.T + (Linv @ Wmat @ Linv.T).T)
    return T_std, W_std


def solve_pencil_root(T_std, W_std, d: float, kind: str) -> float:
    n = T_std.shape[0]
    I = np.eye(n)

    def lam0(v: float) -> float:
        if kind == "B":
            A = T_std - 2.0 * (v + d) * W_std + (d * d - v * v) * I
        else:
            A = T_std + 2.0 * (v - d) * W_std + (d * d - v * v) * I
        return float(np.linalg.eigvalsh(A)[0])

    lo = 0.0 if kind == "B" else d + 1e-4
    hi = lo + 0.5
    while lam0(hi) > 0.0:
        hi = lo + 2.0 * (hi - lo)
    return bisection(lam0, lo, hi, tol=1e-11)


def precompute_sech2_grid(x0: float, x1: float, steps: int):
    """Precompute sech^2 at step start, midpoint, and end for fast RK4."""
    h = (x1 - x0) / steps
    xs = x0 + h * np.arange(steps)
    xm = xs + 0.5 * h
    xe = xs + h
    return h, 1.0 / np.cosh(xs) ** 2, 1.0 / np.cosh(xm) ** 2, 1.0 / np.cosh(xe) ** 2


_GRID_CACHE = {}


def get_grid(x0: float, x1: float, steps: int):
    key = (x0, x1, steps)
    if key not in _GRID_CACHE:
        _GRID_CACHE[key] = precompute_sech2_grid(x0, x1, steps)
    return _GRID_CACHE[key]


def rk4_dirac_end(x0: float, x1: float, y0_0: float, y0_1: float, E: float, d: float, v: float, steps: int):
    """Fast scalar-unrolled RK4 for the 2-component Dirac ODE."""
    h, s_a, s_m, s_b = get_grid(x0, x1, steps)
    u = y0_0
    w = y0_1
    ep1 = E + 1.0
    em1 = E - 1.0
    vd = v - d
    vp = v + d
    h2 = 0.5 * h
    h6 = h / 6.0
    for i in range(steps):
        sa = s_a[i]
        sm = s_m[i]
        sb = s_b[i]
        a1 = ep1 + vd * sa
        b1 = -(em1 + vp * sa)
        am = ep1 + vd * sm
        bm = -(em1 + vp * sm)
        a2 = ep1 + vd * sb
        b2 = -(em1 + vp * sb)

        k1u = a1 * w
        k1w = b1 * u
        k2u = am * (w + h2 * k1w)
        k2w = bm * (u + h2 * k1u)
        k3u = am * (w + h2 * k2w)
        k3w = bm * (u + h2 * k2u)
        k4u = a2 * (w + h * k3w)
        k4w = b2 * (u + h * k3u)

        u += h6 * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        w += h6 * (k1w + 2.0 * k2w + 2.0 * k3w + k4w)
    return u, w


def rk4_fixed(rhs, x0: float, x1: float, y0: np.ndarray, steps: int = 800) -> np.ndarray:
    """General RK4 helper kept for boundary_scan compatibility."""
    h = (x1 - x0) / steps
    y = y0.astype(np.float64).copy()
    x = x0
    for _ in range(steps):
        k1 = rhs(x, y)
        k2 = rhs(x + 0.5 * h, y + 0.5 * h * k1)
        k3 = rhs(x + 0.5 * h, y + 0.5 * h * k2)
        k4 = rhs(x + h, y + h * k3)
        y += (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        x += h
    return y


def shoot_dirac_thresh(d: float, kind: str, v_guess: float, Xmax: float = 16.0, steps: int = 600, tol: float = 1e-11) -> float:
    """Shoot outward from x=0 (u=0, w=1 for B; u=1, w=0 for D) to x=Xmax."""
    E = 1.0 if kind == "B" else -1.0
    y0_0, y0_1 = (0.0, 1.0) if kind == "B" else (1.0, 0.0)

    def residual(v: float) -> float:
        u_end, w_end = rk4_dirac_end(0.0, Xmax, y0_0, y0_1, E, d, v, steps)
        return w_end if kind == "B" else u_end

    lo = max(0.0 if kind == "B" else d + 1e-4, v_guess - 0.35)
    hi = v_guess + 0.35
    return bisection(residual, lo, hi, tol=tol)


def solve_decaying_kappa_given_v(d: float, v: float, kind: str, Xmax: float = 14.0, steps: int = 800) -> float:
    """Integrate inward from x=Xmax using the decaying (kappa>0) / continued (kappa<0) tail to find kappa(v)."""
    s_sign = 1.0 if kind == "B" else -1.0

    def boundary_res(kappa: float) -> float:
        E = s_sign * math.sqrt(max(0.0, 1.0 - kappa * kappa))
        if kind == "B":
            y0_0, y0_1 = 1.0, -kappa / (1.0 + E)
        else:
            y0_0, y0_1 = -kappa / (1.0 - E), 1.0
        u0, w0 = rk4_dirac_end(Xmax, 0.0, y0_0, y0_1, E, d, v, steps)
        return u0 if kind == "B" else w0

    return bisection(boundary_res, -0.05, 0.05, tol=1e-12)


def volterra_slope_at_threshold(d: float, v_th: float, kind: str, Xmax: float = 16.0, steps: int = 1000) -> float:
    """Compute +/- 2 * int_0^inf sech^2(x) ||psi(x)||^2 dx normalized at +inf."""
    E = 1.0 if kind == "B" else -1.0
    u, w = (1.0, 0.0) if kind == "B" else (0.0, 1.0)
    h, s_a, s_m, s_b = get_grid(Xmax, 0.0, steps)
    ep1 = E + 1.0
    em1 = E - 1.0
    vd = v_th - d
    vp = v_th + d
    h2 = 0.5 * h
    h6 = h / 6.0
    xs = [Xmax]
    norms = [u * u + w * w]
    x = Xmax
    for i in range(steps):
        sa, sm, sb = s_a[i], s_m[i], s_b[i]
        a1, b1 = ep1 + vd * sa, -(em1 + vp * sa)
        am, bm = ep1 + vd * sm, -(em1 + vp * sm)
        a2, b2 = ep1 + vd * sb, -(em1 + vp * sb)
        k1u, k1w = a1 * w, b1 * u
        k2u, k2w = am * (w + h2 * k1w), bm * (u + h2 * k1u)
        k3u, k3w = am * (w + h2 * k2w), bm * (u + h2 * k2u)
        k4u, k4w = a2 * (w + h * k3w), b2 * (u + h * k3u)
        u += h6 * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        w += h6 * (k1w + 2.0 * k2w + 2.0 * k3w + k4w)
        x += h
        xs.append(x)
        norms.append(u * u + w * w)

    xs_arr = np.array(xs[::-1])
    integrand = (1.0 / np.cosh(xs_arr) ** 2) * np.array(norms[::-1])
    trap = getattr(np, "trapezoid", None) or np.trapz
    integral = float(trap(integrand, xs_arr))
    return (2.0 if kind == "B" else -2.0) * integral


def main() -> None:
    print("=== Pure-NumPy Spectral Crosscheck (FEM Pencils vs ODE Shooting & Volterra Slopes) ===")
    T_std, W_std = build_fem_matrices(N_half=180)

    d_birth = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 8.0]
    birth_rows = []
    print("\n--- Birth Threshold Curve v_birth(d) (E = +1, P = -1) ---")
    for d in d_birth:
        vp = solve_pencil_root(T_std, W_std, d, "B")
        vs = shoot_dirac_thresh(d, "B", vp)
        diff = abs(vp - vs)
        assert diff < 2e-3, f"Mismatch at d={d}: {diff}"
        birth_rows.append({"d": d, "v_pencil": vp, "v_shoot": vs, "diff": diff})
        print(f"  d={d:4.2f} | v_pencil={vp:.7f} | v_shoot={vs:.7f} | |diff|={diff:.2e}")

    d_dive = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0]
    dive_rows = []
    print("\n--- Diving Threshold Curve v_dive(d) (E = -1, P = +1, v > d) ---")
    for d in d_dive:
        vp = solve_pencil_root(T_std, W_std, d, "D")
        vs = shoot_dirac_thresh(d, "D", vp)
        diff = abs(vp - vs)
        assert diff < 5e-4, f"Mismatch at d={d}: {diff}"
        dive_rows.append({"d": d, "v_pencil": vp, "v_shoot": vs, "diff": diff})
        print(f"  d={d:4.2f} | v_pencil={vp:.7f} | v_shoot={vs:.7f} | |diff|={diff:.2e}")

    # Dense curve data for plotting (continuation via fast precomputed RK4 shooting)
    d_dense = np.linspace(0.0, 8.0, 81)
    v_birth_dense = []
    vg = birth_rows[0]["v_shoot"]
    for d in d_dense:
        vg = shoot_dirac_thresh(float(d), "B", vg, Xmax=14.0, steps=350, tol=1e-9)
        v_birth_dense.append(vg)
    d_dive_dense = np.linspace(0.0, 5.0, 51)
    v_dive_dense = []
    vg_d = dive_rows[0]["v_shoot"]
    for d in d_dive_dense:
        vg_d = shoot_dirac_thresh(float(d), "D", max(float(d) + 0.05, vg_d), Xmax=14.0, steps=350, tol=1e-9)
        v_dive_dense.append(vg_d)

    # Volterra slope comparison
    print("\n--- Volterra Spectral Passage Slopes (Analytic Formula vs Finite Difference) ---")
    slope_rows = []
    dv = 1e-5
    for d in [0.0, 0.5, 1.0, 2.0]:
        vb = next(r["v_shoot"] for r in birth_rows if r["d"] == d)
        sb_analytic = volterra_slope_at_threshold(d, vb, "B")
        kb_p = solve_decaying_kappa_given_v(d, vb + dv, "B")
        kb_m = solve_decaying_kappa_given_v(d, vb - dv, "B")
        sb_fd = (kb_p - kb_m) / (2.0 * dv)
        assert sb_analytic > 0 and abs(sb_analytic - sb_fd) < 1e-4

        vd = next(r["v_shoot"] for r in dive_rows if r["d"] == d)
        sd_analytic = volterra_slope_at_threshold(d, vd, "D")
        kd_p = solve_decaying_kappa_given_v(d, vd + dv, "D")
        kd_m = solve_decaying_kappa_given_v(d, vd - dv, "D")
        sd_fd = (kd_p - kd_m) / (2.0 * dv)
        assert sd_analytic < 0 and abs(sd_analytic - sd_fd) < 5e-4 * max(1.0, abs(sd_analytic))

        slope_rows.append({
            "d": d,
            "v_birth": vb,
            "birth_slope_analytic": sb_analytic,
            "birth_slope_fd": sb_fd,
            "v_dive": vd,
            "dive_slope_analytic": sd_analytic,
            "dive_slope_fd": sd_fd,
        })
        print(
            f"  d={d:4.2f} | birth slope: analytic={sb_analytic:+.6f}, fd={sb_fd:+.6f} | "
            f"dive slope: analytic={sd_analytic:+.6f}, fd={sd_fd:+.6f}"
        )

    # Witness-slice ground eigenvalues lambda_1(B(d, 2/5)) and lambda_1(D(d, 20/7)) for Figure 2(a)
    n_fem = T_std.shape[0]
    I_fem = np.eye(n_fem)
    d_wit_B = np.linspace(0.0, 8.0, 41)
    lam1_B_wit = [
        float(np.linalg.eigvalsh(T_std - 2.0 * (0.4 + float(d)) * W_std + (float(d) ** 2 - 0.16) * I_fem)[0])
        for d in d_wit_B
    ]
    d_wit_D = np.linspace(0.0, 3.0, 31)
    lam1_D_wit = [
        float(np.linalg.eigvalsh(T_std + 2.0 * (20.0 / 7.0 - float(d)) * W_std + (float(d) ** 2 - (20.0 / 7.0) ** 2) * I_fem)[0])
        for d in d_wit_D
    ]

    out_dir = Path(__file__).resolve().parent.parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    data = {
        "birth_rows": birth_rows,
        "dive_rows": dive_rows,
        "slope_rows": slope_rows,
        "d_dense": d_dense.tolist(),
        "v_birth_dense": v_birth_dense,
        "d_dive_dense": d_dive_dense.tolist(),
        "v_dive_dense": v_dive_dense,
        "d_wit_B": d_wit_B.tolist(),
        "lam1_B_wit": lam1_B_wit,
        "d_wit_D": d_wit_D.tolist(),
        "lam1_D_wit": lam1_D_wit,
    }
    (out_dir / "spectral_sweep_data.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print("\nALL PASS")


if __name__ == "__main__":
    main()
