"""Symbolic O(eps^2) domain-perturbation solution (Sec. 3 and Appendix B of the paper).

The exact boundary conditions on the spheroid r = r0(zeta) are expanded in eps (Taylor transfer to r = 1) and
solved order by order. Radial Brinkman functions S_n(r) = sqrt(r) K_{n-1/2}(alpha r)/K_{n-1/2}(alpha) enter through
their derivatives at r = 1, kept as symbols D[n][j] and replaced by closed forms at the end.

Run as a script to (re)derive and cache the expressions in results/perturbation.pkl (takes ~1 min).
"""
from __future__ import annotations

import pickle
from functools import lru_cache
from pathlib import Path

import sympy as sp

e, z, sg = sp.symbols("epsilon zeta s_theta")
al, k, Ct, Cm, Ch, r = sp.symbols("alpha k Ct Cm Ch r", positive=True)
ORDER = 2
TMODES = (1, 3, 5)
FMODES = (2, 4, 6)
NDER = ORDER + 3                   # radial derivatives needed: field (<=2) + transfer (<=2) + margin
CACHE = Path(__file__).resolve().parents[1] / "results" / "perturbation.pkl"

G2 = (1 - z ** 2) / 2
G4 = (1 - z ** 2) * (5 * z ** 2 - 1) / 8
R0 = 1 + 2 * e * G2 - sp.Rational(3, 5) * e ** 2 * (G2 + 4 * G4)
NR = 1 - 2 * e ** 2 * sg ** 2 * z ** 2
NT = -z * sg * (2 * e + e ** 2 * (8 * G2 - 3))
DELTA = sp.expand(R0 - 1)


PARAMS = {}          # numeric values substituted early (empty: fully symbolic)


def trunc(expr, order=None):
    order = ORDER if order is None else order
    expr = sp.expand(sp.sympify(expr).subs(PARAMS) if PARAMS else expr)
    return sum(expr.coeff(e, j) * e ** j for j in range(order + 1))


