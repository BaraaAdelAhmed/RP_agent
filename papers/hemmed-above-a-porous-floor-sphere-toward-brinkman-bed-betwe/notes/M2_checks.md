# M2 checks: side walls on the floor (channel solver)

Geometry h = 2, h1 = 2, h2 = 3; patch Y = 25, Z = 27; N = 10, mmax = 4. Forces in units of mu a U.

## Resistance symmetry (reciprocal theorem: Fx(Uz) = Fz(Ux))

| floor | layout (d0, grow, dc, gy) | sources | Fx(Uz) | Fz(Ux) | Fz(Uz)/6pi |
|---|---|---|---|---|---|
| rigid | 0.30, 0.35, -, - | 538 | -2.23901 | -2.23426 | -2.52449 |
| rigid | 0.22, 0.30, -, - | 728 | -2.23855 | -2.23808 | -2.52373 |
| Brinkman (ad=100, gam=1, S=5) | 0.30, 0.35, -, - | 538 | -1.89519 | -1.96507 | -2.41756 |
| Brinkman (ad=100, gam=1, S=5) | 0.30, 0.35, 0.05, 0.10 (zb=1) | 868 | -1.90005 | -1.89944 | -2.41681 |
| Brinkman (ad=100, gam=1, S=5) | 0.30, 0.35, 0.05, 0.10 (all rows) | 1450 | -1.89804 | -1.89606 | -2.41535 |

The Brinkman bed makes the wall foot a singular junction (the fluid slips and seeps along the bed up to the wall);
without foot-line refinement the symmetry error is 3.6%. A finer Green table (48/decade, 80 angles) changed nothing.

## Thermophoresis, alpha = 10, gamma = 1, beta = 0.5, kb = 2, k* = 10, Ct = 0.1, Cm = 0.05, Cs = 1.17

| layout | sources | Fx(Uz) | Fz(Ux) | Fz(Uz)/6pi | U*(Cb=0) | U*(Cb=1.17) | Oy (Cb=0) |
|---|---|---|---|---|---|---|---|
| 0.30, 0.35, 0.05, 0.10 | 868 | -1.61892 | -1.61809 | -2.20123 | 0.941662 | 0.929707 | -0.003007 |
| 0.22, 0.30, 0.04, 0.08 | 1240 | -1.61572 | -1.63373 | -2.20060 | 0.941771 | 0.930036 | -0.003003 |
| floor only (no walls) | - | - | - | - | 0.952690 | 0.931858 | - |

U* changes by 1e-4 to 3e-4 between layouts. Residuals: thermal 3.7e-4, flow (relative) 4-7e-3, max wall velocity 4e-3.
Runtime: Green table 490 s once per bed and kb (t_min = 0.03 with creep); about 70-90 s per flow solve (868 sources).

## Symmetry diagnostic before production (2026-12-10)

h = 2, h1 = 2, h2 = 3, N = 10, mmax = 4. "foot" = production layout (0.30, 0.35, 0.05, 0.10, zb = 1); "plain" = (0.30, 0.35).

| floor | layout | Ty(Uz) | Fz(Oy) | Fx(Uz) | Fz(Ux) | Fz(Uz) |
|---|---|---|---|---|---|---|
| rigid (Blake) | foot | +0.61028 | +0.60793 | -2.23017 | -2.37425 | -47.5776 |
| rigid (Blake) | plain | +0.61235 | +0.60865 | -2.23901 | -2.23426 | -47.5855 |
| alpha = 1000 | foot | +0.61084 | +0.60897 | -2.23493 | -2.23204 | -47.5624 |
| alpha = 1000 | plain | +0.60955 | +0.61006 | -2.22319 | -2.22818 | -47.5518 |
| alpha = 10 | foot | +0.62669 | +0.63040 | -1.90005 | -1.89971 | -45.5554 |
| alpha = 10 | plain | +0.62717 | +0.64411 | -1.89544 | -1.96688 | -45.5728 |

The foot band is needed with a Brinkman bed and is accurate there (symmetry 0.02-0.6 %); with the exact rigid (Blake)
floor it spoils only the lateral Ux solution (Fz(Ux) 6 % off), because foot sources sit almost on their own images.
Production has no exactly rigid channel case (alpha = 1000 is the near-rigid limit), so the production layout stands;
the validation's rigid row uses the plain layout.
