"""Method I: singularity series, exact Fourier-space plane reflection and boundary collocation.

A spherical slip droplet (radius 1, centre at height h above the plane z = 0) moves in a Stokes fluid (viscosity 1)
above a Brinkman half-space z < 0 (effective viscosity ratio eta_t = mu_e/mu, screening alpha, alpha^2 = 1/(eta_t K)).
Interface z = 0: continuity of velocity and normal stress; Ochoa-Tapia--Whitaker jump
    tau_zt(fluid) - tau_zt(porous) = Sj u_t,   Sj = sigma * alpha * sqrt(eta_t).
Drop surface (unit sphere): no deformation, continuity of tangential stress, Navier slip between the outer and inner
tangential velocities with coefficient beta* (relative velocity = traction / beta*). Interior viscosity kappa.

Exterior field  = sum over axial singularity families (Stokeslet, potential-dipole and rotlet z-derivatives)
                 + their exact reflection from the plane (2-D Fourier transform, solved per wavenumber),
interior field  = Lamb's general solution with growing solid harmonics.
Mode m = 0 (normal translation) and m = 1 (parallel translation / rotation about y) are solved separately.
Gradients use complex-step differentiation (exact to round-off).
"""
import numpy as np
from math import factorial, lgamma
from scipy.special import jv, jvp


def jcs(n, t, rho):
    """J_n(t*rho) for rho = rho0 + i*d with infinitesimal d (complex-step safe; scipy's complex Bessel is not)."""
    r0, d = rho.real, rho.imag
    return jv(n, t * r0) + 1j * (d * t) * jvp(n, t * r0)

TWO_PI = 2 * np.pi


# ----------------------------------------------------------------------------------------------- Legendre
def legendre_all(mu, nmax):
    """P_n, P_n', P_n'' for n = 0..nmax at (complex) mu, via recurrences free of division by (1 - mu^2)."""
    P = [np.ones_like(mu), mu]
    for n in range(1, nmax):
        P.append(((2 * n + 1) * mu * P[n] - n * P[n - 1]) / (n + 1))
    dP = [np.zeros_like(mu), np.ones_like(mu)]
    for n in range(1, nmax):
        dP.append(dP[n - 1] + (2 * n + 1) * P[n])
    d2P = [np.zeros_like(mu), np.zeros_like(mu)]
    for n in range(1, nmax):
        d2P.append(d2P[n - 1] + (2 * n + 1) * dP[n])
    return P, dP, d2P


def grad_wrq(X, r, mu, w, a, Q, dQ):
    """Value and gradient of G = w * r^a * Q(mu), w in {'1','x','y'}; X = (x, y, z) arrays (centre at origin)."""
    x, y, z = X
    ra = r ** a
    base = ra * Q
    gbase = [a * r ** (a - 2) * x * Q + ra * dQ * (-z * x / r ** 3),
             a * r ** (a - 2) * y * Q + ra * dQ * (-z * y / r ** 3),
             a * r ** (a - 2) * z * Q + ra * dQ * (1 / r - z * z / r ** 3)]
    if w == '1':
        return base, gbase
    wv = x if w == 'x' else y
    G = wv * base
    g = [wv * gb for gb in gbase]
    if w == 'x':
        g[0] = g[0] + base
    else:
        g[1] = g[1] + base
    return G, g


