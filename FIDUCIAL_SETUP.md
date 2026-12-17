# Fiducial REDS setup: every switch that matters (status 2026-12-17, fid3)

This page is the restart point after a pause. It lists every setting of the calibrated fiducial model, why it has that
value, what we measured when it was changed, and the traps. Dated findings are in [`JOURNAL.md`](JOURNAL.md).

## 0. In one paragraph

**Fiducial = fid3 (adopted by PO on 2026-12-17)** = the 2026-11-30 fiducial below (fid2) **plus young-star refinement and the
corrected SF Poisson draw**: `[amr] refine_young_stars = true` (age 15 Myr, 1 neighbour block), `[star_formation] poisson_sf = fiducial`,
`rng = pool`. Code: dyablo `REDS_hydro` >= `061a4f31`, binary `dyablo_fid3/build_fid3`. Inis: the template
[`inis/fiducial/fiducial_production_template.ini`](inis/fiducial/fiducial_production_template.ini) (= fid3 apart from the output
paths), [`h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid3.ini`](inis/fiducial/h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid3.ini) (4 cMpc/h,
0.01 c, done) and [`boxC_..._fid3_crad0.1.ini`](inis/fiducial/boxC_h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid3_crad0.1.ini)
(8 cMpc/h, 0.1 c, 8 nodes, running from 2026-12-17: the confirmation in the calibration-size box).
What fid3 changes (4 cMpc/h, 0.01 c, z = 5; `comparisons/compare_ysr_*`, `reio_v2/compare_fid3_z*`):
- young-star refinement (vs fid2): reionization earlier (x_HII +29% at z 7.4; PO: welcome, fid2 was a bit late), every star-forming
  halo reaches level_max, HMF unchanged, f_esc(Mh) barely changes, ~1.15x steps.
- Poisson fix (vs `fid2_ysr15n1`, same run with the old draw): +8% M* at z = 5 (the gap grows below z ~ 6, when lambda per cell grows),
  x_HII(z), CSFRD, UV LF, SMHM unchanged within noise, global ray-traced f_esc 0.102 vs 0.093.
- 4 cMpc/h cost: 22 node-h to z = 5 on 1 node (develop QOS).
- `rng = hash` (rank-independent draws, `3af60922`) is for TESTS that compare runs only; fiducial and production use `pool`.

**fid2 (fiducial from 2026-11-30 to 2026-12-17), kept for reference:**

**Fiducial (redefined by PO on 2026-11-30)** = the calibrated model **`h2_eps0.03n0.5c0.1_mech_snx2_ssp300`** (plot label
`eps0.03n0.5c0.1_mech_snx2_t10_h2`, chosen by PO on 2026-11-24) **plus three time-stepping switches**: `[cosmology] da = 1.01`,
`[rad] rt_subcycling_dt_fraction = 1`, `[rad] reion_accel = true`. Ini:
[`inis/fiducial/fiducial_production_template.ini`](inis/fiducial/fiducial_production_template.ini).
Physics: 4 cMpc/h box, 256^3, AMR levels 6-10 (1.46 ckpc), validated production hydro, sqrt(n) SF efficiency, Kimm & Cen
mechanical feedback with 2x the SN energy, BPASS binary SSP with M_max = 300 Msun, M1 RT at c_rad = 0.01 c.

The calibration itself was done with the **calibration run ("fiducial v1")**,
[`inis/boxB/h2_eps0.03n0.5c0.1_mech_snx2_ssp300.ini`](inis/boxB/h2_eps0.03n0.5c0.1_mech_snx2_ssp300.ini), which has the
old switches (da 1.05, f 0.25 by default, reion_accel false). All calibration plots up to 2026-11-29 are from v1. At z = 5:
x_HII 0.96 (volume), CSFRD / UV LF / SMHM on the data; open issues: tau_e 0.042 (low), Gamma 1-1.3 dex low, f_esc(Mh) too
flat. Cost: 28 node-h on 1 Frontier node to z = 5. RAMSES-RT run with the same recipe from the same ICs agrees (M* 1-7%,
escaping photon rate 2-12%).

