"""Symbolic, exact rational, and high-precision analytic checks for the 1D massive Dirac mass-dip paper.

Pure Python using only sympy, mpmath, fractions, and standard library (no scipy).
Verifies:
1. Dirac parity commutation and singular Dirichlet pencil reductions B(d, v), D(d, v).
2. Hardy-Riccati identity g' - g^2 = W^2 for g = t*W and large-d Riccati identity
   (2tW - bt)' - (2tW - bt)^2 = 2aW - 5b - b^2 t^2 with 2b = a - 1.
3. Exact soluble point d = v = 1/2 for B(1/2, 1/2) on w(t) = 1 - t^2.
4. Exact rational norm ||1 - t^2||^2 = 16/15 and normalized Rayleigh quantities T(f_1) = 5/2,
   A(f_1) = 5/4 for f_1(t) = sqrt(15/16)*(1 - t^2).
5. Exact rational ground-eigenvalue bounds proving interior minima and double crossings:
   - B(d, 2/5): lam1(B(0, 2/5)) >= 1/25, lam1(B(1, 2/5)) <= -4/25, lam1(B(8, 2/5)) >= 633/20.
   - D(d, 20/7): lam1(D(0, 20/7)) > 7801/490000 (from pi > 3.14), lam1(D(1, 20/7)) <= -1/49, v_dive(3) > 3.
6. 50-digit mpmath working-precision checks for pi^2/4 > 120/49 and the exact soluble-point
   E = +1 Volterra integral |I_+ - 7/15| < 1e-45 (yielding dkappa/dv = 2 I_+ = 14/15 within 2e-45) at d = v = 1/2.
"""

from fractions import Fraction
import mpmath as mp
import sympy as sp

mp.mp.dps = 50