# ----------------------------------------------------------------------------------------------- bases
def exterior_basis(X, N, m):
    """Exterior singular solutions (decaying), centred at the drop centre. Returns list of (u(3), p).
    m = 1: for k = 0..N-1, S_k, D_k, R_k (in that order), each divided by k!.
    m = 0: for k = 0..N-1, Sz_k, Dz_k, each divided by k!."""
    x, y, z = X
    r = np.sqrt(x * x + y * y + z * z)
    mu = z / r
    P, dP, d2P = legendre_all(mu, N + 3)
    out = []
    for k in range(N):
        s = (-1.0) ** k
        # Hb_k = H_k / k! = (-1)^k r^{-k-1} P_k
        Hk, gHk = grad_wrq(X, r, mu, '1', -k - 1, s * P[k], s * dP[k])
        Hk1 = (-1.0) ** (k + 1) * (k + 1) * r ** (-k - 2) * P[k + 1]  # H_{k+1}/k!
        if m == 1:
            # Kb_k = dHb_k/dx = -(-1)^k x r^{-k-3} P'_{k+1}
            Kk, gKk = grad_wrq(X, r, mu, 'x', -k - 3, -s * dP[k + 1], -s * d2P[k + 1])
            S = ([Hk - x * gHk[0], -x * gHk[1], -x * gHk[2]], -2.0 * Kk)
            D = ([gKk[0], gKk[1], gKk[2]], 0.0 * Kk)
            R = ([-Hk1, 0.0 * Hk1, Kk], 0.0 * Kk)
            out += [S, D, R]
        else:
            # d_z^k (z f) = z d_z^k f + k d_z^{k-1} f, so Sz_k/k! = e_z Hb_k - z grad Hb_k - grad Hb_{k-1}
            Sz_u = [-z * gHk[0], -z * gHk[1], Hk - z * gHk[2]]
            if k >= 1:
                _, gHm = grad_wrq(X, r, mu, '1', -k, (-1.0) ** (k - 1) * P[k - 1], (-1.0) ** (k - 1) * dP[k - 1])
                Sz_u = [Sz_u[i] - gHm[i] for i in range(3)]
            Sz = (Sz_u, -2.0 * Hk1)
            # Dz_k = grad(H_{k+1})/k!
            Hn, gHn = grad_wrq(X, r, mu, '1', -k - 2, (-1.0) ** (k + 1) * (k + 1) * P[k + 1],
                               (-1.0) ** (k + 1) * (k + 1) * dP[k + 1])
            Dz = ([gHn[0], gHn[1], gHn[2]], 0.0 * Hk)
            out += [Sz, Dz]
    return out


def interior_basis(X, N, m):
    """Lamb's interior solution, growing harmonics of degree n = 1..N. Pressure is p/mu_i (multiply by kappa).
    m = 1: per n, (p_n, Phi_n, chi_n) with p,Phi ~ x r^{n-1} P_n'(mu) and chi ~ y r^{n-1} P_n'(mu).
    m = 0: per n, (p_n, Phi_n) with r^n P_n(mu)."""
    x, y, z = X
    r = np.sqrt(x * x + y * y + z * z)
    mu = z / r
    P, dP, d2P = legendre_all(mu, N + 2)
    out = []
    r2 = r * r
    for n in range(1, N + 1):
        c1 = (n + 3) / (2.0 * (n + 1) * (2 * n + 3))
        c2 = n / ((n + 1.0) * (2 * n + 3))
        if m == 1:
            G, g = grad_wrq(X, r, mu, 'x', n - 1, dP[n], d2P[n])
            Gy, gy = grad_wrq(X, r, mu, 'y', n - 1, dP[n], d2P[n])
        else:
            G, g = grad_wrq(X, r, mu, '1', n, P[n], dP[n])
        up = [c1 * r2 * g[0] - c2 * x * G, c1 * r2 * g[1] - c2 * y * G, c1 * r2 * g[2] - c2 * z * G]
        out.append((up, G))
        out.append(([g[0], g[1], g[2]], 0.0 * G))
        if m == 1:  # grad(chi) x X
            uc = [gy[1] * z - gy[2] * y, gy[2] * x - gy[0] * z, gy[0] * y - gy[1] * x]
            out.append((uc, 0.0 * G))
    return out


