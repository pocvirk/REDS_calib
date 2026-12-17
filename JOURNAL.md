# Calibration journal (newest first)

Recipe labels as in the README: `<SF>_<FB>[_snx<k>]_t<t_SNII>[_<hydro>]`.

## 2026-12-14: young-star refinement (fid2_ysr15n1) to z = 5
- New dyablo switch `[amr] refine_young_stars` (REDS_hydro 30df34c2): blocks with stars < 15 Myr (+ neighbours) held at level 10. Box B twin of fid2.
- z = 5: stars -5%, global f_esc 0.066 -> 0.093 (ray-traced), reionization earlier by dz 0.2-0.5 (x_HII 0.956 -> 0.994 at z = 5); early (z > 8) +24-35% stars in small halos with unchanged f_esc. Cost ~1.3x.
- `comparisons/compare_ysr/` (full dashboards z = 10.11-5), `maps/ysr15n1_vs_fid2/` (44 halo maps: N_H + stars, T, x_HI, AMR level).

## 2026-12-08: box C c_rad 0.1c reached z = 5
- `boxC_h2_eps0.03n0.5c0.1_mech_snx2_ssp300_crad0.1` (8 cMpc/h, 8 nodes, f = 1) done to z = 5 (31 jobs incl. a dead-watcher restart on 12-07).
- vs 0.01c (`comparisons/compare_boxC_crad_z5.9`, `_z5.0`): x_HII(z = 7 / 6 / 5.5 / 5) = 0.50 / 0.96 / 1.00 / 1.00 at 0.1c vs 0.32 / 0.60 / 0.78 / 0.94 at 0.01c; z(x = 0.5) = 6.99 vs 6.29; 0.1c overlaps at z(x = 0.99) = 5.89, 0.01c never reaches 0.99 by z = 5. Gamma_ion(z = 5) 4.3e-13 vs 6.8e-14 s^-1.

## 2026-11-30 (later): telecon slides
- `talks/2026-12-01_calibration_telecon/talk.pdf` (beamer): the calibration story for the 2026-12-01 telecon. New figures: MEGATREND summary vs SN energy (`megatrend.png`), c_red 0.1c/0.01c ratios for both codes (`crad_ratio.png`), x_HII(z) along the path to the fiducial (`path_xhii.png`), fiducial 4 vs 8 cMpc/h at z = 5 (`box_*_z5.png`).
- z = 5 dashboards done for `h2_eps0.03_mech_snx2` and `h2_eps0.03n0.5c0.1_mech_snx2` (production hydro, M_max 100): x_HII 0.30 / 0.44. Path to the fiducial at z = 5 (M* [1e9], global f_esc, escaping [1e52/s], x_HII): const 0.01 thermal 11.0 / 0.006 / 6.0 / 0.31; const 0.03 mech 2x 1.81 / 0.023 / 5.0 / 0.30; sqrt(n) thermal 6.98 / 0.035 / 34.5 / 0.96; sqrt(n) mech 2x 1.19 / 0.052 / 7.6 / 0.44; fiducial (M_max 300 SSP) 1.38 / 0.061 / 16.9 / 0.96. const -> sqrt(n) at mech 2x is a full MEGATREND step (0.66x stars, f_esc x2.3, more x_HII); M_max 300 then gives x2.2 escaping photons at ~same M*.
- Mech vs thermal maps (same halos, production hydro, z = 7.33; `talks/.../figs/maps_fb_*`): f_esc per halo either way (0.07/0.11, 0.11/0.11, 0.17/0.20, 0.17/0.12 for Mh 7.8e9 - 1.6e9), M* 0.65-0.76x with mech; thermal fills the halo with 1e5-1e6 K gas. PO: with the same hydro scheme thermal and mech give the same f_esc; the f_esc jump came from the hydro (z = 9 porosity maps: 0.03 -> 0.16 mech, 0.012 -> 0.15 thermal in a 2e9 Msun halo). Mech buys fewer stars and resolution robustness.
- 64 cMpc/h slide switched to 8192 nodes (PO): MG on 32768 GPUs, rest on 65536, node-h x1.25 / wall-clock x0.62 vs 4096 nodes -> 1.7 / 3.1 / 8.3 M node-h, 9 / 16 / 42 days.
- Launched `h2_eps0.03n0.5c0.1_snx2_ssp300_fid2` (2026-11-30 04:50, 1 node, job 6037469): thermal twin of the redefined fiducial (PO: tempted by a thermal fiducial). Ini in `inis/fiducial/`.
- 64 cMpc/h at box C resolution, 0.1c, f = 1, to z = 5 (slide): 650 node-h (box C 0.1c projection) x 512 x S_steps (8 -> 64: 2.2 / 3.4 / 8) x W_step (8 -> 4096 nodes: 1.9 / 2.2 / 2.5, from pure-DM weak scaling 4.3x/step with gravity 20-25% of the loop) = 1.4 / 2.5 / 6.7 M node-h, 14 / 25 / 68 days on 4096 nodes; f = 0.25: x2.6.
- Citations checked against the papers: SPHINX (Rosdahl+18) uses the Federrath & Klessen 2012-type turbulent SF of Kimm+17 / Trebitsch+17 and mechanical FB (Kimm+15) with eta 0.2, m_SN = 5 Msun = exactly our snx2 (4e49 erg/Msun; SPHINX spreads SNe over 50 Myr); Agertz+13 used eps_ff 10% in molecular gas (not 1%); Deparis+19 = I-front speeds at reduced c, Ocvirk+19 = post-overlap x_HI ~ 1/c_red; MEGATRON: Katz+24 = model paper, Choustikov+26 = LyC/reionization (fastest: eps_ff 100% + hypernovae; delays 2.5 / 4 / 11 Myr).
- New numbers on the way: at 0.1c both codes end reionization Delta z ~ 0.4-0.5 earlier (z(x_HII = 0.9): dyablo 5.09 -> 5.63, RAMSES 5.25 -> 5.67) with the same escaping photon budget (I-front speed in the IGM at reduced c). 8 cMpc/h at z = 5: M* per volume x1.8 but escaping photons x1.1 (f_esc ~0.04 in > 1e10 Msun halos), x_HII 0.94 vs 0.96; f_esc(Mh) steeper above 1e9.5 than in 4 cMpc/h.

## 2026-11-30: fiducial redefined; dyablo vs RAMSES cost at 8 cMpc/h, 0.1 c
- **PO: the fiducial is now the calibration run + `da = 1.01`, `rt_subcycling_dt_fraction = 1`, `reion_accel = true`** (ini `inis/fiducial/fiducial_production_template.ini`). The calibration run itself is "fiducial v1". [`FIDUCIAL_SETUP.md`](FIDUCIAL_SETUP.md) updated. No full 4 cMpc/h run of the new fiducial yet.
- da test plot (`comparisons/compare_da_test.png`): with da 1.01, reion_accel tracks v1 (star count 1.00-1.05 of v1 from a = 0.07 to 0.077); with da 1.05 it stays 13-15% low to z = 5. Box C 0.1 c (all three switches) sits at 0.94-1.00 of box C 0.01c from a = 0.058 to 0.085, x_HII 10-15% higher.
- Measured cost, 4 cMpc/h to z = 5: dyablo v1 0.01 c 28 node-h (1 node); dyablo 0.1 c f 1 85 node-h (8 nodes; 36.9k steps vs 66.9k for v1, because f = 1 lets the step reach the hydro dt); RAMSES-RT 0.01 c 41 node-h, 0.1 c 144 node-h (8 nodes, 448 CPU ranks, GPUs idle).
- Box C 0.1 c (new switches) runs at the same pace as box C 0.01 c v1: a = 0.0847 after 5 jobs (80 node-h) vs 0.0864 for v1, with 0.68x the steps at ~1.45x the cost per step. Late steps are hydro-limited in both, so the projection is ~550-750 node-h to z = 5 (v1 0.01 c: 392), below the earlier 850 estimate.
- RAMSES-RT box C 0.1 c (not run): 8x the cells; with per-level time steps the step count should grow less than dyablo's 1.5-2.5x, so ~8-12x the 4 cMpc/h cost = ~1150-1700 node-h. dyablo is ~2x cheaper in node-h at 8 cMpc/h, 0.1 c; at 4 cMpc/h it is ~1.7x cheaper (85 vs 144, same node count).

## 2026-11-29 (15:00): fiducial setup documented; time-stepping switches da, rt_subcycling_dt_fraction, reion_accel
- New [`FIDUCIAL_SETUP.md`](FIDUCIAL_SETUP.md): every switch of the fiducial, with evidence and traps; template for new runs in `inis/fiducial/`.
- **rt_subcycling_dt_fraction 1 adopted** (was 0.25). Iliev+09 Test 7 with the production hydro (`idealised_test_cases/t5_iliev7_rt_subcycling/`): f = 1 relative error 12% max / 0.18% median in x_HI, no front shift, clump neutral mass -1.3%; RAMSES-RT rt_nsubcycle 1000 gives similar errors. The old f dependence came from Test 7 runs made before rho_HII was advected by the hydro. Cosmological twin at 0.1 c (`compare_f1`): x_HII(z) within dz 0.02, M* -1 to -3.6%, f_esc within noise, 85 vs 225 node-h.
- **da 1.01 adopted** (was 1.05). reion_accel (and f = 1) remove the RT limit on the pre-first-star steps, which then use da = 1.05: first star at a = 0.0516 vs 0.0493, SF history ~2% late in a, -13% M* to z = 5. da 1.01 restores the fiducial (a = 0.067: 260 stars vs 238 fiducial, 177 with da 1.05); ~0.2% more steps. The fiducial itself (0.01 c, f 0.25, reion_accel off) was not affected.
- Consequence: the earlier "0.1 c forms 15-20% fewer stars" (2026-11-26) was mostly reion_accel. The clean pair `_raccel` vs `_crad0.1`: M* -2 to -7%, global f_esc +10-20% at z >= 5.9. RAMSES-RT `fidmech_c0.01` vs `_c0.1` (identical namelists but rt_c_fraction): M* +3 to +6%, f_esc -13 to -18% at z >= 5.9; both codes reionize identically at 0.1 c. Open question (`comparisons/compare_crad_codes`, `ramses_box_cmp_fidmech_c0.1`).
- RT method: dyablo M1 uses a GLF flux (fixed), first order, recombination photons re-emitted; the RAMSES cosmological twins use `glf` and `rt_otsa=.false.` too. Only the Test 7 namelist (copied from the RAMSES tests dir) used `hll` + OTSA, hence its sharper shadows. GLF keeps point sources isotropic (HLL gives axis-aligned artefacts).
- level_max 9 test (`compare_lmax9`): mech M* x1.04 / 1.23 / 1.50 at z 7.33 / 5.9 / 5, thermal x1.51 / 2.88 / 2.87; f_esc drops at lower resolution for both -> mech FB kept.
- Box C (8 cMpc/h) at 0.1 c restarted from the ICs with f = 1, reion_accel, da 1.01 (8 nodes, ~850 node-h).