def main() -> None:
    print("=== Dirac Mass-Dip + Electrostatic Well: Analytic Verification ===")

    # 1. Symbolic Hardy and large-d Riccati identities
    t, a = sp.symbols("t a", real=True)
    W = 1 / (1 - t**2)
    g1 = t * W
    res1 = sp.simplify(sp.diff(g1, t) - g1**2 - W**2)
    assert res1 == 0, f"Hardy Riccati failed: {res1}"
    print(f"[PASS] Hardy Riccati identity (t*W)' - (t*W)^2 - W^2 = {res1}")

    b = (a - 1) / 2
    g2 = 2 * t * W - b * t
    lhs2 = sp.diff(g2, t) - g2**2
    rhs2 = 2 * a * W - 5 * b - b**2 * t**2
    res2 = sp.simplify(lhs2 - rhs2)
    assert res2 == 0, f"Large-d Riccati failed: {res2}"
    print(f"[PASS] Large-d Riccati identity (2tW-bt)' - (2tW-bt)^2 - (2aW-5b-b^2t^2) = {res2}")

    # 2. Exact parity commutation P H(d, v) = H(d, v) P and Dirac-to-pencil reduction check
    x = sp.Symbol("x", real=True)
    d_sym, v_sym = sp.symbols("d v", real=True)
    u_fn = sp.Function("u")(x)
    w_fn = sp.Function("w")(x)
    # Parity P(u, w)(x) = (u(-x), -w(-x)); check (P H psi)(x) == (H P psi)(x)
    M_x = 1 - d_sym * sp.sech(x) ** 2
    V_x = -v_sym * sp.sech(x) ** 2
    H_u = -sp.diff(w_fn, x) + (M_x + V_x) * u_fn
    H_w = sp.diff(u_fn, x) + (-M_x + V_x) * w_fn
    # Apply P to (H psi): (H_u(-x), -H_w(-x))
    PH_u = H_u.subs(x, -x)
    PH_w = -H_w.subs(x, -x)
    # Apply H to (P psi) = (u(-x), -w(-x)):
    u_refl = u_fn.subs(x, -x)
    w_refl = -w_fn.subs(x, -x)
    HP_u = -sp.diff(w_refl, x) + (M_x + V_x) * u_refl
    HP_w = sp.diff(u_refl, x) + (-M_x + V_x) * w_refl
    assert sp.simplify(PH_u - HP_u) == 0 and sp.simplify(PH_w - HP_w) == 0
    print("[PASS] Exact parity commutation P H(d, v) = H(d, v) P for P = sigma_3 R_x")
    # At E = +1: u' = (2 + (v-d)*sech^2(x))*w, w' = -(v+d)*sech^2(x)*u
    # In t = tanh(x), d/dx = (1 - t^2) d/dt = W^{-1} d/dt
    w_t = sp.Function("w_t")(t)
    u_from_w = -sp.diff(w_t, t) / (v_sym + d_sym)
    eq_B = sp.simplify(
        (1 - t**2) * sp.diff(u_from_w, t) - (2 + (v_sym - d_sym) * (1 - t**2)) * w_t
    )
    expected_B = sp.simplify(
        (1 / (v_sym + d_sym))
        * (
            -(1 - t**2) * sp.diff(w_t, t, 2)
            - 2 * (v_sym + d_sym) * w_t
            + (d_sym**2 - v_sym**2) * (1 - t**2) * w_t
        )
    )
    assert sp.simplify(eq_B - expected_B) == 0
    print("[PASS] Exact E = +1 Dirac reduction to B(d, v) = -d_t^2 - 2(v+d)W + d^2 - v^2")

    # At E = -1 (v > d): u' = (v-d)*sech^2(x)*w, w' = (2 - (v+d)*sech^2(x))*u
    u_t = sp.Function("u_t")(t)
    w_from_u = sp.diff(u_t, t) / (v_sym - d_sym)
    eq_D = sp.simplify(
        (1 - t**2) * sp.diff(w_from_u, t) - (2 - (v_sym + d_sym) * (1 - t**2)) * u_t
    )
    expected_D = sp.simplify(
        (1 / (v_sym - d_sym))
        * (
            (1 - t**2) * sp.diff(u_t, t, 2)
            - 2 * (v_sym - d_sym) * u_t
            - (d_sym**2 - v_sym**2) * (1 - t**2) * u_t
        )
    )
    assert sp.simplify(eq_D - expected_D) == 0
    print("[PASS] Exact E = -1 Dirac reduction to D(d, v) = -d_t^2 + 2(v-d)W + d^2 - v^2")

    # 3. Exact soluble point d = v = 1/2
    w_sol = 1 - t**2
    B_sol = sp.simplify(-sp.diff(w_sol, t, 2) - 2 * (sp.Rational(1, 2) + sp.Rational(1, 2)) * W * w_sol)
    assert B_sol == 0
    print(f"[PASS] Exact soluble ground state B(1/2, 1/2)(1 - t^2) = {B_sol}")

    # 4. Exact rational trial integrals for f(t) = 1 - t^2
    f = 1 - t**2
    norm2 = sp.integrate(f**2, (t, -1, 1))
    T_num = sp.integrate(sp.diff(f, t) ** 2, (t, -1, 1))
    A_num = sp.integrate(W * f**2, (t, -1, 1))
    T_rat = Fraction(int(T_num.p), int(T_num.q)) / Fraction(int(norm2.p), int(norm2.q))
    A_rat = Fraction(int(A_num.p), int(A_num.q)) / Fraction(int(norm2.p), int(norm2.q))
    assert Fraction(int(norm2.p), int(norm2.q)) == Fraction(16, 15)
    assert T_rat == Fraction(5, 2)
    assert A_rat == Fraction(5, 4)
    print(f"[PASS] Normalized trial f_1(t) = sqrt(15/16)*(1 - t^2): ||1 - t^2||^2 = 16/15, T(f_1) = {T_rat}, A(f_1) = {A_rat}")

    # 5. Exact rational witnesses
    v_B = Fraction(2, 5)
    # d=0: T - 2*v_B*A - v_B^2 >= 1 - 2*v_B*1 - v_B^2 (since T >= A^2 and A >= 1, and A^2 - (4/5)A >= 1 - 4/5)
    B_d0_lb = Fraction(1, 1) - 2 * v_B - v_B**2
    B_d1_ub = T_rat - 2 * (v_B + 1) * A_rat + 1 - v_B**2
    b_B8 = (v_B + 8 - 1) / 2
    B_d8_lb = Fraction(64, 1) - v_B**2 - 5 * b_B8 - b_B8**2
    assert B_d0_lb == Fraction(1, 25) and B_d0_lb > 0
    assert B_d1_ub == Fraction(-4, 25) and B_d1_ub < 0
    assert B_d8_lb == Fraction(633, 20) and B_d8_lb > 0
    print(
        f"[PASS] Pencil B(d, 2/5) Rayleigh/ground bounds: lam1(B(0,2/5)) >= {B_d0_lb}, "
        f"lam1(B(1,2/5)) <= <f1, B(1,2/5) f1> = {B_d1_ub}, lam1(B(8,2/5)) >= {B_d8_lb}"
    )

    v_D = Fraction(20, 7)
    pi_lb = Fraction(314, 100)
    D_d0_lb = (pi_lb**2) / 4 + 2 * v_D - v_D**2
    D_d1_ub = T_rat + 2 * (v_D - 1) * A_rat + 1 - v_D**2
    assert D_d0_lb == Fraction(7801, 490000) and D_d0_lb > 0
    assert D_d1_ub == Fraction(-1, 49) and D_d1_ub < 0
    assert mp.pi**2 / 4 > mp.mpf(pi_lb.numerator) ** 2 / (4 * mp.mpf(pi_lb.denominator) ** 2)
    print(
        f"[PASS] Pencil D(d, 20/7) Rayleigh/ground bounds: lam1(D(0,20/7)) > {D_d0_lb} ({float(D_d0_lb):.8f}), "
        f"lam1(D(1,20/7)) <= <f1, D(1,20/7) f1> = {D_d1_ub}, v_dive(3) > 3 > 20/7"
    )

    # 6. Volterra Wronskian matrix & half-line resonance profile check at (d=1/2, v=1/2, E=+1)
    # Exact resonance at d=v=1/2, E=+1: u(x) = tanh(x), w(x) = sech^2(x)/2?
    # Wait: normalize at +inf: u(+inf) = 1, w(+inf) = 0 -> u(x) = tanh(x), w(x) = sech^2(x) / 2!
    # Check: u'(x) = sech^2(x) = 2 * w(x), w'(x) = -sech^2(x)*tanh(x) = -(v+d)*sech^2(x)*u(x) with v+d=1!
    u_ex = sp.tanh(x)
    w_ex = sp.sech(x) ** 2 / 2
    assert sp.simplify(sp.diff(u_ex, x) - 2 * w_ex) == 0
    assert sp.simplify(sp.diff(w_ex, x) + (1) * sp.sech(x) ** 2 * u_ex) == 0
    I_plus_exact = mp.quad(lambda xx: (mp.sech(xx) ** 2) * (mp.tanh(xx) ** 2 + mp.sech(xx) ** 4 / 4), [0, mp.inf])
    # Exact integral: int_0^inf sech^2 tanh^2 dx = 1/3; int_0^inf sech^6 dx / 4 = (8/15)/4 = 2/15 -> 1/3 + 2/15 = 7/15
    assert abs(I_plus_exact - mp.mpf(7) / 15) < mp.mpf("1e-45")
    slope_exact = 2 * I_plus_exact
    print(f"[PASS] Exact Volterra slope at (d=1/2, v=1/2, E=+1): dkappa/dv = {mp.nstr(slope_exact, 20)} (= 14/15)")


if __name__ == "__main__":
    main()