| key | calibration run v1 | **fiducial (from 2026-11-30)** | why |
|---|---|---|---|
| `[cosmology] da` | 1.05 | **1.01** | with either change below, 1.05 delays the whole SF history by ~2% in a (-13% M*) |
| `[rad] rt_subcycling_dt_fraction` | 0.25 (default, not in ini) | **1** | validated (Iliev Test 7 + cosmological twin at 0.1 c); 2.6x cheaper at 0.1 c |
| `[rad] reion_accel` | false | **true** | saves the pre-first-star RT cost in big boxes |

The three switches were chosen so the results do not move: `_raccel_da1.01` (da 1.01 + reion_accel, 0.01 c, f 0.25) tracks
v1 to a = 0.077 (star count 1.00-1.05 of v1 from a = 0.07; `comparisons/compare_da_test.png`), and f = 1 changed M* by
1-3.6% at 0.1 c. **First complete 4 cMpc/h run of the new fiducial: `h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid2` (running from 2026-11-30)** (f = 1 at 0.01 c is untested over a full run;
it lengthens the step from dt_rad to dt_hydro where dt_rad < dt_hydro, ~25% at a = 0.125). The running box C 0.1 c run
uses all three switches.

**Never set `reion_accel = true` or `rt_subcycling_dt_fraction = 1` without `da = 1.01`.**

## 1. Code and build

| | |
|---|---|
| repository / branch | github.com/pocvirk/dyablo, branch `REDS_hydro` (built on `REDS`, itself from `cosmo_reio_mg_H_He` 46c74bef) |
| commit | **fid3: `061a4f31`** (poisson_sf) on `30df34c2` (refine_young_stars) and `3af60922` (rng hash). fid2: `fd85b1e9` (AveragesLogger) on top of `7b0f0215` (Compton) |
| build | **fid3: `dyablo_fid3/build_fid3`** (binary 2026-12-14, job 6177677; passed the 4 hydro tests). fid2: `dyablo_mg/build_avg` (binary 2026-11-20 06:21). Same physics as `build_h2`; adds `[run] dump_averages`. Never rebuild while runs use it |
| local, uncommitted in that tree | a `DTDIAG` stderr print of each dt kernel (diagnostic only); PO's older edits to `Multigrid.h` and the grafic / particle_grid initial conditions (were in the tree for every calibration run) |
| job script | fid3: `runs/reio_v2/fid3_dev.sl` (1 node, develop QOS, `chain_fid3.sh`), `avg8_fid3.sl` (8 nodes, batch, `chain_avgN_fid3.sh`, hardened against Slurm timeouts). fid2: `runs/reio_v2/avgone.sl` (1 node, 8 ranks, 1 GPU and 7 OpenMP threads each, `MPICH_GPU_SUPPORT_ENABLED=1`, `MPICH_GPU_IPC_ENABLED=0`); `avg8.sl` for 8 nodes; chained with `chain_avgN.sh <run> <job script> <max jobs>` |

Code changes the calibration depends on (all in that branch): BPASS age-dependent emissivity `2d42d730`; `reion_accel`
`19ac96e3`; `rt_subcycling` `a99b4789`; **rho_HII advected by the hydro** `4c9d0330` (before it, Iliev Test 7 errors
scaled with the hydro dt); mechanical feedback `8b5c3cc1`; `mass_star` `8286c673`; SF overdensity uses Omega_b `83f1442c`
(was Omega_m); Chem_Ramses internal-energy conservation + RAMSES collisional rate `274dc558`; density-dependent eps
`8ab0e345`; `mass_refine_ramses` `4f86bdd3`; RK2 for the ion policy + e_int-conserving coarsening `f2373e30`;
negative-pressure fallback `f2bf5a04`; Compton `7b0f0215`.

## 2. Box, ICs, mesh

