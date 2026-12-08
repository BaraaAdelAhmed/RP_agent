"""Table 1 (tab:applications)
(The radii and capillary numbers are literature values typed in the table; only derived quantities are recorded.): dimensionless groups of the applications, from published measurements.

Every input below is quoted from the cited source (see notes/draft2_report.md, Table 1); derived permeabilities use
  K = mu * L_p * delta          (hydraulic permeance L_p of a layer of thickness delta),
  K = mu / R                    (hydraulic resistivity R),
  K = 1 / (alpha_c * C * rho_s) (specific cake resistance alpha_c, cake concentration C (v/v), solid density rho_s),
  K = K_s * mu / (rho * g)      (hydraulic conductivity K_s),
and alpha = a / sqrt(K) (eta = 1), eps_min = eta / alpha. Water: mu = 1e-3 Pa s; plasma: mu = 1.2e-3 Pa s.
"""
import pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from rp_agent.numbers import record

MU, MU_PL, RHO, G = 1e-3, 1.2e-3, 1000.0, 9.81
LMH_BAR = 1e-3 / 3600 / 1e5          # 1 L m^-2 h^-1 bar^-1 in m s^-1 Pa^-1
um = 1e-6


def R(name, v, fmt):
    record(name, v, fmt=fmt, desc="Table 1 (applications)")


def auto(v):
    """two significant figures; powers of ten outside [0.01, 1000)"""
    if v >= 1000 or v < 0.01:
        return "{:.1e}"
    return "{:.0f}" if v >= 10 else "{:.2g}"


def rng(prefix, lo, hi, fmt=None):
    R(prefix + "Lo", lo, fmt or auto(lo)); R(prefix + "Hi", hi, fmt or auto(hi))


def groups(prefix, a_lo, a_hi, K_lo, K_hi):
    al = a_lo / np.sqrt(K_hi); ah = a_hi / np.sqrt(K_lo)
    rng(prefix + "Alpha", al, ah)
    rng(prefix + "Eps", 1 / ah, 1 / al)


def main():
    # 1. oil drops on ceramic microfiltration membranes
    #    a: droplets of 1-95 um on the membrane (Tummons et al. 2016); Ca_pf 3.3e-8 to 2.9e-6 (same, stated);
    #    K: permeance 1468 L/(m2 h bar), top-layer thickness ~12 um (Qin et al. 2020) -> a lower bound for the layer.
    a = (0.5 * um, 47.5 * um)
    K = MU * 1468 * LMH_BAR * 12 * um
    R("AppMemK", K, "{:.1e}")
    groups("AppMem", *a, K, K)
    rng("AppMemCa", 3.3e-8, 2.9e-6, "{:.0e}")   # quoted from Tummons et al. (2016)
    # viscosity ratio of the hexadecane drops of Tummons et al.: n-hexadecane 2952.3 uPa s at 300 K, 0.1 MPa
    # (Meng et al. 2018, Table 4); water 853.7 uPa s at 300 K, 0.1 MPa (IAPWS 2008, Huber et al. 2009)
    R("AppKappaHex", 2952.3 / 853.7, "{:.2g}")
    # 2. polymer carriers near the endothelial glycocalyx
    #    a: carriers of 0.1-10 um diameter (Muro et al. 2008); K: 0.5 nm^2 (Dalwadi et al. 2020, Table I) and
    #    mu/R with R = 1e8 dyn s cm^-4 = 1e11 N s m^-4 (Secomb et al. 1998).
    a = (0.05 * um, 5 * um)
    K = (0.5e-18, MU_PL / 1e11)
    rng("AppGlyK", *K, "{:.1e}")
    groups("AppGly", *a, *K)
    # 3. bubbles near bacterial biofilms
    #    a: microbubbles of 1-10 um diameter (Batchelor et al. 2025); K: biofilm permeance 50-150 L/(m2 h bar) and
    #    thickness 50-150 um (Derlon et al. 2016).
    a = (0.5 * um, 5 * um)
    K = (MU * 50 * LMH_BAR * 50 * um, MU * 150 * LMH_BAR * 150 * um)
    rng("AppBioK", *K, "{:.1e}")
    groups("AppBio", *a, *K)
    #    Ca of a bubble rising by buoyancy (Hadamard-Rybczynski, U = rho g a^2 / (3 mu)) with the air-water
    #    surface tension 72.8 mN/m (as tabulated by Tummons et al. 2016)
    U = [RHO * G * r ** 2 / (3 * MU) for r in a]
    rng("AppBioCa", MU * U[0] / 0.0728, MU * U[1] / 0.0728, "{:.1e}")
    # 4. filter cakes (solid-particle cakes of calcium carbonate and talc; Mahdi et al. 2019): specific resistances
    #    5.9e10 and 7.4e11 m/kg, concentrations 0.41-0.53 and 0.19-0.26 v/v, densities 2.978 and 2.790 g/cm3 (the
    #    assignment of the two densities is taken both ways; the envelope is reported).
    Ks = [1 / (ac * C * rho) for ac, Cs in ((5.9e10, (0.41, 0.53)), (7.4e11, (0.19, 0.26)))
          for C in Cs for rho in (2790.0, 2978.0)]
    rng("AppCakeK", min(Ks), max(Ks), "{:.1e}")
    #    drops: the hexadecane emulsions of row 1 (a = 0.5-47.5 um) depositing on such a cake
    groups("AppCake", 0.5 * um, 47.5 * um, min(Ks), max(Ks))
    # 5. fine particles over a sand streambed (Fox et al. 2018): particles < 10 um, K_s = 0.12 cm/s.
    a = 5 * um
    K = 0.12e-2 * MU / (RHO * G)
    R("AppSandK", K, "{:.1e}")
    R("AppSandAlpha", a / np.sqrt(K), "{:.3g}")
    R("AppSandEps", np.sqrt(K) / a, "{:.2g}")


if __name__ == "__main__":
    main()