# ----------------------------------------------------------------------------------------------- plane
class Plane:
    """Fourier-space response of the plane z = 0 (Stokes above, Brinkman below, stress jump)."""

    def __init__(self, alpha, eta_t, sigma, wall=None):
        self.alpha, self.eta_t, self.sigma = alpha, eta_t, sigma
        self.wall = wall  # None: Brinkman; 'noslip': rigid wall; 'none': no plane (unbounded fluid)
        self.Sj = sigma * alpha * np.sqrt(eta_t) if alpha is not None else 0.0

    def response(self, tau):
        """Reflected amplitudes per unit incident amplitude at the plane (factor e^{-tau h} excluded).
        Returns rPP, rPB, rBP, rBB (poloidal) and tC (toroidal) with
        P_r = rPP P_i + rPB B_i, B_r = rBP P_i + rBB B_i, C_r = tC C_i."""
        t = np.asarray(tau, float)
        z0 = np.zeros_like(t)
        if self.wall == 'none':
            return z0, z0, z0, z0, z0
        # incident values at z = 0 for unit P_i and unit B_i:  (W, W', W'', p)
        h = self._h
        incP = np.array([-h / 2 + z0, 0.5 - t * h / 2, t - t * t * h / 2, 1 + z0])
        incB = np.array([1 + z0, t, t * t, z0])
        if self.wall == 'noslip':
            # u = 0 at z = 0: W = 0, W' = 0 (u_par ~ W'), u_perp = 0
            # reflected: W_r = B_r, W_r' = P_r/2 - t B_r
            out = []
            for inc in (incP, incB):
                Br = -inc[0]
                Pr = 2 * (-inc[1] + t * Br)
                out.append((Pr, Br))
            (rPP, rBP), (rPB, rBB) = out
            return rPP, rPB, rBP, rBB, -1 + z0
        a, e, Sj = self.alpha, self.eta_t, self.Sj
        xi = np.sqrt(t * t + a * a)
        # unknowns x = [P_r, B_r, Qh, E]  (q = e a^2 Qh, v_z = -t Qh + E)
        M = np.zeros(t.shape + (4, 4))
        # reflected contributions at z=0: W=B, W'=P/2 - tB, W''=-tP + t^2 B, p=P
        # Brinkman: vz = -t Qh + E, vz' = -t^2 Qh + xi E, vz'' = -t^3 Qh + xi^2 E, q = e a^2 Qh
        # (1) W' - vz' = -W'_i
        M[..., 0, :] = np.stack([0.5 + z0, -t, t * t, -xi], -1)
        # (2) W - vz = -W_i
        M[..., 1, :] = np.stack([z0, 1 + z0, t, -1 + z0], -1)
        # (3) -p + 2W' + q - 2e vz' = p_i - 2 W'_i
        M[..., 2, :] = np.stack([-1 + 1 + z0, -2 * t, e * a * a + 2 * e * t * t, -2 * e * xi], -1)
        # (4) W'' + t^2 W - e (vz'' + t^2 vz) - Sj W' = -(W''_i + t^2 W_i - Sj W'_i)
        M[..., 3, :] = np.stack([-t - Sj * 0.5, t * t + t * t + Sj * t,
                                 -e * (-t ** 3 - t ** 3), -e * (xi * xi + t * t)], -1)
        out = []
        for inc in (incP, incB):
            W, Wp, Wpp, p = inc
            rhs = np.stack([-Wp, -W, p - 2 * Wp, -(Wpp + t * t * W - Sj * Wp)], -1)
            sol = np.linalg.solve(M, rhs[..., None])[..., 0]
            out.append((sol[..., 0], sol[..., 1]))
        (rPP, rBP), (rPB, rBB) = out
        tC = (t - e * xi - Sj) / (t + e * xi + Sj)
        return rPP, rPB, rBP, rBB, tC


# ----------------------------------------------------------------------------------------------- quadrature
def tau_nodes(N, h, z_min, panel=1.0, nodes=16, tail=40.0):
    """Composite Gauss-Legendre nodes on [0, tau_max] for integrands ~ tau^(N+1) exp(-tau (h + z_min))."""
    s = h + z_min
    tmax = (N + 2 + tail + 8 * np.sqrt(N + 2)) / s
    npan = int(np.ceil(tmax / panel))
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    edges = np.linspace(0, tmax, npan + 1)
    a, b = edges[:-1, None], edges[1:, None]
    tq = (0.5 * (b - a) * xg + 0.5 * (a + b)).ravel()
    wq = (0.5 * (b - a) * wg).ravel()
    return tq, wq


