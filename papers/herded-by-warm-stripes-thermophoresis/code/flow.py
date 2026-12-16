"""Stokes flow around a sphere above a no-slip plane wall (Section 4.2 and Appendix B).

The disturbance flow is represented by rings of point forces inside the sphere, each with its exact image system
in the no-slip wall z = 0 (Blake 1971), so the wall condition holds identically.  Lengths are scaled by a, the
viscosity is 1, and the sphere centre is at (0, 0, H).  Each ring carries a force density of azimuthal mode m,
    f(varphi) = c_rho cos(m varphi) e_rho + c_phi sin(m varphi) e_phi + c_z cos(m varphi) e_z ,
so the modes m = 0 (normal translation) and m = 1 (lateral translation, rotation about y) decouple.
"""
from __future__ import annotations

import numpy as np

PI8 = 8.0 * np.pi


def blake(x, y):
    """Blake tensor B[p, s, i, j]: velocity u_i at points x[p] due to a unit point force e_j at y[s] above the
    no-slip wall z = 0, with viscosity 1 (u = B f).  x: (P, 3), y: (S, 3)."""
    h = y[None, :, 2]
    r = x[:, None, :] - y[None, :, :]
    yi = y.copy(); yi[:, 2] *= -1.0
    R = x[:, None, :] - yi[None, :, :]
    rn = np.linalg.norm(r, axis=-1); Rn = np.linalg.norm(R, axis=-1)
    I = np.eye(3)
    S_r = I / rn[..., None, None] + r[..., :, None] * r[..., None, :] / rn[..., None, None] ** 3
    S_R = I / Rn[..., None, None] + R[..., :, None] * R[..., None, :] / Rn[..., None, None] ** 3
    R3, R5 = Rn[..., None, None] ** 3, Rn[..., None, None] ** 5
    Ri, Rk = R[..., :, None], R[..., None, :]
    e3i = I[2][None, None, :, None]; e3k = I[2][None, None, None, :]
    R3c = R[..., 2][..., None, None]
    D = h[..., None, None] * (I / R3 - 3 * Ri * Rk / R5) + e3i * Rk / R3 \
        - (I * R3c + Ri * e3k) / R3 + 3 * Ri * R3c * Rk / R5          # D[i, k]
    Mdiag = np.array([1.0, 1.0, -1.0])
    B = S_r - S_R + 2.0 * h[..., None, None] * D * Mdiag[None, None, None, :]
    return B / PI8


def ring_points(rho_s, theta_s, H, K):
    """Source points of rings at radius rho_s, polar angles theta_s about the centre (0,0,H); K points each."""
    vp = 2 * np.pi * (np.arange(K) + 0.5) / K
    T, V = np.meshgrid(theta_s, vp, indexing="ij")            # (Nr, K)
    pts = np.stack([rho_s * np.sin(T) * np.cos(V), rho_s * np.sin(T) * np.sin(V), H + rho_s * np.cos(T)], -1)
    return pts, V


def ring_basis(m, V):
    """Force directions for the three ring amplitudes (c_rho, c_phi, c_z): (Nr, K, 3 amplitudes, 3 comps)."""
    c, s = np.cos(V), np.sin(V)
    cm, sm = np.cos(m * V), np.sin(m * V)
    z = np.zeros_like(V)
    e_rho = np.stack([c, s, z], -1); e_phi = np.stack([-s, c, z], -1); e_z = np.stack([z, z, np.ones_like(V)], -1)
    return np.stack([cm[..., None] * e_rho, sm[..., None] * e_phi, cm[..., None] * e_z], axis=2)


class RingMFS:
    """Velocity and velocity-gradient operators of mode-m rings at given evaluation points."""

    def __init__(self, m, H, theta_s, rho_s=0.75, K=64):
        self.m, self.H = m, H
        self.pts, V = ring_points(rho_s, theta_s, H, K)
        self.basis = ring_basis(m, V)                                   # (Nr, K, 3, 3)
        self.Nr, self.K = len(theta_s), K

    def velocity_matrix(self, x):
        """A[p, i, q]: velocity component i at x[p] per unit ring amplitude q (q = 3*ring + amplitude)."""
        y = self.pts.reshape(-1, 3)
        B = blake(x, y)                                                 # (P, S, i, j)
        bas = self.basis.reshape(-1, 3, 3)                              # (S, amp, j)
        A = np.einsum("psij,saj->pisa", B, bas)                         # (P, i, S, amp)
        A = A.reshape(len(x), 3, self.Nr, self.K, 3).sum(axis=3)         # sum over ring points
        return A.reshape(len(x), 3, 3 * self.Nr)

    def gradient_matrix(self, x, h=1e-5):
        """G[p, i, j, q] = d u_i / d x_j per unit amplitude (central differences)."""
        G = np.zeros((len(x), 3, 3, 3 * self.Nr))
        for j in range(3):
            dx = np.zeros(3); dx[j] = h
            G[:, :, j, :] = (self.velocity_matrix(x + dx) - self.velocity_matrix(x - dx)) / (2 * h)
        return G

    def force_torque(self, H):
        """Force and torque exerted BY THE FLUID ON THE SPHERE per unit amplitude: minus the total ring force,
        torque about the centre (0, 0, H).  Returns F[3, q], L[3, q]."""
        f = self.basis.sum(axis=1) if False else None
        F = np.zeros((3, 3 * self.Nr)); L = np.zeros((3, 3 * self.Nr))
        rel = self.pts - np.array([0, 0, H])
        for a in range(3):
            fk = self.basis[:, :, a, :]                                 # (Nr, K, 3)
            F[:, a::3] = -fk.sum(axis=1).T
            L[:, a::3] = -np.cross(rel, fk).sum(axis=1).T
        return F, L


def sphere_frame(theta, vp):
    st, ct, sp, cp = np.sin(theta), np.cos(theta), np.sin(vp), np.cos(vp)
    er = np.stack([st * cp, st * sp, ct], -1)
    et = np.stack([ct * cp, ct * sp, -st], -1)
    ep = np.stack([-sp, cp, np.zeros_like(theta)], -1)
    return er, et, ep


def blake_pressure(x, y):
    """Pressure P[p, s, j] at x[p] due to a unit point force e_j at y[s] above the no-slip wall (viscosity 1):
    p = (1/4 pi) [ r_j/r^3 - R_j/R^3 - 2 h M_jk d/dR_k (R_3/R^3) ],  M = diag(1, 1, -1)  (Blake 1971)."""
    h = y[None, :, 2]
    r = x[:, None, :] - y[None, :, :]
    yi = y.copy(); yi[:, 2] *= -1.0
    R = x[:, None, :] - yi[None, :, :]
    rn = np.linalg.norm(r, axis=-1)[..., None]; Rn = np.linalg.norm(R, axis=-1)[..., None]
    dR3 = np.eye(3)[2][None, None, :] / Rn**3 - 3 * R[..., 2:3] * R / Rn**5      # d/dR_k (R_3/R^3)
    Mdiag = np.array([1.0, 1.0, -1.0])
    return (r / rn**3 - R / Rn**3 - 2 * h[..., None] * Mdiag * dR3) / (4 * np.pi)


def ring_pressure_matrix(mfs, x):
    y = mfs.pts.reshape(-1, 3)
    P = blake_pressure(x, y)                                            # (P, S, j)
    bas = mfs.basis.reshape(-1, 3, 3)                                   # (S, amp, j)
    A = np.einsum("psj,saj->psa", P, bas).reshape(len(x), mfs.Nr, mfs.K, 3).sum(axis=2)
    return A.reshape(len(x), 3 * mfs.Nr)
