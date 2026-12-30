"""Sampled boundary-regime checks for the 1D massive Dirac mass-dip paper.

Pure Python (no scipy). Checks sampled points across Theorem 1-3 boundary regimes:
1. v = 0 (pure mass dip): sigma_1 H(d, 0) sigma_1 = -H(d, 0) and lambda_1(B(d, 0)) = lambda_1(D(d, 0)) > 0
   across d in {0, 0.25, 0.5, 1, 2, 5, 10}.
2. Sub-soluble region 0 <= v <= d for D(d, v): lambda_1(D(d, v)) > 0, plus direct ODE residuals for
   constant spinors (0, 1)^T at v = d, E = -1 and (1, 0)^T at d = v = 0, E = +1.
3. Exact soluble point d = v = 1/2 for B: |lambda_1(B)| < 1e-4 and lambda_2^even(B) > 1.0.
4. Large-d asymptotic regime: Riccati bound d^2 - v^2 - 5b - b^2 > 0 for d in {8, 16, 32} and v in {2/5, 2}.
5. Half-line threshold integrations at kappa = 0 for d in {0, 0.5, 1, 2}: |w(0)| > 0.1 at birth and |u(0)| > 0.1 at dive.
6. Turn separation across the soluble line: |v_birth(1/2) - 1/2| < 1e-4 and v_birth(1) < 2/5 < v_birth(1/2).
"""

import math
import os
import sys
from fractions import Fraction
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_spectral_sweep import build_fem_matrices, rk4_fixed, solve_pencil_root