def family_coefs(tq, h, N, m):
    """Incident Fourier amplitudes (P_i, B_i, C_i) per basis function, times e^{-tau h}; shape (3, Q, Nbasis).
    For m = 1 the poloidal amplitudes carry the factor i cos(alpha) and the toroidal one sin(alpha) (implicit)."""
    lt = np.log(tq)
    E = []
    nb = (3 if m == 1 else 2) * N
    C = np.zeros((3, tq.size, nb))
    for k in range(N):
        w = lambda p: np.exp(p * lt - tq * h - lgamma(k + 1))  # tau^p e^{-tau h} / k!
        if m == 1:
            j = 3 * k
            C[0, :, j] = -2 * TWO_PI * w(k)                    # S_k: P
            C[1, :, j] = -TWO_PI * k * w(k - 1) if k > 0 else 0  # S_k: B
            C[2, :, j] = -2 * TWO_PI * w(k - 1)                 # S_k: C
            C[1, :, j + 1] = TWO_PI * w(k + 1)                   # D_k: B
            C[1, :, j + 2] = TWO_PI * w(k)                       # R_k: B
            C[2, :, j + 2] = TWO_PI * w(k)                       # R_k: C
        else:
            j = 2 * k
            C[0, :, j] = -2 * TWO_PI * w(k)                      # Sz_k: P
            C[1, :, j] = TWO_PI * (1 - k) * w(k - 1)             # Sz_k: B (includes -grad Hb_{k-1})
            C[1, :, j + 1] = TWO_PI * w(k + 1)                   # Dz_k: B
    return C


def reflected_kernels(Xl, tq, wq, m, resp):
    """Integrand kernels (Q-vector per point and component) of the reflected field at lab points Xl = (x,y,z)
    (z measured from the plane), for unit incident P, B, C. Returns dict X -> array (4 comps, npts, Q)."""
    x, y, z = [c[:, None] for c in Xl]
    t = tq[None, :]
    rho = np.sqrt(x * x + y * y)
    ez = np.exp(-t * z)
    # unit reflected amplitudes: p~ (pressure-type), b~, c~
    Wp = (z / 2) * ez
    Ap = (1 / t) * (0.5 - t * z / 2) * ez
    Wb = ez
    Ab = -ez
    rPP, rPB, rBP, rBB, tC = [q[None, :] for q in resp]
    wt = (wq * tq)[None, :]
    if m == 1:
        cphi = x / rho
        c2 = (x * x - y * y) / (rho * rho)
        s2 = 2 * x * y / (rho * rho)
        J0, J1, J2 = jcs(0, t, rho), jcs(1, t, rho), jcs(2, t, rho)

        def comps(A, W, Cc, pr):
            ux = (1 / (4 * np.pi)) * wt * (-(A + Cc) * J0 + (A - Cc) * J2 * c2)
            uy = (1 / (4 * np.pi)) * wt * (A - Cc) * J2 * s2
            uz = -(1 / TWO_PI) * wt * W * J1 * cphi
            pp = -(1 / TWO_PI) * wt * pr * J1 * cphi
            return np.stack([ux, uy, uz, pp])
        zero = 0 * ez
        Kp = comps(Ap, Wp, zero, ez)
        Kb = comps(Ab, Wb, zero, zero)
        Kc = comps(zero, zero, ez, zero)
        KP = rPP * Kp + rBP * Kb
        KB = rPB * Kp + rBB * Kb
        KC = tC * Kc
        return KP, KB, KC
    else:
        J0, J1 = jcs(0, t, rho), jcs(1, t, rho)
        cphi, sphi = x / rho, y / rho

        def comps(A, W, pr):
            ux = -(1 / TWO_PI) * wt * A * J1 * cphi
            uy = -(1 / TWO_PI) * wt * A * J1 * sphi
            uz = (1 / TWO_PI) * wt * W * J0
            pp = (1 / TWO_PI) * wt * pr * J0
            return np.stack([ux, uy, uz, pp])
        Kp = comps(Ap, Wp, ez)
        Kb = comps(Ab, Wb, 0 * ez)
        KP = rPP * Kp + rBP * Kb
        KB = rPB * Kp + rBB * Kb
        return KP, KB, None