## 2026-11-26 (06:50): z = 5 twins; 8 cMpc/h bright-end UV LF excess = detection effect (mock JWST photometry)
`comparisons/compare_twins_z5.00`, `comparisons/fiducial_twins/budget_twins_z5.00*`, `comparisons/boxC_lf_postproc/` (+ `mock_photometry/`,
`scripts/`). Fiducial: smooth SF eps0.03 (n/n_th)^0.5, mech FB 2x SN, t_SNII 10 Myr, M_max 300 (closest MEGATRON recipe: smooth).
All post-processing; nothing changed in dyablo.
- **z = 5 twins** (fiducial / thermal / constant eps): x_HII 0.96 / 0.998 / 0.88; M* 1.38e9 / 2.11e9 / 1.80e9 Msun; global f_esc 0.061 /
  0.061 / 0.039; f_esc at Mh 10^9.5-10: 0.091 / 0.067 / 0.035. Thermal: 50% more stars, same global f_esc. Constant eps: steepest
  f_esc(Mh) (x10 from 10^8 to 10^10; high-mass end in the CoDa target range) but f_esc(1e9) ~ 0.1 vs target 0.5 -> latest reionization.
- **8 cMpc/h UV LF at z 6.69** (and 6.29, 7.33): intrinsic LF 2-3x above the data at M_UV -17.5 to -19.5 (our bright end).
  - Not a halo excess: FoF (b = 0.15) halo counts = 0.9-1.1x Tinker08 at 1e9-3e10 Msun.
  - Metallicity: negligible. Z = 0.001 -> 0.02 dims by 0.17-0.23 mag; JWST MZRs (Curti+24, Nakajima+23, Chemerynska+24) give
    Z ~ 0.001-0.003, i.e. our baseline (+-0.04 mag).
  - Dust laws: too weak. Park+26 (CoDa III, Ocvirk+25 calibration) acts only at M_UV < -21; Meurer+99 + Bouwens+14 beta(M_UV) gives
    0.27 mag at < -18; Casey+26 A_UV(M*, z) <= 0.14 mag. Needed: 0.6-0.8 mag at M* ~ 1e8, where z > 6 galaxies are nearly dust-free.
  - UV light is extended: r_half ~ 1-3 pkpc (all R200 stars, ~10 dx_min, resolved), light-weighted ages 5-8 Myr; a 1 pkpc aperture
    dims by 1.5-1.9 mag.
  - **Mock NIRCam photometry** (full-box 0.03" images, Moffat PSF, white noise at CEERS / JADES / GLIMPSE depth + GLIMPSE lensed
    mu 5 / 20, photutils detection, deblending, Kron photometry, S/N_ap > 5, false sources subtracted): bright galaxies keep 45-90%
    of their light above the isophote, split into 3-15 sources, main source 0.3-0.7 mag fainter than the true total. The detected LF
    brighter than -18 sits on the data at z 6.29, 6.69, 7.33; lensed GLIMPSE (mu 20) tracks the lensed data down to -14.5.
  - Sizes: detected cores 0.4-0.8 pkpc at -18 to -19 (upper half of the Kawamata+18 band, 2x Yang+22). Non-parametric sizes
    (Curtis-Lake+16 / Varadaraj+24 method, 5 sigma pixels): 0.17-0.30 pkpc at JADES depth = on Kawamata+18 / Yang+22, rising
    x3-4 to the deepest variant. Intrinsic sizes ~3x too large, as in THESAN (Shen+24); a JWST-like SB cut also brings THESAN-ZOOM
    (McClymont+25) to within 0.1-0.2 dex of the data.
  - Conclusion: the bright-end LF excess and the large sizes are largely what JWST would not see (diffuse light below the isophote).
    No LF-based reason to retune SF / FB; f_esc(Mh) remains the open problem.
- Status: c_rad 0.1c z 5.04 (x_HII 1.00, ending), 8 cMpc/h z 6.14 (0.55). FB campaign (7 runs) unchanged, all done. No crashes.

## 2026-11-26 (00:50): c_rad 0.1c at z = 5.90; thermal twin done at z = 5
`comparisons/fiducial_twins/crad_sfr_*.png`, `comparisons/compare_twins_z5.90` (fiducial, thermal, c_rad 0.1c). Fiducial: smooth SF
eps0.03 (n/n_th)^0.5, mech FB 2x SN, t_SNII 10 Myr, M_max 300 (closest MEGATRON recipe: smooth).
- c_rad 0.1c vs 0.01c at z = 5.90 (box x_HII ~ 0.6): for the first time the 0.1c SFR is lower in every Mh bin at once
  (0.79-0.87x from 10^8 to 10^10 Msun, 0.62x at 10^7.5-8); M* 4.65e8 vs 5.70e8 Msun; f_esc RT 0.135 vs 0.120. Still within the
  snapshot-to-snapshot scatter of earlier z (0.65-1.25), so a hint, not a detection; z = 5 (end of the 0.1c run) will tell.
- Thermal twin `eps0.03n0.5c0.1_thermal_snx2_t10` finished at z = 5 (x_HII 0.998, vs fiducial 0.96). Constant eps at z = 5.01
  (0.87). The z = 5 comparison (fiducial, thermal, constant eps) runs automatically when constant eps ends (`twins/z5_watch.sh`).
- Status: c_rad 0.1c z 5.78 (x_HII 0.83), 8 cMpc/h z 6.86 (0.35). No crashes.

## 2026-11-25 (18:50): c_rad 0.1c at z = 6.69; 8 cMpc/h UV LF at z = 7.33
`comparisons/fiducial_twins/crad_sfr_*.png`, `comparisons/compare_twins_z6.69` (now 4 runs incl. c_rad 0.1c),
`comparisons/box_size_4_vs_8mpc/uvlf_boxC_z8.52_8.09_7.33.png`. Fiducial: smooth SF eps0.03 (n/n_th)^0.5, mech FB 2x SN,
t_SNII 10 Myr, M_max 300 (closest MEGATRON recipe: smooth).
- c_rad 0.1c vs 0.01c at z = 6.69 (box x_HII ~ 0.35-0.4): SFR(Mh) identical from 10^7.1 to 10^9.9 Msun; the 10^7.5-8 bin
  (0.82-0.91 before) is now 1.10. No radiative-suppression difference between the two c values so far.
- 8 cMpc/h UV LF at z = 7.33: reaches M_UV ~ -19.3; 1.5-2x above Bouwens+21/22 and Harikane+25 at -17 to -19 (edge of the
  Poisson band, few objects per bin); faint end (-13 to -16) in line with the Bouwens+22 lensed points, Atek+26 GLIMPSE ~3x
  higher at -13 to -14. Bright-end excess growing slowly since z = 8.09.
- Status: all 4 follow-ups queued since 15:47 (Frontier: est. start 19:30). thermal z 5.09 (x_HII 0.995), constant eps z 5.41
  (0.71), c_rad 0.1c z 6.28 (0.57), 8 cMpc/h z 7.20 (0.28). No crashes.

## 2026-11-25 (12:50): radiative suppression test, c_rad 0.01c vs 0.1c (Ocvirk+16 SFR(Mh))
`comparisons/fiducial_twins/crad_sfr_mh.png`, `crad_sfr_z.png`, `crad_sfr.txt` (mean SFR over the last 10 Myr of all halos in a
Mh bin, from the dashboard; `runs/reio_v2/twins/sfr_mh.py`). Fiducial: smooth SF eps0.03 (n/n_th)^0.5, mech FB 2x SN, t_SNII 10 Myr,
M_max 300 (closest MEGATRON recipe: smooth).
- c consistency checked: every module reads `[rad] c_rad` (M1 transport, RT dt, Chem_Ramses chemistry in physical units,
  AveragesLogger), so the photoionization / heating rates use the same reduced c as the transport. reion_accel only skips RT
  before the first star.
- The fiducial shows the Ocvirk+16 kink: from z = 10 to 5, <SFR> drops x2-3 at 1e9 Msun but x40-100 below ~10^8.3 Msun,
  faster after z ~ 7 (x_HII > 0.3). Kink at lower mass than CoDa I/II (higher resolution, but different SF + SN FB recipe).
- 0.1c vs 0.01c at z = 10.1 - 7.3: no kink difference yet. The SFR ratio scatters 0.65-1.25 between snapshots (run-to-run
  noise); only the 10^7.5-8 bin is steadily lower (0.82-0.91). The earlier "stronger radiative feedback at 0.1c" reading
  (15% fewer stars) is withdrawn: within noise, no mass trend. The real test is z <= 6.7 (0.1c run at z 6.65; added
  automatically by `twins/crad_watch.sh`).
- Status: all 4 follow-ups queued since 10:25 (Frontier: est. start 15:00). thermal z 5.35 (x_HII 0.95), constant eps z 5.72
  (0.59), c_rad 0.1c z 6.65 (0.41), 8 cMpc/h z 7.42 (0.25). No crashes.

## 2026-11-25 (09:30): fiducial vs its 3 twins (thermal FB, constant eps, c_rad 0.1c), z = 8.09 - 5.90
`comparisons/compare_twins_z{8.09,7.33,6.69,5.90}`, `comparisons/fiducial_twins/` (f_esc vs Mh / M* / M_UV, photon budget by Mh,
UV LF z 6-8 with the new compilation). Fiducial: smooth SF eps0.03 (n/n_th)^0.5 <= 0.1, mech FB 2x SN, t_SNII 10 Myr, M_max 300,
c_rad 0.01c (closest MEGATRON recipe: smooth). 4 cMpc/h; each twin changes one thing.