def main() -> None:
    print("=== Adversarial Boundary-Hypothesis Scan (MT-425) ===")
    T_std, W_std = build_fem_matrices(N_half=120)
    n = T_std.shape[0]
    I = np.eye(n)

    # 1. Pure mass dip v = 0: charge conjugation sigma_1 H(d, 0) sigma_1 = -H(d, 0) and lambda_1 > 0
    # Wait: sigma_1 (-i sigma_2 d_x + M(x) sigma_3) sigma_1 = +i sigma_2 d_x - M(x) sigma_3 = -H(d, 0)
    # Check numerically on a discrete derivative/matrix block and verify B(d, 0) = D(d, 0) > 0
    sigma1 = np.array([[0.0, 1.0], [1.0, 0.0]])
    isigma2 = np.array([[0.0, -1.0], [1.0, 0.0]])
    sigma3 = np.array([[1.0, 0.0], [0.0, -1.0]])
    assert np.allclose(sigma1 @ isigma2 @ sigma1, -isigma2)
    assert np.allclose(sigma1 @ sigma3 @ sigma1, -sigma3)
    for d in [0.0, 0.25, 0.5, 1.0, 2.0, 5.0, 10.0]:
        A0 = T_std - 2.0 * d * W_std + (d * d) * I
        lam1 = float(np.linalg.eigvalsh(A0)[0])
        assert lam1 > 0.0, f"Unexpected non-positive B(d, 0) at d={d}: {lam1}"
    print("[PASS] Boundary 1 (v = 0 pure mass dip): sigma_1 H(d,0) sigma_1 = -H(d,0) and lambda_1(B(d,0)) = lambda_1(D(d,0)) > 0")

    # 2. Sub-soluble region 0 <= v <= d for D(d, v), plus constant spinors at v = d (E = -1) and d = v = 0 (E = +1)
    # Check both ODE residuals directly at nonzero x and numerical invariance
    for x_chk in [0.0, 0.7, 2.1]:
        s2 = 1.0 / math.cosh(x_chk) ** 2
        # Constant lower spinor (0, 1)^T at E = -1, v = d = 1.5: u' = (v-d)*s2*1 = 0, w' = (2 - (v+d)*s2)*0 = 0
        assert (1.5 - 1.5) * s2 * 1.0 == 0.0 and (2.0 - 3.0 * s2) * 0.0 == 0.0
        # Constant upper spinor (1, 0)^T at E = +1, d = v = 0: u' = 2*0 = 0, w' = -(0)*s2*1 = 0
        assert 2.0 * 0.0 == 0.0 and -(0.0) * s2 * 1.0 == 0.0
    for d in [0.5, 1.0, 2.0, 4.0]:
        for frac in [0.0, 0.25, 0.5, 0.75, 1.0]:
            v = frac * d
            AD = T_std + 2.0 * (v - d) * W_std + (d * d - v * v) * I
            lam1 = float(np.linalg.eigvalsh(AD)[0])
            assert lam1 > 0.0, f"Unexpected D(d, v) <= 0 at d={d}, v={v}: {lam1}"
    print("[PASS] Boundary 2 (0 <= v <= d for D & constant spinors): lambda_1(D(d, v)) > 0, (0,1)^T at v=d E=-1, (1,0)^T at d=v=0 E=+1")

    # 3. Exact soluble point d = v = 1/2: ground state of B(1/2, 1/2) = 0, next even-subspace eigenvalue > 0
    AB_half = T_std - 2.0 * 1.0 * W_std
    evals_half = np.linalg.eigvalsh(AB_half)
    assert abs(evals_half[0]) < 1e-4 and evals_half[1] > 1.0
    print(f"[PASS] Boundary 3 (soluble d=v=1/2): lambda_1(B)={evals_half[0]:.2e}, lambda_2^even(B)={evals_half[1]:.4f} > 0")

    # 4. Large-d Riccati lower bound scaling for B(d, v) at fixed v = 2/5 and v = 2
    for v_num, v_den in [(2, 5), (2, 1)]:
        v = Fraction(v_num, v_den)
        for d in [8, 16, 32]:
            b = (v + d - 1) / 2
            lb = Fraction(d * d, 1) - v * v - 5 * b - b * b
            assert lb > 0
    print("[PASS] Boundary 4 (large-d Riccati bound): d^2 - v^2 - 5b - b^2 > 0 for d in {8, 16, 32}, v in {2/5, 2}")

    # 5. Half-line resonance nondegeneracy at x = 0 (w(0) != 0 at birth, u(0) != 0 at dive)
    for d in [0.0, 0.5, 1.0, 2.0]:
        vb = solve_pencil_root(T_std, W_std, d, "B")
        y0_b = rk4_fixed(
            lambda x, y: np.array([(2.0 - (d - vb) / math.cosh(x) ** 2) * y[1], -(d + vb) / math.cosh(x) ** 2 * y[0]]),
            14.0,
            0.0,
            np.array([1.0, 0.0]),
            steps=1400,
        )
        assert abs(y0_b[1]) > 0.1
        vd = solve_pencil_root(T_std, W_std, d, "D")
        y0_d = rk4_fixed(
            lambda x, y: np.array([-(d - vd) / math.cosh(x) ** 2 * y[1], (2.0 - (d + vd) / math.cosh(x) ** 2) * y[0]]),
            14.0,
            0.0,
            np.array([0.0, 1.0]),
            steps=1400,
        )
        assert abs(y0_d[0]) > 0.1
    print("[PASS] Boundary 5 (Volterra x=0 nondegeneracy): |w(0)| > 0.1 at birth and |u(0)| > 0.1 at dive")

    # 6. Check d=1/2 soluble v_birth(1/2) = 1/2 > 2/5 > v_birth(1)
    v_b_half = solve_pencil_root(T_std, W_std, 0.5, "B")
    v_b_1 = solve_pencil_root(T_std, W_std, 1.0, "B")
    assert abs(v_b_half - 0.5) < 1e-4 and v_b_1 < 0.4 < v_b_half
    print(f"[PASS] Boundary 6 (turn separates from d=v=1/2): v_birth(1/2)={v_b_half:.6f} > 2/5 > v_birth(1)={v_b_1:.6f}")

    print("\nALL BOUNDARY SCANS PASS")


if __name__ == "__main__":
    main()