# ----------------------------------------------------------------------------------------------- solver
class Drop:
    """Resistance of a slip droplet near the plane. kappa = np.inf gives a slip solid sphere."""

    def __init__(self, h, kappa, beta, alpha=10.0, eta_t=1.0, sigma=0.0, wall=None, N=24, M=None,
                 phi0=np.pi / 4, panel=0.5, nodes=16, cs=1e-30, zs=None, pts='uniform'):
        """zs: height of the exterior singularity axis point (default h, the centre: method I; the inner focus
        sqrt(h^2 - 1) gives the bipolar-equivalent representation of method II). pts: 'uniform' in theta or
        'bipolar' (uniform in the bipolar angle eta, clustered towards the gap); the latter also sets the
        load quadrature."""
        self.h, self.kappa, self.beta, self.N = h, kappa, beta, N
        self.zs = h if zs is None else zs
        self.pts = pts
        self.M = M if M is not None else int(1.5 * N) + 4
        self.plane = Plane(alpha, eta_t, sigma, wall)
        self.plane._h = self.zs
        self.phi0, self.cs = phi0, cs
        zmin = h - 1.0
        self.tq, self.wq = tau_nodes(N, self.zs, zmin, panel=panel, nodes=nodes)
        self.resp = self.plane.response(self.tq)

    # --- fields of all basis functions at points (centre-relative real coordinates Xc), with gradients
    def _fields(self, Xc, m, which, chunk=48):
        """Return u (npts, 3, nb), grad u (npts, 3, 3, nb) [d_j u_i at [:, i, j]], p (npts, nb).
        Points are processed in chunks to bound the memory of the Fourier kernels."""
        if Xc.shape[1] > chunk:
            parts = [self._fields(Xc[:, i:i + chunk], m, which, chunk) for i in range(0, Xc.shape[1], chunk)]
            return tuple(np.concatenate([q[k] for q in parts], 0) for k in range(3))
        npts = Xc.shape[1]
        U = G = Pp = None
        for j in range(3):
            Xz = Xc.astype(complex)
            Xz[j] = Xz[j] + 1j * self.cs
            if which == 'ext':
                Xs = (Xz[0], Xz[1], Xz[2] + (self.h - self.zs))
                fl = exterior_basis(Xs, self.N, m)
                vals = np.stack([np.stack(f[0]) for f in fl], -1)  # (3, npts, nb)
                pres = np.stack([np.broadcast_to(f[1], (npts,)) for f in fl], -1)
                if self.plane.wall != 'none':
                    Xl = (Xz[0], Xz[1], Xz[2] + self.h)
                    KP, KB, KC = reflected_kernels(Xl, self.tq, self.wq, m, self.resp)
                    C = family_coefs(self.tq, self.zs, self.N, m)
                    refl = KP @ C[0] + KB @ C[1]
                    if m == 1:
                        refl = refl + KC @ C[2]
                    vals = vals + refl[:3]
                    pres = pres + refl[3]
            else:
                fl = interior_basis(Xz, self.N, m)
                vals = np.stack([np.stack(f[0]) for f in fl], -1)
                pres = np.stack([np.broadcast_to(f[1], (npts,)) for f in fl], -1)
            if U is None:
                U = vals.real.transpose(1, 0, 2)
                Pp = pres.real
                G = np.zeros((npts, 3, 3, vals.shape[-1]))
            G[:, :, j, :] = (vals.imag / self.cs).transpose(1, 0, 2)
        return U, G, Pp

    def _theta_map(self, e):
        """polar angle on the unit sphere (from the centre, measured from +z) for bipolar angle e in (0, pi)"""
        x0 = np.arccosh(self.h)
        c = np.sinh(x0)
        mu = c * np.sinh(x0) / (np.cosh(x0) - np.cos(e)) - self.h
        dmu = c * np.sinh(x0) * np.sin(e) / (np.cosh(x0) - np.cos(e)) ** 2
        return np.arccos(np.clip(mu, -1, 1)), dmu

    def _points(self):
        th = np.pi * (np.arange(self.M) + 0.5) / self.M
        if self.pts == 'bipolar':
            th, _ = self._theta_map(th)
        elif self.pts == 'mixed':
            th = np.concatenate([th, self._theta_map(th)[0]])
        ph = np.full_like(th, self.phi0)
        n = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
        et = np.stack([np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), -np.sin(th)])
        ep = np.stack([-np.sin(ph), np.cos(ph), 0 * th])
        return n, et, ep

    @staticmethod
    def _traction(G, p, n, visc):
        # t_i = -p n_i + visc (d_j u_i + d_i u_j) n_j
        # interior: Lamb's p is pressure/mu_i, so the whole traction scales with visc
        S = G + G.transpose(0, 2, 1, 3)
        return visc * (-p[:, None, :] * n.T[:, :, None] + np.einsum('pijb,jp->pib', S, n))

    def solve(self, m, U=(0, 0, 0), Omega=(0, 0, 0)):
        """Solve mode m with drop translation U and (solid only) rotation Omega. Returns coefficient vectors."""
        n, et, ep = self._points()
        tangents = [et, ep] if m == 1 else [et]
        Ue, Ge, Pe = self._fields(n, m, 'ext')
        te = self._traction(Ge, Pe, n, 1.0)
        U = np.asarray(U, float)
        Om = np.asarray(Omega, float)
        rigid = U[:, None] + np.cross(Om, n.T).T  # (3, npts)
        rows, rhs = [], []
        solid = np.isinf(self.kappa)
        if not solid:
            Ui, Gi, Pi = self._fields(n, m, 'int')
            ti = self._traction(Gi, Pi, n, self.kappa)
            ne, ni = Ue.shape[-1], Ui.shape[-1]
        else:
            ne, ni = Ue.shape[-1], 0
        dot = lambda A, v: np.einsum('pib,ip->pb', A, v)
        # (i) exterior normal velocity
        rows.append(np.hstack([dot(Ue, n), np.zeros((n.shape[1], ni))])); rhs.append(np.einsum('ip,ip->p', rigid, n))
        if not solid:
            rows.append(np.hstack([np.zeros((n.shape[1], ne)), dot(Ui, n)])); rhs.append(np.einsum('ip,ip->p', U[:, None] + 0 * n, n))
        ib = 1.0 / self.beta if np.isfinite(self.beta) else 0.0
        for tv in tangents:
            if not solid:
                # (iii) tangential stress continuity
                rows.append(np.hstack([dot(te, tv), -dot(ti, tv)])); rhs.append(np.zeros(n.shape[1]))
                # (iv) slip: (u_e - u_i).t - (1/beta) t_e.t = 0
                rows.append(np.hstack([dot(Ue, tv) - ib * dot(te, tv), -dot(Ui, tv)])); rhs.append(np.zeros(n.shape[1]))
            else:
                rows.append(dot(Ue, tv) - ib * dot(te, tv)); rhs.append(np.einsum('ip,ip->p', rigid, tv))
        A = np.vstack(rows)
        b = np.concatenate(rhs)
        sc = 1.0 / np.maximum(np.linalg.norm(A, axis=0), 1e-300)
        c, *_ = np.linalg.lstsq(A * sc, b, rcond=None)
        c = c * sc
        self._last = dict(m=m, c=c, ne=ne, resid=np.linalg.norm(A @ c - b) / max(np.linalg.norm(b), 1e-300))
        return c

    # --- force, torque and mean drop rotation by surface quadrature
    def loads(self, m, c, nth=40, nph=None):
        nph = nph or (4 if m == 0 else 8)
        mu_g, w_g = np.polynomial.legendre.leggauss(nth)
        thg = np.arccos(mu_g)
        if self.pts in ('bipolar', 'mixed'):
            e = 0.5 * np.pi * (mu_g + 1)
            thg, dmu = self._theta_map(e)
            w_g = w_g * 0.5 * np.pi * dmu
        ph = 2 * np.pi * np.arange(nph) / nph
        TH, PH = np.meshgrid(thg, ph, indexing='ij')
        W = (w_g[:, None] * np.ones_like(PH) * (2 * np.pi / nph)).ravel()
        th, ph = TH.ravel(), PH.ravel()
        n = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
        Ue, Ge, Pe = self._fields(n, m, 'ext')
        ce = c[:Ue.shape[-1]]
        te = self._traction(Ge, Pe, n, 1.0) @ ce
        F = (te * W[:, None]).sum(0)
        T = (np.cross(n.T, te) * W[:, None]).sum(0)
        if np.isinf(self.kappa):
            Om = None
        else:
            Ui, _, _ = self._fields(n, m, 'int')
            ui = Ui @ c[Ue.shape[-1]:]
            Om = 3 / (8 * np.pi) * (np.cross(n.T, ui) * W[:, None]).sum(0)
        return F, T, Om


