# Research guide (Claude Doc, https://claude.ai/artifact/KxZeKc7Ac7Kh7HH6BvtU6u, dated 2026-12-07) — condensed copy

Author: Baraa A. Ahmed (single author).

1. Scope: stages A (floor only; validation vs 2021 EJMB/F, tests the 3D images), B (one wall + floor, L-corner; first
   new result), C (two walls + floor, channel; main result). Central tool: image of every Lamb mode (n, m) across a
   planar fluid–Brinkman stress-jump interface (generalizes 2021 m = 0). Sano & Hasimoto corner only as benchmark.
   Motivation: microchannels with hydrogel/membrane floors, filtration/deposition onto porous beds in confined channels,
   sedimentation in fractures above a porous bed.
2. Geometry: sphere radius a at origin, U = U e_z; Brinkman floor z < −z0; walls x = −d1 (B, C), x = d2 (C).
   Stokes in z > −z0, Brinkman (μe, k) in z < −z0. Floor: v and normal stress continuous, and
   (μe/ε) ∂v_t^(2)/∂z − μ ∂v_t^(1)/∂z = (βμ/√k) v_t, t = x, y (porosity factor included).
   Walls: option (i) continue into bed (v^(2) = 0 too) or (ii) end at the floor, bed beneath (simpler, less physical).
   Parameters: δ = z0/a − 1, h1 = d1/a, h2 = d2/a, α = a/√k, γ = μe/μ, ε, β.
3. Architecture: v^(1) = v^(s) + v^(B)[v^(s)] + Σ G^Brink(r, r_k)·f_k. Lamb solution to degree N; floor images by 2D
   Fourier transform in (x, y), transmitted decay exp(−√(κ² + α²/γ)|z + z0|); m = 0 must reproduce the 2021 Hankel
   solution; point forces behind the walls with the floor Green's function; least squares + SVD on r = 1 and wall
   patches. F = −4π∇(r³p_{−2}), T = −8πμ∇(r³χ_{−2}). Symmetry y = 0 (and x = 0 if d1 = d2).
4. Work plan: A1 images all (n, m), check m = 0; A2 code + validation incl. parallel translation (m = ±1 test);
   B corner Fz, Fx, Ty vs h1, δ, α, β; C centred and off-centre; convergence/conditioning study.
5. Results: Fz/(6πμaU) vs δ for several α, β, walls (do walls and permeable floor weaken/strengthen each other);
   corner coupling Fx, Ty (sign → drift toward/away from wall); channel drag vs width, off-centre drift; optional
   sedimentation trajectories in the L-corner; tables to 4 s.f.
6. Validation: h1, h2 → ∞ → 2021; k → 0 → Brenner (1961) (+walls); k → ∞, γ = 1, β → 0 → one wall (B) or
   Ganatos–Pfeffer–Weinbaum 1980 (C); z0 → ∞ one wall → Goldman–Cox–Brenner 1967; no floor two walls → Sano & Hasimoto.
   Checks: N and M convergence, patch size, offset δ_s, condition number, wall residual between nodes, small gaps.
7. Risks: novelty search (Bhattacharya–Bławzdziewicz–Wajnryb 2005–06; spheres in ducts/corners; 3D point force/sphere
   near Brinkman interface; Faltas, Sherief, Saad et al.); 3D floor images (verify to machine precision); corner
   regularity wall/porous floor (Moffatt not applicable); option (i)/(ii); cost of Fourier integrals; "why not BEM";
   journals: PoF, JFM if striking, EJMB/F.
8. Corrections to the original note: corner-only not novel; walls into bed need v^(2) = 0; images must be derived;
   corner regularity open; stress jump needs μe/ε; one geometry (motion along z, walls x = −d1, d2).