| key | value | notes |
|---|---|---|
| `[grafic] inputDir` | `ics/boxB_4mpc_256/level_008/` | z = 100, Planck-like (see README); same ICs as the RAMSES twins |
| `[mesh] xmax` etc. | 5.9603633880615234 (Mpc, = 4 cMpc/h), periodic | |
| `[amr] level_min / level_max` | 6 / 10 | blocks `bx=by=bz=4` -> dx_min 1.46 ckpc (146 pc at z = 9, 240 pc at z = 5). **Do not go coarser** (REDS needs ~150-250 pc; never CoDa III's 1.5 kpc). level_max 9 test: mech M* x1.04 / 1.23 / 1.50 at z 7.33 / 5.9 / 5, f_esc halves at z = 5; thermal FB much worse (x2.9) |
| `[amr] markers_kernel` | `RefineCondition_mass` | quasi-Lagrangian |
| `[amr] refine_young_stars` | **true** (fid3) | blocks holding a star younger than `refine_young_stars_age` are held at level_max (`30df34c2`). Without it, halos below ~2e8 Msun formed stars at levels < 10 (fid2) |
| `refine_young_stars_age / _neighbors` | **15 Myr / 1** (fid3) | 15 Myr covers the SN phase (t_SNII 10 Myr) and the bulk of the BPASS ionizing output; 1 neighbour block around each |
| `[amr] mass_refine_ramses` | true | RAMSES gas+DM criterion |
| `[cosmology] mass_refine_factor / mass_coarsen_factor` | 16 / 0.9 | **8 x coarsen must stay < refine**, else the mesh flickers and every coarsening turns velocity spread into heat (cost a round of pancake runs, KB N10) |
| `[amr] remap` | `MapUserData_mean_eint` | e_int-conserving coarsening (plain `MapUserData_mean` heats cold flows) |
| `nboctspergroup`, `use_block_data`, `loadbalance_coherent_levels 3`, `load_balancing_frequency 1` | as in ini | performance only |
| 8 cMpc/h box (box C) | `boxC_` inis: 512^3, levels 7-11 | same resolution. PO: calibration boxes should be 8 cMpc/h (the 4 cMpc/h box is a median region without massive halos); box C has 2.8x the stars per volume at z 8.4 |

## 3. Hydro (validated production recipe, KB `research/dyablo/hydro_recipe_cosmo.md`)

| key | value | why / evidence |
|---|---|---|
| `[hydro] update` | `HydroUpdate_RK2_ion` | 2nd order in time, advects rho_HII. 1st-order runs (no `h2_` in the name) gave 2-5x lower f_esc at z = 9 |
| `riemann` | `hllc` | |
| `slope_enabled / slope_limiter` | true / `minmod` | |
| dual energy / pressure fix / entropy switch | **none** | all of them fail the Galilean (boosted) pancake: per-step thresholds discard shock heat; RAMSES pressure_fix is dt-dependent. 2nd order without a fix matches RAMSES 2nd order to ~10% in IGM T(delta) |
| `negative_p_fallback` | `adiabat` | |
| `smallp / smallr` | 1e-50 / 1e-50 | larger smallp heats cold gas (KB N13) |
| `gamma0` | 5/3 | |
| `[rad] compton` | true | CMB Compton heating/cooling (KB N14) |
| validation | 4 idealised tests | `idealised_test_cases/` (pancake, Galilean pancake, adiabatic cosmo T_halo vs T_vir, single SN); rerun them on every new dyablo version |

## 4. Time stepping (the traps are here)

The global step is `dt = min(dt_cosmo, dt_hydro, dt_particles)`, then with `rt_subcycling`:
`dt = min(dt, max(f * dt, dt_rad))` and `dt = min(dt, rt_subcycling_nmax * dt_rad)`; RT and chemistry are then
subcycled with the gas frozen. f = `rt_subcycling_dt_fraction`.

| key | calibration run v1 | fiducial (2026-11-30) | notes |
|---|---|---|---|
| `[dt] dt_kernel` | `Compute_dt_cosmology,Compute_dt_hydro,Compute_dt_particle_velocity,Compute_dt_rad` | same | |
| `[dt] hydro_cfl / particle_cfl` | 0.8 / 0.8 | same | |
| `[cosmology] da` | 1.05 | **1.01** | max growth of a per step (code default 1.02). It only matters before the first stars (afterwards dt_cosmo is ~700x larger than the hydro/RT dt). The fiducial was protected by accident: at 0.01 c with f = 0.25 its early steps were RT-limited to ~0.25 x the da-step (~1.25% per step). With `reion_accel` or f = 1 that limit goes and 1.05 is used: the first star forms at a = 0.0516 instead of 0.0493 and the whole SF history lags ~2% in a (**-13% M\*** from a = 0.09 to z = 5). da = 1.01 restores the fiducial (test `h2_..._raccel_da1.01`: 260 stars at a = 0.067 vs 238 fiducial, 177 with da 1.05). Costs ~120 extra cheap steps (0.2%) |
| `[rad] rt_subcycling` | true | true | |
| `[rad] rt_subcycling_dt_fraction` | 0.25 (default) | **1** | 0.25 was chosen on 2026-11-07 from Iliev Test 7 runs that predate the rho_HII advection fix. With the production hydro, Test 7 at f = 1: max|dxHI| relative 12% max / 0.18% median, no front shift, clump neutral mass -1.3% (RAMSES `rt_nsubcycle` 1000: similar). Cosmological twin at 0.1 c (`..._crad0.1_f1`): reionization history within dz 0.02, M* -1 to -3.6%, f_esc within run-to-run noise, **2.6x cheaper** (85 vs 225 node-h). Details: KB `research/dyablo/rt_subcycling_dt_fraction.md`, `comparisons/compare_f1_*` |
| `[rad] rt_subcycling_nmax` | 1000 (default) | same | |
| `[rad] reion_accel` | false | **true** | skips M1 transport and the RT dt limit until the first star (chemistry still runs). Saves ~1 of 28 node-h at 0.01 c, ~6% at 0.1 c; more in big boxes. Needs da = 1.01 (above) |
| `[rad] subcycling_frac_change / subcycling_nitmax` | 0.1 / 1000 (default) | same | chemistry subcycling |

Scaling note (PO): whenever costing large runs, quote both f = 0.25 and f = 1. At 0.1 c the step is f x the hydro dt,
so every module (MG, hydro, AMR) pays 1/f more steps.

## 5. Gravity

| key | value | notes |
|---|---|---|
| `[gravity] solver` | `GravitySolver_multigrid` | |
| `MG_eps` | 1e-3 | |
| GPU count | 8, 64, 512 GPUs (1, 8, 64 nodes) | the MG solve prefers powers of 8 GPUs (only the MG solve drops to the largest power of 8; the rest uses all GPUs). Small runs and tests: 1 or 8 nodes, not 2/4/16 |
| particles | `ParticleUpdate_CIC_move`, `ParticleUpdate_CIC_density` | |

## 6. Star formation

| key | value | why / evidence |
|---|---|---|
| `[particles] spawn` | `ParticleUpdate_star_formation` | Schmidt law rho_dot = eps rho / t_ff |
| `epsilon_star` | 0.03 | |
| `epsilon_star_density_slope` | 0.5 | eps = 0.03 (n/n_th)^0.5 ... |
| `epsilon_star_max` | 0.1 | ... capped at 0.1. Constant eps 0.03 twin: 1.2x M*, global f_esc 0.65x, x_HII 0.88 at z = 5 (vs 0.96) |
| `density_threshold` | 0.1 H/cm^3 | |
| `mean_overdensity_threshold` | 200 | gas overdensity Delta Omega_b rho_c (code fix 83f1442c; was Omega_m) |
| `temperature_threshold` | 2e4 K | |
| `poisson_sf` | **fiducial** (fid3) | number of star particles per cell per step drawn from Poisson(lambda). `old_buggy` = the upstream draw (`Proba += lambda/n` instead of `*=`, KB N16): <N> = 1 - e^-lambda for small lambda, i.e. too few stars once lambda ~ 0.1-1. The lambda > 10 Gaussian branch has mean lambda - 0.5, as in RAMSES (left as is). Unit test + regression + hydro suite: `runs/fid3/` |
| `rng` | **pool** | Kokkos random pool. `hash` = rank-independent draws for tests comparing runs (rank/decomposition changes); never in production |
| `mass_star` | **1e4 Msun** | particle mass quantum (~100 SNe per particle, the mechanical-FB regime). Without it particles are ~3.6e3 Msun at z > 11.5 and grow as a^3; all runs were redone from ICs on 2026-11-12 because it was missing. Re-check if dx_min or n_th changes |

## 7. Supernova feedback

| key | value | why / evidence |
|---|---|---|
| `[particles] source_term` | `ParticleUpdate_NGP_src_bpass,ParticleUpdate_feedback_mechanical` | **mechanical** (Kimm & Cen 2014). Thermal twin: 1.4x M*, f_esc 0.8x, and degrades badly at level_max 9 (M* x2.9 at z = 5 vs x1.5 for mech) -> mech kept for resolution robustness |
| `M_SNII` | 5 Msun | 1 SN per 25 Msun formed = **2x** the default (`snx2`): 4e49 erg/Msun. FB-strength series A (same SF): x_HII(z=5) 0.96 / 0.41 / 0.14 for 2x / 4x / 10x |
| `eta_SNII` | 0.2 | |
| `E_SNII` | 1e51 erg | |
| `t_SNII` | 10 Myr | scan (constant-eps mech 2x): x_HII 0.22 / 0.30 / 0.36 for 3 / 10 / 20 Myr |
| `yield_SNII` | 0.1 | |

## 8. Radiative transfer, chemistry, sources

| key | value | why / evidence |
|---|---|---|
| `[rad] update` | `RadUpdate_euler_M1` | M1, one photon group, **GLF flux** (Lax-Friedrichs with wave speed c_rad; fixed in the code), first order. GLF keeps isotropic point sources isotropic; HLL gives sharper shadows but axis-aligned artefacts around point sources. The RAMSES twins use `rt_flux_scheme='glf'` too |
| `c_rad` | **0.01 c** | the calibration speed. 0.1 c (vs the matching reion_accel run): M* -2 to -7%, global f_esc +10-20% at z >= 5.9, reionization ends earlier (z ~ 5.3). RAMSES 0.01 c vs 0.1 c: M* +3 to +6%, f_esc -13 to -18% at z >= 5.9 (opposite sign, open question, `comparisons/compare_crad_codes`). 1 c run (`_crad1`) to z = 5 |
| `[source_terms] updates` | `SourceUpdate_Ionization_Chem_Ramses` | H only (no He). Case A recombination with the (alpha_A - alpha_B) photons re-emitted in the cell (not on-the-spot); RAMSES twins use `rt_otsa=.false.` too |
| `temp_black_body` | 5e4 K | sets the photo-ionization cross-section / photon energy |
| `xe_start` | 1.2e-3 | initial ionized fraction (read by the grafic ICs) |
| `small_erad` | 1e-10 | |
| `source_model` | `bpass` | age-dependent emissivity per star particle |
| `emissivity_file` | `REDS_src_files/SSP_BPASSv2.2.1_kroupa_binary_MMax300_..._emissivites_mags_betas.txt` | single-burst BPASS v2.2.1 binary Kroupa, **M_max = 300** (`ssp300`). M_max 100 vs 300 (4x SN): x_HII(z=5) 0.23 vs 0.41. Tables in `src_files/` |
| `emissivity_Z` / `emissivity_tmax` | 0.001 / 200 Myr | |

## 9. Run control and output

| key | value | notes |
|---|---|---|
| `[run] t_end_var / tEnd` | aexp / 0.16666667 | z = 5 |
| `output_slice_var / output_timeslice` | aexp / 0.005 | snapshot every 0.005 in a (the dashboards read these) |
| `checkpoint_frequency` | 1000 | **at 0.1 c use 500** (a 2 h job may not reach 1000 iterations, then it never checkpoints and restarts from the ICs) |
| `dump_averages` | true | IGM history per step -> `averages.txt` (Gamma averaged over cells with x_HII > 0.99) |
| `write_variables` | rho, rho_HII, momenta, e_tot, e_rad, fluxes, src, src_ndot, zreion, level | needed by the dashboard (f_esc through R200, UV magnitudes) |
| `[units]` | time 1 Myr, length 1 Mpc, density 1 kg/m^3 | `[ini] convert_units = true` |

## 10. Keys that are in the ini but inert in this setup

`[rad] temperature` (only the Stromgren / clump test ICs read it); `[rad] spawn_rate` (photon rate of the `constant`
source model; with `bpass` only the averages logger reads it); `[rad] t_life_star` (with `bpass` it only defines the
young-star-mass field `src`; photons come from the table up to `emissivity_tmax`); `[dt] dt` (initial guess).

## 11. Traps checklist for a new run

1. `da = 1.01` whenever `reion_accel = true` or `rt_subcycling_dt_fraction = 1`.
2. Compare like with like: a run with `reion_accel` on and da 1.05 is not comparable with the fiducial or v1 (-13% M*). The
   existing `_crad0.1`, `_crad1`, `_crad0.1_f1` and `_raccel` runs all have that offset; the clean c_rad pair is
   `_raccel` (0.01 c) vs `_crad0.1` (0.1 c).
3. `mass_star = 1e4 solar_mass` present; refine/coarsen pair with 8 x coarsen < refine.
4. 0.1 c: `checkpoint_frequency = 500`, 8 nodes (`avg8.sl`; 1 -> 8 nodes is ~5x faster after the first stars at 0.1 c,
   only ~2x at 0.01 c, so keep 0.01 c runs on 1 node).
5. Tests started from a production restart ini: ini keys are case-insensitive and restart inis use lowercase keys;
   replace `outputdir` case-insensitively and check there is exactly one, else the test writes into the production
   run directory.
6. Never edit a running chain script; kill it by PID first.
7. New dyablo version: rerun the 4 idealised hydro tests and Iliev Test 7 before trusting it.
8. fid3 switches need dyablo >= `061a4f31`: older binaries do not implement `poisson_sf` / `refine_young_stars`; use `dyablo_fid3/build_fid3` (or a newer build of `REDS_hydro`).
9. `rng = hash` only in tests; production `rng = pool`.

## 12. Analysis settings behind every calibration plot

dyablo_tools `dashboard_dyablo_reio` (`run_dashboard.py`, `compare_dashboard.py`): FoF b = 0.15 (b = 0.2 over-links at
high z), >= 20 particles; stars within R200; f_esc through R200 two ways (M1 flux through the shell, and ray-traced
exp(-sigma N_HI) from every star to 1728 HEALPix points, photon-weighted); BPASS UV magnitudes; Gamma over cells with
x_HII > 0.99. Standard set per comparison: CSFRD, UV LF (z 6-8 by default), SMHM, f_esc vs Mh / M* / M_UV, x_HII(z),
Gamma, tau. Labels spell out SF, FB type and t_SNII.

## 13. Which run validates what

| question | runs | result |
|---|---|---|
| hydro vs RAMSES | `eps0.01_rk2_ei_rr_cmp` vs `RAMSES_eps0.01_s1_b0_ics` | galaxies match at z = 5 |
| fiducial vs RAMSES-RT | fiducial vs `RAMSES fidmech_c0.01` (`comparisons/ramses_box_*`, `runs/ramses_box/cmp_fidmech_c0.01`) | M* 1-7%, escaping photons 2-12%, RAMSES x_HII slightly ahead |
| FB type | fiducial vs `h2_eps0.03n0.5c0.1_snx2_ssp300` (+ level_max 9 pair) | mech kept |
| sqrt(n) SF | fiducial vs `h2_eps0.03_mech_snx2_ssp300` | sqrt(n) kept |
| FB strength, M_max | series A/B, `snx4_ssp100/300` | 2x, M_max 300 |
| box size | `boxC_h2_eps0.03n0.5c0.1_mech_snx2_ssp300` | 4 cMpc/h calibration does not fully hold in 8 cMpc/h |
| c_rad | `_raccel` vs `_crad0.1` (vs `_crad1`); RAMSES `fidmech_c0.01` vs `_c0.1` | small M* effect; f_esc response differs between codes |
| f = 1 | Iliev Test 7 (dyablo + RAMSES), `_crad0.1` vs `_crad0.1_f1` | f = 1 adopted |
| da | `_raccel` vs `_raccel_da1.01` vs fiducial | da = 1.01 adopted |
| young-star refinement | `_fid2` vs `_fid2_ysr15n1` (`comparisons/compare_ysr_*`, halo maps) | earlier reionization, SF halos at level_max; adopted in fid3 |
| Poisson fix | `_fid2_ysr15n1` vs `_fid3` (`reio_v2/compare_fid3_z*`) | +8% M* at z = 5, other observables unchanged; adopted in fid3 |
| running | `boxC_h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid3_crad0.1` (fid3, 8 cMpc/h, 0.1 c, 8 nodes, from 2026-12-17; est. ~600 node-h): twin of `boxC_..._crad0.1` (done, 482 node-h) | |
