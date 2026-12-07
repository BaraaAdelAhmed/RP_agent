"""Published benchmark values used by the tests and validation tables.

Faltas, Sherief, Allam & Ahmed (2021), Eur. J. Mech. B/Fluids 90, 73-88 (author's PDF, inputs/Ra_Baraa_2021.pdf).
Normal translation of a slip sphere toward a Brinkman half-space with stress jump. Conventions of that paper:
  delta = a/h, alpha = a*sqrt(mu/(mu_e*K)), eta = sqrt(mu/mu_e), beta* = a*beta/mu,
  Wt = drag / drag of the same slip sphere in unbounded fluid.
"""
# Table 2: sigma = 0.1, beta* = 5. keys: (eta, alpha) -> {delta: Wt}; alpha=None means alpha -> infinity
FALTAS2021_TABLE2 = {
    (0.5, 0.001): {0.2: 1.131596, 0.4: 1.290499, 0.6: 1.473945, 0.8: 1.678100, 0.9: 1.785507},
    (0.5, 1.0):   {0.2: 1.218049, 0.4: 1.484103, 0.6: 1.815332, 0.8: 2.236976, 0.9: 2.492324},
    (0.5, 10.0):  {0.2: 1.238774, 0.4: 1.596395, 0.6: 2.173744, 0.8: 3.337909, 0.9: 4.699487},
    (0.5, 100.0): {0.2: 1.240275, 0.4: 1.607168, 0.6: 2.223571, 0.8: 3.625131, 0.9: 5.946882},
    (0.9, 0.001): {0.2: 1.020934, 0.4: 1.040778, 0.6: 1.057981, 0.8: 1.07167, 0.9: 1.077317},
    (0.9, 1.0):   {0.2: 1.182736, 0.4: 1.329485, 0.6: 1.447664, 0.8: 1.543305, 0.9: 1.585394},
    (0.9, 10.0):  {0.2: 1.235465, 0.4: 1.574184, 0.6: 2.081189, 0.8: 2.936344, 0.9: 3.6681},
    (0.5, None):  {0.2: 1.240417, 0.4: 1.608083, 0.6: 2.227444, 0.8: 3.646187, 0.9: 6.052888},
}
FALTAS2021_TABLE2_PARAMS = dict(sigma=0.1, beta_star=5.0)
# Table 1: sigma = 0.3, eta = 0.4, beta* = 5 (converged values)
FALTAS2021_TABLE1 = {
    1.0:  {0.1: 1.10520, 0.2: 1.22594, 0.4: 1.52407, 0.6: 1.93190, 0.8: 2.53197, 0.9: 2.96054, 0.99: 3.29125, 0.999: 3.32567},
    10.0: {0.1: 1.10778, 0.2: 1.23942, 0.4: 1.60088, 0.6: 2.19369, 0.8: 3.44193, 0.9: 5.05927, 0.99: 7.68163, 0.999: 8.06921},
}
FALTAS2021_TABLE1_PARAMS = dict(sigma=0.3, eta=0.4, beta_star=5.0)