| z = 7.33 | M* [Msun] | f_esc RT (global) | f_esc RT, Mh 10^9.5-10 | x_HII |
|---|---|---|---|---|
| fiducial `eps0.03n0.5c0.1_mech_snx2_t10` | 1.60e8 | 0.19 | 0.095 | 0.20 |
| thermal FB `eps0.03n0.5c0.1_thermal_snx2_t10` | 2.27e8 | 0.15 | 0.080 | 0.27 |
| constant eps `eps0.03_mech_snx2_t10` | 1.90e8 | 0.12 | **0.041** | 0.18 |
| c_rad 0.1c `eps0.03n0.5c0.1_mech_snx2_t10_crad0.1` | 1.36e8 | 0.21 | 0.116 | 0.22 |

- **Thermal FB:** 1.3-1.45x the stars at every z, f_esc 10-20% lower; x_HII ahead by ~0.1 (more stars win). Same f_esc(Mh)
  shape. Mechanical FB does real work in limiting SF.
- **Constant eps (no sqrt(n) boost):** 1.15-1.25x the stars, global f_esc 0.6-0.7x, x_HII behind by 0.03-0.08. The f_esc(Mh)
  slope is **steeper**: f_esc(10^9.5-10) 0.045 / 0.041 / 0.050 at z 8.09 / 7.33 / 6.69 (fiducial 0.087 / 0.095 / 0.107),
  0.034 at 10^10-10.5 (z 6.69). This is the CoDa direction at the massive end (f_esc(1e10) ~ 0.02-0.05), but f_esc(1e9) also drops
  (0.12-0.13 vs 0.17-0.18; target ~ 0.5). The sqrt(n) term helps massive halos leak (SF concentrated in the densest clumps).
- **c_rad 0.1c (reion_accel on):** 0.8-0.85x the stars, global f_esc 1.1-1.15x, x_HII about the same or slightly ahead. With
  0.01c the fiducial overstates M* by ~15% and understates f_esc by ~10%: worth keeping in mind for the 8 cMpc/h recipe.
- UV LF: all four within errors of each other at z ~ 6-8; same faint-end deficit against the lensed points. Gamma: indistinguishable.
- None of the twins fixes the flat f_esc(Mh). Constant eps is the only step in the right direction at high mass.
- Status: thermal twin z 5.6 (x_HII 0.85), constant eps z 6.0 (0.48), c_rad 0.1c z 6.9 (0.31), 8 cMpc/h z 7.7 (0.20). No crashes.

## 2026-11-25 (06:45): box size: the 4 cMpc/h calibration does not hold in 8 cMpc/h
`comparisons/compare_box_z8.52`, `comparisons/box_size_4_vs_8mpc/` (fiducial reio model: smooth SF eps0.03 (n/n_th)^0.5, mech FB
2x SN, t_SNII 10 Myr, M_max 300; closest MEGATRON recipe: smooth)
- Same physics, same resolution, 4 vs 8 cMpc/h (no setup difference besides box size, levels and seed). Identical to z ~ 12, then
  the 8 cMpc/h box pulls ahead: stars per volume x2.8, photon rate x3.2, x_HII x1.36 at z = 8.4.
- The 4 cMpc/h box is a median region: in 4 cMpc/h octants of the 8 cMpc/h box the stellar mass ranges 0.3-13x the 4 cMpc/h box
  (median 0.8); the 2 octants with +27% DM hold 81% of the stars (9 halos > 1e10 Msun, none in the 4 cMpc/h box).
- f_esc(Mh) is the same in both boxes (per-halo physics converged): ~0.5 at 1e8, 0.25 at 1e9, 0.09 at 1e10 Msun. Too flat compared
  with the CoDa target (f_esc(1e9) ~ 0.5, f_esc(1e10) ~ 0.02-0.05). In 8 cMpc/h the 9 halos > 1e10 give 32% of the escaping
  photons (4 cMpc/h: 0%).
- UV LF (new JWST + HST + lensed compilation, 265 points incl. Atek+26 GLIMPSE z~7, Bouwens+22 HFF): at z = 8.09 the 8 cMpc/h box
  matches the bright end within errors (to M_UV -19.3); the faint end (-12 to -15) is 3-10x below the lensed z~8 points in both
  boxes. Bright-end excess expected to grow by z ~ 7-6 (watched automatically).
- Conclusion (PO): calibration boxes must be 8 cMpc/h; 4 cMpc/h does not show what the sub-grid model does to massive halos.
  Next: a recipe with bursty SF in small halos and smooth, inefficient SF in big ones (options under discussion).
- Follow-ups: thermal twin z 6.0 (x_HII 0.72), constant eps z 6.4 (0.37), c_rad 0.1c z 7.25 (0.24), 8 cMpc/h z 7.95 (0.17). No crashes.

## 2026-11-25 (01:00): FB campaign complete (all 7 runs at z = 5); final series B comparison
`comparisons/compare_fbw_B_z5.00` (now 2x / 5x / 10x), `fbw_trend/fbtrend_a0.167.*`
- **Series B (bursty SF; closest MEGATRON recipe: bursty, also high eps; t_SNII 3) at z = 5:** 2x / 5x / 10x: M* 1.9e9 /
  3.7e8 / 1.2e8 Msun, f_esc RT 0.012 / 0.027 / 0.124, x_HII **0.116 / 0.091 / 0.088**. f_esc keeps rising with FB, but not
  enough to offset the lost stars: escaping rates 5.1 / 1.8 / 0.44e52 ph/s. Both steps are partial (more stars win on x_HII).
- **Campaign result (final):** stronger FB always lowers M* and raises f_esc (both series, every z). The full MEGATRON trend
  (x_HII also rising) appears only in series B at z >= 7.3 (10x vs 5x); by z = 5.9 B's FB strength is neutral for x_HII, and
  at z = 5 it is reversed (weakly). Series A shows only the partial trend at every z (x_HII 0.96 / 0.41 / 0.14 for 2x / 4x /
  10x at z = 5). In our 4 cMpc/h box, f_esc rises too slowly with FB (dlog f_esc / dlog M* -0.5 to -1.3, needs < -1 on both
  estimates) for the MEGATRON trend to survive to the end of reionization. M_max 300 vs 100: 1.8-1.9x the x_HII at fixed M*.
- Production `h2_eps0.3_mech_n10_snx2_t10` (t_SNII scan) done: x_HII 0.59 at z = 5.
- Fiducial follow-ups (run index): thermal twin z ~ 7.7, constant eps z ~ 8.0, c_rad 0.1c (8 nodes) z ~ 8.4, 8 cMpc/h box z ~ 9.3.
  No crashes.

## 2026-11-24 (19:00): series B 5x done at z = 5; node-scaling tests for the c_rad 0.1c run
`comparisons/compare_fbw_B_z5.00` (2x and 5x; 10x at z = 5.04 will be added by the watcher), `fbw_trend/fbtrend_a0.167.*`
- **Series B (bursty SF; closest MEGATRON recipe: bursty, also high eps; t_SNII 3) at z = 5:** 2x / 5x: M* 1.9e9 / 3.7e8 Msun,
  f_esc RT 0.012 / 0.027, x_HII **0.116 / 0.091**. Partial step (f_esc anticorrelated with M*, slope -0.5), more stars win on
  x_HII. B ends 8-10x below A 2x (0.96): bursty SF with high eps traps its photons (f_esc 1-3%) and no B run gets near overlap.
- **Campaign summary so far:** the MEGATRON trend in full (stronger FB -> lower M* and higher x_HII) appears only in series B at
  z >= 7.3 (10x vs 5x); at z <= 6.7 B is flat or partial. Series A shows only the partial trend at every z (2x > 4x > 10x in
  x_HII). M_max 300 vs 100 gives 1.8-1.9x the x_HII at fixed M*.
- **c_rad 0.1c run speed (fiducial follow-up):** this morning it ran ~30x faster on 8 nodes than on 1 node. Short tests from
  its checkpoints (dyablo timer tables, `runs/reio_v2/nodescan/`) split this into (a) a real 1 -> 8 node gain of 5.4x over
  iterations 400-500, driven by the chemistry (SourceUpdate 408 s -> 30 s, 14x: likely load imbalance of the stiff chemistry
  around the first sources) and 2.5x over 500-538; and (b) a further ~3x slowdown of this morning's 1-node jobs that does not
  reproduce now (cause unknown). GPU-aware MPI, OpenMP threads and the averages writer are not the cause; IPC on crashes.
  The c_rad 0.01c fiducial is 2x faster on 8 nodes (4x more node-hours), so 1 node stays right for the c = 0.01c runs.
- Production `h2_eps0.3_mech_n10_snx2_t10` at z = 5.03. No campaign crashes.

## 2026-11-24 (12:50): series B at z = 5.9 (FB strength no longer matters for x_HII); M_max pair at z = 5.9 / 5; fiducial follow-ups launched
`comparisons/compare_fbw_B_z5.90`, `compare_fbw_M_z5.90`, `compare_fbw_M_z5.00`, `compare_fbw_A_z5.00`, `fbw_trend/fbtrend_a0.{145,167}.*`
- **Series B (bursty SF; closest MEGATRON recipe: bursty, also high eps; t_SNII 3) at z = 5.90:** 2x / 5x / 10x:
  M* 8.4e8 / 1.9e8 / 7.4e7 Msun, f_esc RT 0.021 / 0.16 / 0.24, x_HII **0.064 / 0.055 / 0.056**. f_esc compensates M*
  almost exactly: the escaping photon rates are 3.8 / 5.5 / 3.0e52 ph/s and the three x_HII(z) curves lie on top of each
  other. Formally 10x vs 5x is still a "full" MEGATRON step (x 0.0556 vs 0.0546), but the difference (2%) is noise; 2x has
  the highest x_HII (partial step 5x vs 2x). So series B shows the f_esc-M* anticorrelation at every z, and a full trend only
  at z >= 7.3; at z <= 6.7 FB strength is neutral for x_HII. All B runs stay far below the z ~ 7 constraints (x_HII < 0.07
  at z = 6). B 2x ended at x_HII 0.12 (z = 5).
- **Series A (smooth SF; closest MEGATRON recipe: smooth; t_SNII 10) at z = 5 (run end, all done):** 2x / 4x / 10x M*
  1.4e9 / 2.7e8 / 5.9e7, f_esc RT 0.061 / 0.17 / 0.35, x_HII **0.96** / 0.41 / 0.14 (partial trend at both steps, slopes
  -0.62 / -0.48).