# ----------------------------------------------------------------------------------------------- coefficients
def coefficients(h, kappa, beta, alpha=10.0, eta_t=1.0, sigma=0.0, wall=None, N=24, nth=40, quadrature=False,
                 **kw):
    """Normalised resistance of the drop (6 pi mu a U units).
    Returns dict with f_n, f_t (torque-free tangential for a drop / or f_tt for solid), rolling ratio Om_y/U_x, and,
    for the solid (kappa = inf), the full tangential block f_tt, f_tr, g_rt, g_rr (Goldman-Cox-Brenner normalisation:
    F_x = -6pi(f_tt U_x + f_tr Om_y), T_y = -8pi(g_rt U_x + g_rr Om_y)).
    Loads are read from the coefficients (quadrature=False): the reflected field is regular inside the sphere, so
    only the Stokeslet (force), the rotlet and the antisymmetric part of the Stokeslet doublet (torque about the
    singular point) of the free field contribute; the mean drop rotation is the coefficient of Lamb's degree-1
    rotational term. quadrature=True integrates the surface traction instead (used in the tests)."""
    d = Drop(h, kappa, beta, alpha, eta_t, sigma, wall, N=N, **kw)
    dz = d.zs - d.h

    def ld(m, c):
        if quadrature:
            return d.loads(m, c, nth=nth)
        ne = d._last['ne']
        if m == 0:
            return np.array([0, 0, -8 * np.pi * c[0]]), np.zeros(3), None
        Fx = -8 * np.pi * c[0]
        Ty = -8 * np.pi * c[2] + 8 * np.pi * c[3] + dz * Fx
        Om = None if np.isinf(kappa) else np.array([0, c[ne + 2], 0])
        return np.array([Fx, 0, 0]), np.array([0, Ty, 0]), Om

    out = {}
    c = d.solve(0, U=(0, 0, 1))
    F, T, Om = ld(0, c)
    out['f_n'] = -F[2] / (6 * np.pi)
    out['resid_n'] = d._last['resid']
    if np.isinf(kappa):
        c = d.solve(1, U=(1, 0, 0)); F1, T1, _ = ld(1, c); r1 = d._last['resid']
        c = d.solve(1, Omega=(0, 1, 0)); F2, T2, _ = ld(1, c); r2 = d._last['resid']
        f_tt, f_tr = -F1[0] / (6 * np.pi), -F2[0] / (6 * np.pi)
        g_rt, g_rr = -T1[1] / (8 * np.pi), -T2[1] / (8 * np.pi)
        out.update(f_tt=f_tt, f_tr=f_tr, g_rt=g_rt, g_rr=g_rr, resid_t=max(r1, r2))
        out['rolling'] = -g_rt / g_rr
        out['f_t'] = f_tt + f_tr * out['rolling']
    else:
        c = d.solve(1, U=(1, 0, 0)); F1, T1, Om1 = ld(1, c)
        out.update(f_t=-F1[0] / (6 * np.pi), rolling=Om1[1], torque=T1[1], resid_t=d._last['resid'])
    return out