def reduce_sg(expr):
    """Replace sg^2 -> 1 - z^2 (sg = sin(theta) >= 0)."""
    p = sp.Poly(sp.expand(expr), sg)
    out = 0
    for (m,), c in p.terms():
        out += c * sg ** (m % 2) * (1 - z ** 2) ** (m // 2)
    return sp.expand(out)


def dth(expr):
    """d/dtheta of an expression in (z, sg): dz/dtheta = -sg, dsg/dtheta = z."""
    return sp.diff(expr, z) * (-sg) + sp.diff(expr, sg) * z


def legendre(n):
    return sp.legendre(n, z)


def gegen_g(n):
    """G_n(z) = (1 - z^2) g_n(z): returns g_n."""
    G = (sp.legendre(n - 2, z) - sp.legendre(n, z)) / (2 * n - 1)
    return sp.cancel(G / (1 - z ** 2))


# ---- radial functions as Taylor polynomials about r = 1, evaluated at r0 = 1 + DELTA

def taylor_at_r0(derivs, j):
    """j-th derivative of a radial function, evaluated at r0, from its derivatives at 1 (list)."""
    return trunc(sum(derivs[j + m] * DELTA ** m / sp.factorial(m) for m in range(ORDER + 1)))


def power_derivs(p):
    return [sp.ff(p, j) for j in range(NDER + 1)]   # d^j r^p at r = 1 = p (p-1) ... (p-j+1)


D = {n: [sp.Integer(1)] + [sp.Symbol(f"D{n}_{j}") for j in range(1, NDER + 1)] for n in FMODES}


def surface_field(derivs, angular):
    """Returns f(r0), f'(r0), f''(r0) for f(r) with given derivatives at 1."""
    return [taylor_at_r0(derivs, j) for j in range(3)]


# ---- unknown coefficients
def unknowns(prefix, modes):
    return {n: [sp.Symbol(f"{prefix}{n}_{o}") for o in range(ORDER + 1)] for n in modes}


aT, bT = unknowns("a", TMODES), unknowns("b", TMODES)
AF, BF = unknowns("A", FMODES), unknowns("B", FMODES)
Us = [sp.Symbol(f"U_{o}") for o in range(ORDER + 1)]


def series_coef(c):
    return sum(c[o] * e ** o for o in range(ORDER + 1))


SIMP = sp.simplify
RESID_NONZERO = lambda q: sp.simplify(q) != 0


def solve_orders(residuals, unk_by_order):
    """residuals: list of expressions (polynomials in z, truncated in e). Solve order by order."""
    sol = {}
    for o in range(ORDER + 1):
        eqs = []
        for res in residuals:
            co = sp.expand(sp.expand(res).coeff(e, o).subs(sol))
            p = sp.Poly(co, z)
            eqs += [c for c in p.coeffs()]
        eqs = [q for q in eqs if q != 0]
        Amat, bvec = sp.linear_eq_to_matrix(eqs, unk_by_order[o])
        used = [j for j in range(Amat.shape[1]) if any(Amat[i, j] != 0 for i in range(Amat.shape[0]))]
        cols = [unk_by_order[o][j] for j in used]
        Ar = Amat[:, used]
        # pick independent rows greedily
        rows = []
        for i in range(Ar.shape[0]):
            if Ar[rows + [i], :].rank(simplify=True) > len(rows):
                rows.append(i)
            if len(rows) == len(cols):
                break
        x = Ar[rows, :].LUsolve(bvec[rows, :])
        s = {cols[j]: SIMP(x[j]) for j in range(len(cols))}
        resid = [SIMP(q.subs(s)) for q in eqs]
        if any(RESID_NONZERO(q) for q in resid):
            raise RuntimeError(f"order {o}: inconsistent equations {resid[:3]}")
        missing = [u for u in unk_by_order[o] if u not in s]
        for u in missing:
            s[u] = sp.Integer(0)
        sol.update(s)
    return sol


def thermal():
    """Temperature coefficients a_n, b_n to O(eps^2); returns (sol, Tm surface derivatives)."""
    # T_m: r z + sum a_n r^{-n-1} P_n ; derivatives at r0 (r, theta)
    def fields(parts):
        T = Tr = Trr = Tt = Trt = Ttt = 0
        for derivs, ang in parts:
            f0, f1, f2 = surface_field(derivs, ang)
            a1 = dth(ang); a2 = dth(a1)
            T += f0 * ang; Tr += f1 * ang; Trr += f2 * ang
            Tt += f0 * a1; Trt += f1 * a1; Ttt += f0 * a2
        return [trunc(reduce_sg(x)) for x in (T, Tr, Tt, Trr, Trt, Ttt)]
    outer = [(power_derivs(1), z)] + [(power_derivs(-n - 1), series_coef(aT[n]) * legendre(n)) for n in TMODES]
    inner = [(power_derivs(n), series_coef(bT[n]) * legendre(n)) for n in TMODES]
    Tm = fields(outer); Tp = fields(inner)
    inv_r0 = trunc(sp.series(1 / R0, e, 0, ORDER + 1).removeO())
    ndT = lambda F: trunc(reduce_sg(NR * F[1] + NT * F[2] * inv_r0))
    res_jump = trunc(Tm[0] - Tp[0] - Ct * ndT(Tm))
    res_flux = trunc(ndT(Tm) - k * ndT(Tp))
    unk = [[aT[n][o] for n in TMODES] + [bT[n][o] for n in TMODES] for o in range(ORDER + 1)]
    sol = solve_orders([res_jump, res_flux], unk)
    return sol, [sp.expand(x.subs(sol)) for x in Tm], inv_r0


def flow(Tm, inv_r0):
    """Stream-function coefficients and U_0, U_1, U_2."""
    T, Tr, Tt, Trr, Trt, Ttt = Tm
    sr, st = -NT, NR
    sgradT = trunc(reduce_sg(sr * Tr + st * Tt * inv_r0))
    Hrr = Trr
    Hrt = trunc(Trt * inv_r0 - Tt * inv_r0 ** 2)
    Htt = trunc(Ttt * inv_r0 ** 2 + Tr * inv_r0)
    sHn = trunc(reduce_sg(sr * NR * Hrr + (sr * NT + st * NR) * Hrt + st * NT * Htt))
    slip = trunc(sgradT + Ch * sHn)

    ur = ut = err = ett = ert = 0
    for n in FMODES:
        g = gegen_g(n)
        for derivs, c in ((power_derivs(1 - n), AF[n]), (D[n], BF[n])):
            f0, f1, f2 = surface_field(derivs, None)
            C = series_coef(c)
            psi_ang = sg ** 2 * g              # G_n = sg^2 g_n
            dpsi = dth(psi_ang)                # contains a factor sg
            dpsi_over_s = sp.expand(sp.cancel(dpsi / sg))
            # u_r = -(1/(r^2 sg)) psi_theta ; u_t = (1/(r sg)) psi_r = f' sg g / r
            ur_m = -f0 * dpsi_over_s * inv_r0 ** 2
            ut_m = f1 * sg * g * inv_r0
            ur_r = -(f1 * inv_r0 ** 2 - 2 * f0 * inv_r0 ** 3) * dpsi_over_s
            ur_t = -f0 * dth(dpsi_over_s) * inv_r0 ** 2
            ut_t = f1 * dth(sg * g) * inv_r0
            r_d_ut_r = (f2 * inv_r0 - 2 * f1 * inv_r0 ** 2) * sg * g
            ur += C * ur_m; ut += C * ut_m
            err += C * ur_r
            ett += C * (ut_t * inv_r0 + ur_m * inv_r0)
            ert += C * sp.Rational(1, 2) * (r_d_ut_r + ur_t * inv_r0)
    ur, ut, err, ett, ert = [trunc(reduce_sg(x)) for x in (ur, ut, err, ett, ert)]
    U = series_coef(Us)
    ezr, ezt = z, -sg
    tau = trunc(reduce_sg(NR * sr * 2 * err + (NR * st + NT * sr) * 2 * ert + NT * st * 2 * ett))
    res_n = trunc(reduce_sg((ur - U * ezr) * NR + (ut - U * ezt) * NT))
    res_t = trunc(reduce_sg((ur - U * ezr) * sr + (ut - U * ezt) * st - slip - Cm * tau))
    res_t = sp.expand(sp.cancel(res_t / sg))
    Vp = sp.Rational(4, 3) * sp.pi * (1 + e) ** 2
    force = trunc(U * Vp + 2 * sp.pi * series_coef(AF[2]))   # / alpha^2
    unk = [[AF[n][o] for n in FMODES] + [BF[n][o] for n in FMODES] + [Us[o]] for o in range(ORDER + 1)]
    sol = solve_orders([res_n, res_t, force], unk)
    return sol


def brinkman_derivs(n):
    """Closed-form derivatives at r = 1 of S_n(r) = sqrt(r) K_{n-1/2}(alpha r)/K_{n-1/2}(alpha)."""
    m = n - 1
    x = al * r
    K = sp.sqrt(sp.pi / (2 * x)) * sp.exp(-x) * sum(
        sp.factorial(m + j) / (sp.factorial(j) * sp.factorial(m - j)) * (2 * x) ** (-j) for j in range(m + 1))
    S = sp.sqrt(r) * K
    S1 = S.subs(r, 1)
    out = {}
    for j in range(1, NDER + 1):
        out[sp.Symbol(f"D{n}_{j}")] = sp.simplify(sp.diff(S, r, j).subs(r, 1) / S1)
    return out


def derive():
    tsol, Tm, inv_r0 = thermal()
    fsol = flow(Tm, inv_r0)
    subsD = {}
    for n in FMODES:
        subsD.update(brinkman_derivs(n))
    U = [sp.simplify(sp.together(fsol[Us[o]].subs(subsD))) for o in range(ORDER + 1)]
    data = dict(U=[sp.srepr(u) for u in U], thermal={str(kk): sp.srepr(v) for kk, v in tsol.items()})
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_bytes(pickle.dumps(data))
    return U, tsol


@lru_cache(maxsize=1)
def expressions():
    """U_0, U_1, U_2 (lab-frame, signed) as sympy expressions in alpha, k, Ct, Cm, Ch."""
    if not CACHE.exists():
        derive()
    data = pickle.loads(CACHE.read_bytes())
    return [sp.sympify(sp.parse_expr(s, evaluate=False)) if False else eval_srepr(s) for s in data["U"]]


def eval_srepr(s):
    from sympy import Symbol, Integer, Rational, Add, Mul, Pow, exp, pi, Float, Half, NegativeOne, One, Zero  # noqa
    return sp.sympify(eval(s, {**sp.__dict__}))


@lru_cache(maxsize=1)
def functions():
    """Numerical functions U*_j(alpha, k, Ct, Cm, Ch) (sign: positive towards the cold side)."""
    return [sp.lambdify((al, k, Ct, Cm, Ch), -u, "numpy") for u in expressions()]


def velocity(eps, alpha, kk=0.0, ct=0.0, cm=0.0, ch=0.0, order=2):
    ch = -ch  # Ch* in the convention of Chang & Keh / Faltas & Ragab (2019): the internal equations use -Ch*
    f = functions()
    return sum(f[j](alpha, kk, ct, cm, ch) * eps ** j for j in range(order + 1))


if __name__ == "__main__":
    import time
    t0 = time.time()
    U, tsol = derive()
    print(f"derived in {time.time() - t0:.1f}s")
    for j, u in enumerate(U):
        print(f"U_{j} =", sp.simplify(-u))