- **M_max 100 vs 300 (smooth, mech 4x SN, t_SNII 10):** same M* (2.8e8 / 2.7e8 at z = 5), the M_max 300 run has 1.4x the
  intrinsic photon rate, a higher f_esc (0.17 vs 0.14) and **1.8-1.9x the x_HII**: 0.23 vs 0.41 at z = 5, 0.12 vs 0.23 at z = 5.9.
- **Fiducial model:** PO chose A 2x (`h2_eps0.03n0.5c0.1_mech_snx2_ssp300`) as the fiducial. Four follow-up runs started
  08:13 to test the physics choices around it (run index): thermal twin (FB type), constant eps 0.03 (is the sqrt(n) SF law
  needed?), c_rad 0.1 c from the ICs (reion_accel on), and an 8 cMpc/h box (512^3, same resolution, 8 nodes). At 12:50 they
  are at z ~ 13 / 13 / 16.6 / 15.
- **c_rad 0.1 c is slow:** after the first stars the radiation step is ~1/1000 of the hydro step, so each hydro step needs
  hundreds of RT subcycles (~50 min per 100 iterations on 1 node). Speed test from the same checkpoint (iterations 400 -> 500):
  1 / 2 / 4 / 8 GPUs took 39 / **28** / 36 / 54 min, so the run is communication-bound and 2 GPUs is fastest. An 8-node job is
  being timed; the run will then move to the fastest layout. First relaunches lost ~2.3 node-hours (no checkpoint within
  the 2 h job, then an inline ini comment, which dyablo's ini parser rejects).
- Production `h2_eps0.3_mech_n10_snx2_t10` at z ~ 5.5. No campaign crashes.

## 2026-11-24 (07:00): series A, M_max pair finished at z = 5; A 2x reionizes the box (x_HII 0.96)
`comparisons/compare_fbw_A_z5.90`, `compare_fbw_B_z6.69` (10x added), `fbw_trend/fbtrend_a0.{130,145}.*`
- **Final x_HII at z = 5 (volume / mass):** A 2x **0.96 / 0.88**, A 4x 0.41 / 0.43, A 10x 0.14, M_max 100 twin of A 4x
  0.23 / 0.28. The h2 production runs with mechanical FB ended at 0.22-0.44 (thermal 0.96), so A 2x is the first
  mechanical-FB run to reach near-overlap. Its x_HII(z) goes through Hoag+19, the lower part of Mason+18 / Davies+18 at
  z ~ 7 (0.25) and rises to 0.62 at z = 5.9.
- **Series A at z = 5.90 (nearest snapshot to z = 6):** M* 5.7e8 / 1.4e8 / 3.9e7 Msun, f_esc RT 0.12 / 0.27 / 0.48,
  x_HII **0.62** / 0.23 / 0.10. Partial MEGATRON trend at both steps (slopes -0.57 / -0.45); more stars still win on x_HII.
  2x UV LF on Bouwens+16 / Bouwens+14 from M_UV -13 to -18; SMHM ~0.3-0.5 dex above the extrapolated Behroozi+19 at 3e9-1e10
  Msun (4x on it). 2x halo f_esc falls from ~0.5 at 1e8 to 0.05 at 1.3e10 Msun, the CoDa value at 1e10.
- **Open issues for A 2x:** tau_e = 0.042, below Planck+18 (0.054 +- 0.007). **Gamma is low:** the x_HII > 0.99 mean is ~4e-14 s^-1 at
  z = 5-6 (Gamma_V/x_V the same once the box is ionized), ~1-1.3 dex below the Calverley+11 / D'Aloisio+18 values.
  The box is ionized, but the emissivity or mean free path is too low for the observed post-overlap UVB.
- **Series B at z = 6.69 with 10x:** M* 4.4e8 / 1.1e8 / 4.6e7, f_esc 0.02 / 0.11 / 0.15, x_HII 0.044 / 0.035 / 0.040.
  10x vs 5x is still a full step; 2x has the highest x_HII (partial step 5x vs 2x).
- Watcher extended (PO request, 06:04): new targets a = 0.145 (z = 5.90) and a = 0.1667 (z = 5, run end; the watcher waits
  for the chain's ALL DONE). At most 3 runs per dashboard job, 1 h debug. z = 5 dashboards for series A are running.
- Series B at z ~ 5.4 / 5.5 / 6.1, production `h2_eps0.3_mech_n10_snx2_t10` at 5.9. No crashes.

## 2026-11-24 (01:00): FB campaign at z = 6.7; series B 10x at z = 8.1 and 7.3
`comparisons/compare_fbw_A_z6.69`, `compare_fbw_B_z6.69`, `compare_fbw_B_z8.09` and `_z7.33` (10x added), `fbw_trend/fbtrend_a0.{110,120,130}.*`
- **Series A 2x: x_HII 0.33 at z = 6.69** (curve ~0.37 at z = 6.6), near the lower edge of the z ~ 7 constraints
  (Mason+18, Davies+18). 2x / 4x / 10x: M* 3.0e8 / 8.6e7 / 2.9e7 Msun, f_esc RT 0.15 / 0.36 / 0.50, x_HII **0.334** /
  0.130 / 0.086. Partial MEGATRON trend at both steps (f_esc anticorrelated with M*, slopes -0.31 / -0.68), too shallow
  for x_HII: the ranking is 2x > 4x > 10x. 10x vs 4x was a full step at z = 8.1 (x 0.065 vs 0.054) and has reversed since.
  2x UV LF follows Bouwens+16 (z = 6) from M_UV -13 to -16 (box too small beyond -17). Its SMHM is ~0.3 dex above the
  extrapolated Behroozi+19 at 3-8e9 Msun (4x on it). Its halo f_esc falls from ~0.6 at 1e8 to 0.1 at 7e9 Msun.
  Gamma (x_HII > 0.99 mean) ~5.6e-14 s^-1, flat since z = 7.5; Gamma_V/x_V 0.1 dex lower.
- **Series B 10x keeps the full trend at z = 8.1 and 7.3.** At z = 8.1, 2x / 5x / 10x have M* 1.35e8 / 3.9e7 / 2.1e7,
  f_esc RT 0.02 / 0.14 / 0.26 and x_HII 0.011 / 0.012 / **0.017**. At z = 7.3, M* 2.6e8 / 6.9e7 / 3.4e7, f_esc 0.03 /
  0.06 / 0.20 and x_HII 0.015 / 0.023 / **0.029**. Both steps are full MEGATRON steps (slopes -0.6 to -1.6). The 10x
  run has as many intrinsic photons as 5x with half the stars (bursty: young populations dominate).
- **Series B at z = 6.69 (2x / 5x): the 2x run overtakes.** M* 4.4e8 / 1.1e8, f_esc 0.02 / 0.11, x_HII **0.044** /
  0.035, so B 2x vs 5x has become a partial step (as in series A). B still ionizes 7-10x less than A 2x.
  eps 0.3 builds ~1.5x more stars than A 2x, with an f_esc of 0.02.
- Campaign runs now at z ~ 5.5-6.2 (B 10x at 7.0). All 8 chain jobs are running (started 23:36-23:40). No crashes.
  Watcher alive; only B 10x at z = 6.69 is left, after which it exits (last target a = 0.130).
  Production `h2_eps0.3_mech_n10_snx2_t10` at z ~ 6.4.

## 2026-11-23 (18:50): M_max pair at z = 6.7; t_SNII scan finished at z = 5
`comparisons/compare_fbw_M_z6.69`, `comparisons/fbw_trend/fbtrend_a0.130.*`
- M_max 300 vs 100 at z = 6.69: same M* (8.6e7 Msun), intrinsic photons +39%, f_esc 0.36 vs 0.27 (RT; M1 0.38 vs 0.28),
  escaping rate +81%, **x_HII 0.130 vs 0.065 (2.0x)**. The x_HII ratio keeps growing: 1.77 (z = 10.1), 1.90 (9, 8.1, 7.3),
  2.0 (6.7); since z = 9 M_max 300 also raises f_esc, not only the photon budget.
- `h2_eps0.03_mech_snx2_t20` finished at z = 5: x_HII 0.36. The production t_SNII scan (eps 0.03, mech, 2x SN, old M_max 100
  table) ends at x_HII 0.22 / 0.30 / 0.36 for t_SNII 3 / 10 / 20 Myr: a longer delay gives more stars and more
  ionization, the same ordering as at every earlier z. Only `h2_eps0.3_mech_n10_snx2_t10` (z ~ 7.1) is still running.
- Campaign runs at z ~ 6.5-7.1 (B 10x at 8.0); all 8 remaining chain jobs pending (queue, estimated start 19:36). No crashes.

## 2026-11-23 (18:30): Gamma now averaged over ionized cells with x_HII > 0.99
- PO: Gamma must be the average over ionized regions, x_HII > 0.99. Until now the dashboard Gamma was Gamma_ion with
  x_HII > 0.5 (runtime AveragesLogger and snapshot averages alike). New `averages.gamma_ion_history` (dyablo_tools,
  local): Gamma over cells with x_HII > 0.99 from the snapshots (rho, rho_HII, e_rad), cached per snapshot,
  `<run>/dashboard/gamma_ion_x0.99.txt`; used by `run_dashboard.py` and `compare_dashboard.py` (title states the cut;
  runs without the file fall back to x > 0.5 and the title says so). Backfilled for the 7 campaign runs (37 s, debug job);
  all campaign comparisons regenerated.
- Effect: x > 0.99 Gamma is 1.4-2.2x the x > 0.5 one (A 2x at z = 7: 5.5e-14 vs 3.8e-14 s^-1; all-cell average 8e-15).
  Still 0.5-1 dex below the z = 6 measurements, but the campaign runs are at z ~ 7 and far from overlap
  (x_HII > 0.99 volume fraction 0.18 for A 2x at z = 7).
- PO: keep both estimates. Gamma plots now show solid = mean over x_HII > 0.99 cells, dashed = Gamma_V / x_HII,V (the
  ramses-cudaton estimate, Gamma ~ 0 in neutral cells; equal to the x > 0.5 cell mean within a few %). The ratio sits
  0.15-0.35 dex below the x > 0.99 mean (partly ionized I-front / self-shielded cells in x_V), most at high z and in 10x.

## 2026-11-23 (18:00): FB campaign at z = 7.3; series A 2x through the Hoag+19 point
`comparisons/compare_fbw_{A,B,M}_z7.33`, `comparisons/compare_fbw_B_z8.09`, `compare_fbw_B_z9.00` (10x added), `fbw_trend/fbtrend_a0.{100,110,120}.*`
- **Series A 2x: x_HII 0.20 at z = 7.33**, through the Hoag+19 point (z ~ 7.6) and still rising steeply. 2x / 4x / 10x:
  M* 1.6e8 / 5.6e7 / 2.4e7 Msun, f_esc RT 0.19 / 0.41 / 0.55, x_HII **0.201** / 0.079 / 0.076. The 10x run fell behind
  4x between z = 8.1 and 7.3, so the ranking is now strictly "more stars win" (partial trend at both steps: f_esc
  anticorrelated with M*, slopes -0.34 / -0.74). 2x SMHM ~0.3-0.4 dex above the extrapolated Behroozi+19 at 2-4e9 Msun
  (4x on it, 10x below); 2x f_esc falls from ~0.5 at 1e8 to 0.1 at 4e9 Msun.
- **Series B keeps the full MEGATRON trend at every z.** z = 9 (all three): M* 6.6e7 / 2.0e7 / 1.3e7, f_esc RT 0.07 / 0.14 /
  0.31, x_HII 0.0062 / 0.0078 / **0.0109** (slope 5x -> 10x -1.7). z = 8.1 (2x / 5x): f_esc 0.02 / 0.14 (slope -1.6), x_HII
  0.011 / 0.012. z = 7.3 (2x / 5x): M* 2.6e8 / 6.9e7, f_esc 0.03 / 0.06, x_HII 0.015 / 0.023. Still ~10x below series A 2x.
- M_max pair at z = 7.3: same M* (5.6e7), f_esc 0.41 vs 0.32, x_HII 0.079 vs 0.041 (+90%, steady since z = 9).
- Production h2 runs finished at z = 5: `h2_eps0.3_mech_n10_snx2` x_HII 0.35, `h2_eps0.03n0.5c0.1_mech_snx2` x_HII 0.44
  (thermal twin 0.96); `h2_eps0.03_mech_snx2_t20` at z = 5.01. These use the old constant-SFR M_max 100 table.

## 2026-11-23 (12:50): FB campaign, first z = 8.1 points (series A 2x / 4x, M_max pair)
`comparisons/compare_fbw_A_z8.09`, `comparisons/compare_fbw_M_z8.09`, `comparisons/fbw_trend/fbtrend_a0.110.*`
- **Series A 2x keeps pulling ahead: x_HII 0.115 at z = 8.1** vs 0.054 for 4x (2.5x more stars, 8.9e7 vs 3.5e7 Msun;
  f_esc RT 0.23 vs 0.48, slope -0.77: partial MEGATRON trend, more stars win on x_HII). Its SMHM lies ~0.2-0.3 dex
  above the extrapolated Behroozi+19 relation at 1-2e9 Msun (4x: on / just below it); f_esc ~0.6 below 1e8 Msun, falling
  to 0.15-0.25 at 1-2e9 Msun (CoDa: 0.5 at 1e9).
- For scale at z = 8.09 (older runs, 5 Myr constant-SFR M_max 100 table, `compare_tsn_z8.09`): thermal FB with the same
  eps had x_HII 0.102 with M* 3.0e8 Msun. **Series A 2x ionizes more with 3.4x fewer stars**: closest to the MEGATRON
  picture across recipes so far (mech + M_max 300 vs thermal + M_max 100).
- M_max pair: 300 vs 100 gives x_HII 0.054 vs 0.029 (+90%, as at z = 9), escaping rate +57%, same M*, f_esc 0.48 vs 0.43.
- Update 13:50: **series A complete at z = 8.1**: 2x / 4x / 10x M* 8.9e7 / 3.5e7 / 1.8e7, f_esc RT 0.23 / 0.48 / 0.62,
  x_HII **0.115** / 0.054 / 0.065. Same ranking as at z = 9 (2x > 10x > 4x); 10x vs 4x is the full MEGATRON step, 2x vs
  4x the partial one. Series B 5x: M* 3.9e7, f_esc 0.14, x_HII 0.012 (2x, 10x not there yet). Queue stalled again
  (10 chain jobs pending, estimated 15:40-16:40). No crashes; the 7 campaign runs
  restarted ~11:30 after the queue stall. `h2_eps0.03_mech_snx2_t3` finished at z = 5 with x_HII 0.22 (t10 twin 0.30).

## 2026-11-23 (11:30): campaign figures captioned with the series and closest MEGATRON recipe
- Every `compare_fbw_*` figure now carries a caption (new `compare_dashboard.py --title`): series A and pair M = smooth SF
  (closest MEGATRON recipe: smooth), series B = bursty SF (closest MEGATRON recipe: bursty; its eps 0.3 is also high).
  `fbtrend_*` legends are prefixed with the series key and list the series definitions; its verdict line now separates
  the partial trend (f_esc anticorrelated with M*) from the full one (x_HII also rises as M* falls). All z = 10.1 and z = 9
  figures regenerated.
- PO's reading: series B reproduces the trend but ionizes far less than series A; series A with 2x SN looks closest to
  working out in M*, f_esc and x_HII at once.
- `auto_fbw.sh` restarted (state kept) with the captions and with its dashboard jobs on the debug QOS (~2 min each; the
  batch queue is stalled and `auto_tsn.sh` no longer uses the debug job).

## 2026-11-23 (11:00): FB campaign at z = 9; series B shows the full MEGATRON trend, series A a partial one
`comparisons/compare_fbw_{A,B,M}_z9.00`, `comparisons/compare_fbw_B_z10.11` (10x added), `comparisons/fbw_trend/fbtrend_a0.{090,100}.*`
- **Series B (bursty: eps 0.3, n_th 10, t3) is MEGATRON-like at every step.** At z = 10.1 (2x / 5x / 10x SN): M* 2.8e7 /
  1.0e7 / 7.5e6 Msun, f_esc RT 0.046 / 0.100 / 0.245 (M1 0.023 / 0.070 / 0.164), x_HII 0.0042 / 0.0049 / **0.0072**.
  The 5x -> 10x slope d log f_esc / d log M* is **-2.9** (RT and M1): f_esc rises faster than 1/M*, so the run with the
  fewest stars also has the highest escaping photon rate. At z = 9 (2x / 5x; 10x not there yet): M* 6.6e7 / 2.0e7,
  f_esc 0.07 / 0.14, x_HII 0.0062 / **0.0078**.
- But series B reionizes 5-8x less than series A: bursty SF keeps f_esc low (0.05-0.25) until FB clears the gas.
- **Series A (smooth: eps0.03n0.5c0.1, t10) at z = 9: partial MEGATRON trend.** 2x / 4x / 10x: M* 4.7e7 / 2.3e7 / 1.3e7,
  f_esc RT 0.30 / 0.52 / 0.57, x_HII **0.061** / 0.040 / 0.052. The f_esc-M* anticorrelation is there (monotonic at z = 10.1
  and z = 9: higher M* -> lower f_esc), but it is too shallow (slope > -1) for x_HII to follow: f_esc saturates near 0.5-0.6
  from 4x on, so stronger FB mostly removes photons. The 10x run led x_HII(z) until z ~ 10 and the 2x run overtook it at z ~ 9.8. Slopes -0.75 (2x -> 4x),
  -0.17 (4x -> 10x).
- So both series show the anticorrelation (stronger FB -> lower M*, higher f_esc); the full trend (slope < -1, x_HII rising
  as M* falls) appears where f_esc is far from saturation (bursty, dense SF), so FB has room to raise it. Where f_esc is
  already ~0.5 (smooth SF, mech FB, 1e8-1e9 Msun halos), the slope is shallow and M* wins on x_HII.
- M_max pair at z = 9: M_max 300 gives x_HII 0.040 vs 0.021 (+90%; +77% at z = 10.1), escaping rate +68%, and now a higher
  f_esc too (0.52 vs 0.41 RT; equal at z = 10.1).
- Queue stalled again from ~10:00 (chain jobs estimated to start 14:00-16:00). The pending dashboard jobs were moved to the
  debug QOS with `scontrol update` (same job id, watcher unaffected).

## 2026-11-23 (08:00): FB campaign, series A and B at z = 10.1
`comparisons/compare_fbw_A_z10.11`, `comparisons/compare_fbw_B_z10.11`, `comparisons/fbw_trend/fbtrend_a0.090.*`
- **Series A** (eps0.03n0.5c0.1, mech, t10, M_max 300; SN energy 2x / 4x / 10x): stronger FB removes stars cleanly
  (M* 2.4e7 / 1.4e7 / 8.7e6 Msun; SMHM down ~2x per step at 1e8-1e9 Msun) and raises f_esc (RT 0.44 / 0.52 / 0.63; the
  10x run reaches f_esc ~ 1 above 2e8 Msun). x_HII 0.032 / 0.026 / **0.034**: **not monotonic**. 10x vs 4x is
  MEGATRON-like (fewer stars, more ionization), 4x vs 2x is not. The slopes d log f_esc / d log M* are only -0.3 to -0.4 (RT).
- The 10x run has the highest x_HII but the *lowest* escaping photon rate at this snapshot (1.4e52 vs 4.8e52 ph/s for 2x).
  x_HII integrates the history (10x has been on top since z ~ 15), and weaker clumping / fewer recombinations around the
  sources could also help. One snapshot of the escaping rate does not rank the runs; the z = 9 point will tell.
- **Series B** (eps 0.3, n_th 10, mech, t3, M_max 300; 2x / 5x): 2.8x fewer stars with 5x SN, f_esc doubles (0.05 -> 0.10 RT,
  0.02 -> 0.07 M1, slope -0.75 RT / -1.09 M1), x_HII 0.0042 -> 0.0049: **MEGATRON-like, marginally** (M1 slope beyond -1).
  But bursty SF traps photons: f_esc 5-10x lower than series A and x_HII 6-8x lower. The 10x run is at z ~ 10.8.
- Production h2 runs: `h2_eps0.03_mech_snx2` finished at z = 5 with x_HII 0.30 (thermal twin with density-dependent eps:
  0.96). Others at z ~ 5.3-6.0; `h2_eps0.3_mech_n10_snx2_t10` at z ~ 8.2.

## 2026-11-23 (later): FB campaign, first point: BPASS M_max 100 vs 300 at z = 10.1
`comparisons/compare_fbw_M_z10.11`, `comparisons/fbw_trend/fbtrend_a0.090.*`
- Twins eps0.03n0.5c0.1_mech_snx4_t10 with the SSP M_max = 100 / 300 tables: same stars (M* 1.45e7 / 1.37e7 Msun, SMHM
  identical), same f_esc (0.52 ray-traced, 0.43-0.44 M1, flat ~0.5 from 1e8 to 1e9 Msun, on the CoDa 1e9 value),
  **+30% intrinsic and escaping photons** (3.8e52 vs 2.9e52 ph/s) and **x_HII 0.026 vs 0.015 (+77%)**. M_max 300 shifts
  x_HII(z) by ~0.15 dex at all z < 15: more photons right after each burst (1.9x at 1 Myr), when f_esc is highest.
- For scale at z = 10.1 (older 5 Myr constant-SFR M_max 100 table): mech snx2 x_HII 0.014, thermal (same eps) 0.022.
  With M_max 300 and 4x SN the mechanical run is already ahead of the thermal one.
- UV LF: no galaxies brighter than M_UV ~ -13 yet (4 cMpc/h box); no constraint at this z.
- The other campaign runs (series A snx2 / snx10, series B) are at z ~ 9.9-11.4 (5th job); their z = 10.1 dashboards follow.

## 2026-11-23: first h2 run finished (z = 5): eps0.03n0.5c0.1_th_t10_h2
`comparisons/compare_h2_z5`, `dashboards/h2_epsn0.03c0.1`
- Thermal FB, density-dependent eps (0.03 (n/n_th)^0.5 <= 0.1), production hydro: **x_HII 0.96 at z = 5** (0.25 at z = 7,
  through the Hoag+19 point at z ~ 7.6; below the Davies/Mason z ~ 7 points). Best reionization history so far.
- vs the same recipe in 1st-order hydro: 16% fewer stars (7.0e9 vs 8.3e9 Msun in halos), same intrinsic photon rate,
  **2.2x higher global f_esc** (0.035 vs 0.016; f_esc(1e10 Msun) 0.03-0.05 vs ~0.01, on the CoDa value), x_HII 0.96 vs 0.88.
  So the hydro lever gives the MEGATRON-like direction here (fewer stars, more ionization), unlike the FB levers so far.
- Still too many stars: CSFRD ~0.5 dex above Bouwens+14 at z = 6-8, SMHM ~0.5-1 dex above Behroozi at 1e10 Msun, UV LF
  above Bouwens at M_UV > -18. Next step for this recipe: fewer stars at fixed f_esc.
- vs eps 0.01 (dyablo/RAMSES matched): similar M* (1e10) but f_esc 6x higher -> x_HII 0.96 vs 0.31 / 0.43.

## 2026-11-23: t_SNII scan at z = 8.09; Frontier queue stalled the weekend campaign
`comparisons/compare_tsn_z8.09` (+ `fbtrend_a0.110.{txt,png}`)
- t_SNII stays a weak lever at z = 8.09 (eps 0.03, mech, 2x SN; t_SNII 3 / 10 / 20 Myr): M* 9.0e7 / 9.8e7 / 1.17e8 Msun
  (M* ~ t_SNII^0.14), x_HII 0.024 / 0.032 / 0.039. Longer delay -> more stars -> more ionization, as at z = 9.
- t3 has the highest instantaneous ray-traced f_esc (0.15 vs 0.12) and escaping rate (3.5e52 vs 2.5e52 ph/s) at this
  snapshot, yet the lowest x_HII: x_HII integrates the whole history, and t3 was already behind at z = 9 (0.015 vs 0.019).
  One snapshot of f_esc is noisy (M1 ranks the runs the other way: 0.11 / 0.12 / 0.14).
- Mechanical vs thermal (density-dependent eps): 3.6x fewer stars, 1.6x higher f_esc (RT), x_HII 0.036 vs 0.102.
  Slope d log f_esc / d log M* = -0.35 (RT) / -0.25 (M1): further from the MEGATRON regime (< -1) than at z = 9
  (-0.8 / -0.5), and the x_HII gap grows (2.2x at z = 9, 2.9x now). Only the thermal run is near the Hoag+19 point.
- Weekend FB campaign (series A / B, M_max pair): queued from 2026-11-20 10:30 to 2026-11-22 ~21:45 behind 1920- and
  4096-node jobs (~500-600 small jobs ahead, shorter walltime gave no earlier start). All 7 runs started their 1st job
  then; at 2026-11-23 01:00 they are at z ~ 13-15 (2nd job). First FB-trend point (z = 10.1) expected within a day.

## 2026-11-20 (later): weekend FB-strength campaign launched (looking for the MEGATRON trend)
- Goal (PO): find a regime where stronger FB gives lower M* but f_esc rising faster than 1/M*, so x_HII(z) is *higher*
  (MEGATRON, Choustikov+2026). Levers ranked (KB reds_feedback_sf.md): E_SN, mech vs thermal, hydro order, M_max strong;
  t_SNII weak (z = 9 scan: M* ~ t_SNII^0.2).
- All runs: production hydro (build_avg, runtime averages.txt), mechanical FB, eta_SNII 0.2, SSP BPASS M_max = 300 table.
  - **Series A** (smooth SF: eps 0.03 (n/n_th)^0.5 <= 0.1, n_th 0.1, t_SNII 10 Myr): snx2 / snx4 / snx10
    (4e49 / 8e49 / 2e50 erg/Msun; snx10 = hypernova-like, beyond MEGATRON).
  - **Series B** (bursty SF: eps 0.3, n_th 10, t_SNII 3 Myr = early, HN-like energy): snx2 / snx5 / snx10. Why: in the z = 7
    discs only this recipe cleared its birth regions (transmission up to 0.98), so f_esc has room to respond to FB.
  - M_max pair: `h2_eps0.03n0.5c0.1_mech_snx4_ssp100` vs `_ssp300`.
- Analysis (`runs/reio_v2/auto_fbw.sh`): dashboards at a = 0.090 / 0.100 / 0.110 / 0.120 / 0.130 (z = 10.1 to 6.7) as each run
  passes them (batch QOS), `compare_fbw_<A|B|M>_z<z>` per series, and `fbw_trend/fbtrend_a<a>.{txt,png}`: M*, Ndot, global
  f_esc (ray-traced, M1), escaping rate and x_HII per run, with the slope d log f_esc / d log M* between neighbours
  (MEGATRON-like needs slope < -1 and x_HII rising as M* falls). Reference at z = 9 (existing runs, thermal vs mech,
  eps0.03n0.5c0.1): slope -0.80 (RT) / -0.52 (M1), more stars win.

## 2026-11-20 (later): BPASS M_max = 100 vs 300 twins launched
- New stellar emission tables (PO, remade from BPASS v2.2.1 binary imf135_100 / imf135_300 spectra): single-burst (SSP)
  emissivity + M_AB1600 + UV-slope tables, in `src_files/` (on Frontier: `REDS_src_files/`). The M_max = 100 SSP table is
  identical to the one the dashboard already used for UV magnitudes. At Z = 0.001, M_max = 300 gives 1.9x the ionizing
  rate at 1 Myr and +38% photons per Msun over 200 Myr (1.23e61 vs 8.9e60). Stars younger than 1 Myr (first table age)
  get the 1 Myr value, in dyablo and in the dashboard.
- Twins `h2_eps0.03n0.5c0.1_mech_snx4_ssp100` / `_ssp300`: density-dependent eps (0.03 (n/n_th)^0.5 <= 0.1, n_th 0.1),
  mechanical FB, 4x SN (8e49 erg/Msun, ~2x MEGATRON Bursty), t_SNII 10 Myr, eta_SNII 0.2, production hydro (build_avg,
  runtime averages.txt). Both differ from the snx2 parent in the SN energy and in the emission history (SSP instead of
  5 Myr constant SFR), so compare them with each other. The dashboard takes UV magnitudes from the run's own table.

## 2026-11-20 (later): MEGATRON feedback levers (Choustikov et al. 2026, arXiv:2611.15931; Katz et al. arXiv:2411.07282)
- MEGATRON (RAMSES-RTZ, ~5 pc, zoom on a Milky Way progenitor): the model with the **fewest** galaxies (100% eps_ff in
  lower-density gas + hypernovae) reionizes fastest (volume almost fully ionized at z ~ 8.5, vs 1/3 for the "Efficient"
  model, which has 10x more UV-bright galaxies). Their f_esc rises faster than 1/M*; ours does not
  (d log f_esc / d log M* = -0.8 ray-traced, -0.5 M1, thermal vs mechanical at z = 9), so in our boxes more stars still
  means more ionization.
- Their key timescale: burst -> efficient LyC escape = 2.5 Myr (HN), 4 Myr (Bursty, 5x E_SN), 11 Myr (Efficient). Late
  escape is wasted ("remnant leakers": high f_esc, no young stars). Our global f_esc is photon-weighted, so it already
  discounts them. At 150 pc the birth cloud is one cell and its photons are injected at full luminosity (implicit
  birth-cloud f_esc = 1): resolution favours high-M* runs.
- **Levers** (specific SN energy, eta E_SNII / M_SNII; E_SNII and M_SNII are degenerate in dyablo):

  | model | erg per Msun formed | timing |
  |---|---|---|
  | MEGATRON fiducial (Kroupa, 1e51 per 8-25 Msun star = 1 SN / 115 Msun) | 0.85e49 | individual SNe, ~7-40 Myr |
  | REDS base (eta 0.2, M_SNII 10) | 2e49 | all at t_SNII |
  | REDS `snx2` (most runs) | 4e49 | all at t_SNII |
  | MEGATRON Bursty (5e51 per SN) | 4.2e49 | ~7-40 Myr |
  | MEGATRON HN (>= 25 Msun stars, up to 10x E_SN, mass/Z dependent fraction) | <~3e49 | from ~3.5 Myr |
  | REDS `snx5` (PO: "E_SN up to 10e51", exploration beyond MEGATRON) | 1e50 | all at t_SNII |

  Our `t3` runs are an extreme early-energy (HN-like) case. MEGATRON's space maps onto our (snx, t_SNII) plane.
- **IMF upper mass**: MEGATRON uses BPASS Kroupa binary with M_max = 300 Msun (BPASS `imf135_300`); REDS uses
  M_max = 100 Msun (`cstSFR_5Myr_BPASSv2.2.1_kroupa_binary_MMax=100`, from dashboard_rc). Decision (PO): move to
  M_max = 300 for new runs. No M_max = 300 table exists on disk (dashboard_rc has M_max = 100 only; the RAMSES SED.zip has
  BC03 only; RAMSES `utils/py/sed_utils.py` converts BC03 / Starburst99, not BPASS): needs the BPASS v2.2.1 `imf135_300`
  binary ionizing tables.
- Next diagnostic: f_esc and escaping photon rate vs star-particle age (our own burst -> escape delay).

## 2026-11-20: t_SNII scan at z = 9 (production hydro)
`comparisons/compare_tsn_z9`
- Same snapshot (a = 0.100):

  | recipe | x_HII (vol) | global f_esc ray-traced / M1 | M* in halos [Msun] | Ndot [ph/s] |
  |---|---|---|---|---|
  | eps0.03_mech_snx2_t3_h2 | 0.015 | 0.248 / 0.168 | 4.5e7 | 0.96e53 |
  | eps0.03_mech_snx2_t10_h2 | 0.019 | 0.179 / 0.174 | 5.1e7 | 1.21e53 |
  | eps0.03_mech_snx2_t20_h2 | 0.025 | 0.206 / 0.211 | 6.7e7 | 1.35e53 |
  | eps0.03n0.5c0.1_mech_snx2_t10_h2 | 0.022 | 0.248 / 0.231 | 4.7e7 | 0.87e53 |
  | eps0.03n0.5c0.1_th_t10_h2 | 0.048 | 0.110 / 0.135 | 1.3e8 | 3.6e53 |

- In the box, a longer t_SNII mainly lets more stars form before the first SN (CSFRD of t20 is ~0.15 dex higher at z > 10;
  SMHM up at 1e9 Msun); f_esc moves little and not monotonically (unlike the isolated discs, where t10 raised f_esc 2-3x).
  x_HII rises 1.7x from t3 to t20, still far below the thermal density-dependent recipe.
- Density-dependent eps + mechanical FB: f_esc as high as the best constant-eps case, but 2.8x fewer stars than with
  thermal FB, so half the x_HII. Thermal FB with density-dependent eps remains the only recipe on track at z = 9.

## 2026-11-19 (later): production hydro vs 1st order at z = 8.09
`comparisons/compare_h2_z8.09`
- Same 6 runs at a = 0.110:

  | recipe | x_HII (vol) 1st / h2 | global f_esc ray-traced / M1, 1st -> h2 | M* in halos 1st / h2 |
  |---|---|---|---|
  | eps0.03n0.5c0.1_th_t10 | 0.064 / 0.102 | 0.049 / 0.069 -> 0.111 / 0.132 | 2.6e8 / 3.0e8 |
  | eps0.03_mech_snx2_t10 | 0.013 / 0.032 | 0.076 / 0.082 -> 0.118 / 0.115 | 8.5e7 / 9.8e7 |
  | eps0.3_mech_n10_snx2_t3 | 0.018 / 0.035 | 0.047 / 0.033 -> 0.158 / 0.097 | 9.2e7 / 1.1e8 |

- The h2 f_esc of the mechanical recipes falls between z = 9 and 8.09 (0.18 -> 0.12, 0.24 -> 0.16), so the h2/1st ratio
  drops from 2-5x to 1.5-3x. The thermal density-dependent recipe holds at 0.11. x_HII stays ~2x higher with h2. Only
  the thermal density-dependent recipe is on track (x_HII 0.10 at z = 8.1, Hoag+19 point 0.12 at z = 7.6); the constant-eps
  mechanical ones are 3x lower.

## 2026-11-19: production hydro vs 1st order at z = 9; halo porosity maps
`comparisons/compare_h2_z9`, `maps/porosity_z9`
- Same snapshot (a = 0.100) for the 1st-order and h2 versions of 3 recipes:

  | recipe | hydro | x_HII (vol) | global f_esc ray-traced / M1 |
  |---|---|---|---|
  | eps0.03n0.5c0.1_th_t10 | 1st / h2 | 0.028 / 0.048 | 0.055 / 0.064 -> 0.110 / 0.135 |
  | eps0.03_mech_snx2_t10 | 1st / h2 | 0.007 / 0.019 | 0.079 / 0.086 -> 0.179 / 0.174 |
  | eps0.3_mech_n10_snx2_t3 | 1st / h2 | 0.010 / 0.021 | 0.042 / 0.031 -> 0.235 / 0.158 |

- Same stellar masses and UV LFs; CSFRD of h2 a bit higher at z > 11, converged by z ~ 9 (top of the Bouwens band).
- Halo maps (3 most massive halos, 2-3.3e9 Msun): same gas mass within R200, same volume fraction of diffuse gas, but in
  h2 the HI is broken into clumps / filaments with clear sightlines (several separate SN bubbles inside R200), where 1st
  order gives a smooth HI envelope. Sky fraction with transmission > 0.1 rises from 0-0.15 to 0.2-0.7 in 7 of 9 halo/recipe
  pairs. The bursty n10 recipe is on/off halo by halo (one halo between bursts has f_esc = 0).
- For constant eps, even open directions transmit only 10-46%: the rest is absorbed next to the young stars. Only the
  bursty n10 recipe clears its birth regions (transmission up to 0.98).

## 2026-11-18: t_SNII as a free parameter; t_SNII scan launched
- At 150-250 pc much of the physics that sets f_esc is unresolved or missing (delayed / multiple SNe, pre-SN feedback,
  cosmic rays, porosity / Kimm+15 mass loading). Decision (PO): tune one effective parameter that carries it, not
  necessarily at a physically defensible value: **t_SNII**.
- Isolated z = 7 discs (`discs_z7/z7_tsn.png`): at fixed SN energy, t_SNII = 10 Myr gives a higher f_esc than 3 Myr (b = 2:
  M1 f_esc 0.80 vs 0.24 at 1e9 Msun, 0.30 vs 0.14 at 1e10); t10 quenches SF at boost >= 4. Delayed feedback makes SF
  bursty and the blow-out coherent.
- **Hidden parameter**: all `eps0.3_mech_n10*` runs had t_SNII = 3 Myr (all others 10). Plot labels now carry FB type and t_SNII.
- Launched (h2): `h2_eps0.03_mech_snx2_t3`, `_t20` (vs t10), `h2_eps0.3_mech_n10_snx2_t10` (vs t3), and
  `h2_eps0.03n0.5c0.1_mech_snx2` (density-dependent eps + mechanical FB, 2x SN).

## 2026-11-18: z = 5 results (1st-order calibration runs; dyablo production vs RAMSES)
`comparisons/compare_cf_z5`, `compare_epsn_z5`, `compare_cmp_ramses_z5`
- dyablo production hydro reproduces RAMSES-RT galaxies at matched settings (eps 0.01, thermal): CSFRD, SMHM and UV LF
  overlap; x_HII 0.31 (dyablo) vs 0.43 (RAMSES). Both ~0.5 dex above the Bouwens CSFRD at eps = 0.01.
- Constant-eps mechanical recipes sit on the Bouwens CSFRD but reionize far too late (x_HII 0.09-0.34 at z = 5).
- eps0.03n0.5c0.1_th_t10 (density-dependent eps): x_HII 0.88 at z = 5, but too many stars (SMHM ~3e8 at 1e10 Msun).
- CoDa III-like (dx 11.6 ckpc): x_HII 0.72 at z = 5; late. Suspects: c_rad 0.01 c (CoDa III used full c), small box.
- f_esc gaps in the plots: mass bins with fewer than 3 halos emitting ionizing photons (halos < 1e8 Msun mostly starless:
  atomic-cooling limit, no H2 cooling).

## 2026-11-14 to 17: hydro validation (`idealised_test_cases/`, `reports/2026-11-17_hydro_validation.pdf`)
- 1st-order dyablo over-heated pre-shock gas and under-produced shocks in small halos; RAMSES pressure_fix (any beta) and
  Tep-style entropy switch (eta 0.1) kill shock heating in moving frames (Galilean pancake) and leave < 1e8 Msun halos
  cold. Production recipe: RK2 + minmod, no dual-energy switch, e_int-conserving remap, RAMSES-like refinement,
  smallp 1e-50, Compton cooling, adiabat fallback for negative pressure -> passes all 4 tests (`h2_` runs).

## 2026-11-26 (11:30): boxC halo stamp maps (morphology, multiplicity, size estimators)
- `comparisons/boxC_lf_postproc/halo_maps/` (script `halo_maps.py`): log Mh 9.5 -> max at z = 6.29 and 6.69, columns intrinsic | PSF no noise | JADES noisy | JADES segmentation | GLIMPSE mu=20 noisy | segmentation, all radii overlaid.
- JADES: nothing detected below log Mh ~10.2 (M_UV > -17.7, diffuse light at mu 27-30 vs 1 sigma/pix 26.6 mag/arcsec^2); at log Mh 10.5-10.8 only the central clump survives (f_det 0.5-0.7, 7-11 segments, r_np,obs 0.1-0.5 pkpc vs intrinsic r_1/2 1.2-1.8 pkpc).
- GLIMPSE mu=20 recovers 75-94% of the light but splits it into 6-32 segments; r_np,obs 0.6-1.4 pkpc at log Mh >= 10.2.

## 2026-11-26 (09:15): c_rad 0.01c vs 0.1c (4 cMpc/h fiducial, both to z = 5)
- `comparisons/crad_0.01c_vs_0.1c/` (2-run dashboard at z = 5 + f_esc budgets at z 7.33, 6.69, 5.90, 5.00); SFR(Mh, z) test in `comparisons/fiducial_twins/crad_sfr_*.png`. NB the 0.1c run also has reion_accel = true.
- Reionization: 0.1c ends at z ~ 5.3 (x_HI 2e-4 at z = 5, near Fan+06), 0.01c not finished (x_HI 0.04 at z = 5); tau_e 0.045 vs 0.042; Gamma(z = 5) -12.8 vs -13.4 (data -12.2 to -12.5).
- 0.1c forms 15-20% fewer stars at all z (CSFRD ~0.1 dex lower already at z > 10, i.e. not a post-reionization effect); global f_esc(RT) higher: 0.21/0.17/0.135/0.083 vs 0.19/0.15/0.12/0.061 at z 7.33/6.69/5.90/5.00; f_esc(Mh) shape unchanged.
- No mass-specific extra suppression (SFR ratio 0.1c/0.01c scatters 0.6-1.5 per bin, no kink).

## 2026-11-26 (10:05): why 0.1c has a higher f_esc than 0.01c (`comparisons/crad_0.01c_vs_0.1c/fesc_age/`)
- Per-star ray-traced f_esc (dashboard rays): the gain (+0.015 to +0.023 in global f_esc) comes from stars < 3 Myr (all of it at z 6.69-5.90; 83% at z = 5); 3-10 Myr and older stars: no gain or slightly lower. Biggest in the 0-1 Myr bin: 0.09 -> 0.15 (z 6.69), 0.08 -> 0.135 (5.90), 0.046 -> 0.075 (5.00); small halos (log Mh 7-8.5) 0.13-0.21 -> 0.32-0.49 at 0-1 Myr.
- Gas around < 5 Myr stars: no density/ionization difference within 3 pkpc in halos < 10^9.5; in halos > 10^9.5, 0.1c has 10-30% lower n_H (z <= 5.9) and its ionized region extends further (x_HI jump at 0.4-0.5 vs 0.25-0.3 pkpc; fraction with x_HI(<0.3 pkpc) < 0.1: 0.86 vs 0.75 at z 5.9, 0.74 vs 0.56 at z 5).
- Reading: reduced c delays I-front breakout of newborn clusters (front lag, ~1 Myr to cross R200 at 0.01c); in massive halos plus somewhat lower gas densities (stronger early radiative feedback) and, at z = 5, the higher UVB.

## 2026-11-30 (late) — pancake: eta = 3e-3 passes the boost ladder; pancake work deferred
- t2_pancake_galilean/ladder_T_v2.png (+ summary, setup/plot_ladder_v2.py): adds dyablo entropy eta=3e-3 and RAMSES pressure_fix beta 0.
  eta=3e-3 keeps the shock at every boost up to 2018 km/s (shocked fraction 0.73 at a=0.667, 0.95 at z=0, same as at rest), far field
  and infall on the analytic adiabat. Not yet checked: 3363 km/s boost, 3D IGM T vs RAMSES-RT. ladder_T.png (v1) untouched.
- hydro_notes: RK2-averaging hypothesis tested and rejected ([hydro] rk2_average=eint identical to production); RAMSES beta 0 also
  heats the infall at z=2 (numbers given); eta=3e-3 candidate + Fig. ladder2; caveat updated; amssymb for \lesssim.
- PO: pancake fix deferred ("a battle for another day"); production unchanged.

## 2026-12-03
- fid2 mech + thermal twins (4 cMpc/h, da 1.01, f 1, reion_accel) reached z = 5 (fid2 chains moved to the develop QOS on 12-02 while
  batch jobs sat on the overuse priority penalty). Dashboards at v1's 8 redshifts; comparisons/compare_fid2_z{5.0,5.9,7.33}.
  fid2 mech = v1 within noise: x_HII(z=6) 0.587 vs 0.583, z(x=0.5) 6.24 vs 6.21, x(z=5) 0.953 vs 0.956, M*(z=5) 1.30e9 vs 1.38e9 Msun,
  global fesc_RT 0.066 vs 0.061 -> the cheaper settings change nothing physical.
  fid2 thermal vs mech: 1.7x M* at z=5 (2.25e9), Ndot_int +19%, same global fesc_RT (0.066); earlier reionization,
  z(x=0.5) 6.52 vs 6.24, x(z=5) 0.998 vs 0.953. UV LFs overlap at z=5.9.
- New dashboard product (dyablo_tools levels.py, halo_levels.py; uncommitted there): AMR level of cells within R200 vs Mh
  (min/max/mean/median, gas-mass-weighted median; right axis = physical dx). 4 cMpc/h, z=5: halos < 3e7 Msun at level 8 (970 pc),
  1e8-2e10 Msun median level 9 (485 pc), level 10 (243 pc) present in halos > 3e8 but the mass-weighted median reaches 10 only in the
  top bin (~4e10 Msun). dashboards/*/halo_levels_z=*.png.
- PO question: do all halos, even small ones, reach level_max? New plot halo_maxlevel_z=*.png (per Mh bin, fraction of halos by finest
  level within R200; right panel = halos with stars). fid2 mech z=5: 100% at level 10 above ~6e8 Msun, 90% at 10^8.5-8.75,
  32-71% at 10^8-8.5, <=2% below 1e8 (11-14% of the few star-hosting ones). By design of the quasi-Lagrangian criterion
  (mass_refine = 16 x mean coarse-cell mass, RAMSES-style M_eff ~ 2 M_tot): a level-9 cell (2.9 ckpc) must hold ~4e6 Msun effective.
- Third panel (PO): star-forming halos (star < 1 Myr within R200), halo_maxlevel_sf_z=*.png. fid2 mech, fraction at level 10:
  z=7.33, 1e8-3e8 Msun: all 0.26, hosting stars 0.27, forming<10 Myr 0.56, forming<1 Myr 0.83 (n=6); 3e8-1e9: 0.79/0.79/0.84/0.95.
  z=5, 1e8-3e8: 0.46/0.56/0.89/0.88. Supports PO's idea: cells reach level_max while stars form, then coarsen after feedback.
  Few halos form stars within 1 Myr (21/58/105 at z=10.1/7.3/5): small-number statistics below 1e8 Msun.

## 2026-12-16 (riker Claude): RAMSES-RT rt_nsubcycle 1 vs 100 at 0.01 c (`comparisons/compare_ramses_nosub/`)
- Runs on OLCF riker (CPU, 4 nodes each), namelists = the Frontier fidmech twins except rt_nsubcycle; default per-rank SF RNG
  (the KB's sf_rng_key 'cell' runs were dropped: all-or-nothing SF per cell, x_HII(z=5) 0.26-0.39). The riker nsub100 rerun is a 2nd
  realization of the Frontier c0.01 twin: x_HII agrees to ~1%.
- c0.01: nsub1 has the same M* (1.29e9 vs 1.24/1.29e9 Msun at z=5), global f_esc and photons escaping R200 as nsub100, but reionizes
  later: x_HII 0.47 vs 0.62 at z=6.14, 0.924 vs 0.992 at z=5.
- Box photon budget (dN_HII + rec_B + dN_gamma) / emitted: nsub1 0.99-1.03, both nsub100 realizations 1.09-1.14 from z=13 on ->
  subcycled RT gains ~10% photons at 0.01 c (Joki's hypothesis, direction: photon creation). f_esc vs stellar age: no difference.
- c0.1: nsub100 done, nsub1 running (a=0.10); verdict on the c_rad trend pending.

## 2026-12-16 (16:30, riker Claude): correction + c0.1 interim, RAMSES-RT rt_nsubcycle 1 vs 100 (`comparisons/compare_ramses_nosub/`)
- Correction to the entry above: the budget overcounted photons in flight (RAMSES-RT writes rt_c x N_p; read as a density, x1.25 at
  0.01 c). Corrected c0.01 closure: nsub1 1.00-1.02; nsub100 1.13-1.14 at z 9-7.3, 1.08 / 1.07 (riker / Frontier) at z = 5.
- c0.1 (nsub100 riker + Frontier twin to z = 5, nsub1 to z = 7.33): nsub1 closure 1.00-1.02; nsub100 0.72-0.80 before z ~ 9 (photon
  loss), 0.89-0.90 at z = 7.33, ~1.01 at z = 5 -> the subcycling error changes sign with c_rad (gain at 0.01 c, loss at 0.1 c).
- z = 7.33, 0.01 c -> 0.1 c: nsub100 x_HII 0.24 -> 0.16, M* +6% (the RAMSES trend); nsub1 x_HII 0.18 -> 0.22, M* -0.7% (dyablo: x_HII
  0.20 -> 0.21, M* down). Verdict waits for nsub1 c0.1 at z = 5 (~1 day).

## 2026-12-17 — fid3 adopted as THE FIDUCIAL (PO); 8 cMpc/h 0.1 c confirmation run launched
- fid3 = fid2 + `[amr] refine_young_stars` (15 Myr, 1 neighbour) + corrected SF Poisson draw (`[star_formation] poisson_sf = fiducial`,
  KB N16; dyablo REDS_hydro `061a4f31`, pushed 2026-12-14) + `rng = pool`. FIDUCIAL_SETUP.md and `inis/fiducial/` updated (template = fid3).
- Fix validation (`runs/fid3/`): unit test of the draw (mean = lambda for 0.001-9, chi2/dof ~ 1; old draw 0.63 at lambda 1, 79 at 9);
  4 vs 8 ranks same 211 stars to a = 0.065; `old_buggy` reproduces the pre-fix binary; 4 KB hydro tests PASS.
- 4 cMpc/h, 0.01 c, to z = 5 (`comparisons/compare_fid3_z*`, fid2 / fid2_ysr15n1 / fid3, full PDFs inside): vs its twin fid2_ysr15n1
  (old draw) M* +8% at z = 5 (gap grows below z ~ 6, peak +12% at z 5.3), x_HII(z) identical (0.9936 vs 0.9938 at z = 5), CSFRD,
  UV LF, SMHM, occupation within noise; global ray-traced f_esc 0.102 vs 0.093. The earlier reionization vs fid2 comes from ysr.
  Cost 22 node-h on 1 node.
- Launched `boxC_h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid3_crad0.1` (8 cMpc/h, 0.1 c, f = 1, 8 nodes batch), exact twin of
  `boxC_..._crad0.1` (482 node-h measured) + fid3 switches; est. ~600 node-h (530-720). PO: "hoping 8 Mpc will confirm".

## 2026-12-17 (evening) — fid3 report + f_esc vs Mh / M* / M_UV
- `reports/fid3_2026-12-17/fid3_report.pdf` (3 pages): Poisson fix validation, star counts / x_HII at z 9-5, f_esc triplets, UV LF.
- `comparisons/compare_fid3_z{9.00,7.33,5.90,5.00}/budget_z*_fesc.png` (+ budget tables): fid3 follows ysr15n1 in f_esc vs Mh, M*, M_UV;
  both slightly above fid2 above 1e9 Msun; still flatter than the CoDa target. Note: fid2 has 164k stars at z = 5, ysr15n1 155k, fid3 167k.
