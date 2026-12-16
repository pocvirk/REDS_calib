# compare_ramses_nosub: RAMSES-RT with and without RT subcycling (rt_nsubcycle 1 vs 100)

Status 2026-12-16 16:30 (riker Claude): **c0.01 done; c0.1 nsub100 done, nsub1 running** (a = 0.122 of 0.1667). Interim delivery.
**Correction 2026-12-16:** the first version (commit 33b06e9) overcounted photons in flight in the budget (RAMSES-RT writes rt_c x N_p,
a flux, `rt_output_hydro.f90:101`; read as a density: x1.25 at 0.01 c, x12.5 at 0.1 c). Budget numbers below are corrected; the
dashboards (f_esc, x_HII, Gamma) always used the right conversion.
Procedure and motivation: KB `research/ramses/unistra_rt_nosubcycle.md` (Joki Rosdahl's hypothesis: with adaptive per-level time
steps, subcycled RT in RAMSES-RT may not conserve photons across levels, which could explain the dyablo vs RAMSES disagreement on
the c_rad 0.01 c -> 0.1 c trend of M* and f_esc). Code, namelists, scripts: GitHub `pocvirk/ramses_REDS` (`reds/namelists/*_pool.nml`,
`reds/analysis/nosub/`).

## Runs (box B, 4 cMpc/h, 256^3, levels 8-12, REDS recipe mech snx2 t10; OLCF riker, 4 CPU nodes = 512 MPI ranks each)
| label | run dir (riker `ramses_REDS_runs/`) | rt_nsubcycle | c_rad | status | wall / node-h | fine steps |
|---|---|---|---|---|---|---|
| RAMSES mech t10 c0.01 nsub1 (riker) | `nosub_c0.01_pool` | 1 | 0.01 c | done (z = 5) | 6.2 h / 25 | 78718 |
| RAMSES mech t10 c0.01 nsub100 (riker) | `sub100_c0.01_pool` | 100 | 0.01 c | done (z = 5) | 3.5 h / 14 | 34705 |
| RAMSES mech t10 c0.1 nsub1 (riker) | `nosub_c0.1_pool` | 1 | 0.1 c | running (a = 0.122 at 35 h) | ~2.5 days / ~200-250 (proj.) | |
| RAMSES mech t10 c0.1 nsub100 (riker) | `sub100_c0.1_pool` | 100 | 0.1 c | done (z = 5), dashboard pending | 11.2 h / 45 | 36665 |
| RAMSES mech t10 c0.01 nsub100 (Frontier twin) | `reds/reference/runs/RAMSES_fidmech_c0.01_nsub100` | 100 | 0.01 c | Frontier, 448 ranks | | |

Namelists = the Frontier twins except `rt_nsubcycle` and `walltime_hrs`. Star formation uses the default per-rank random stream
(`sf_rng_hash = .false.`), which depends on the rank count: the riker nsub100 runs are a second, independent realization of the
Frontier twins, which gives the realization scatter. nsub1 needs 2.27x the fine steps of nsub100 at c0.01 (cost model: 2.3x).
mcons at z = 5: -1.0e-3 (nsub1), -9.7e-4 (nsub100).

Validation (KB section 5; hash RNG, `val_c0.01_sub100_hash`, 128 ranks): A and B PASS (661 identical SF draws, identical to Frontier up to
a = 0.07), C FAIL only on level-12 grid count (+7%); PO declared it passed. Riker is ~2.4x faster per core than Frontier.

**Superseded: `sf_rng_key = 'cell'` runs** (`nosub_c0.01`, `sub100_c0.01_cell`, as the KB page first prescribed). Keying the SF draw on
the cell alone makes SF all-or-nothing per cell; it suppressed f_esc (0.01-0.05 at z <= 6.7) and reionization (x_HII(z = 5) = 0.26 / 0.39
vs 0.99 for the twins), so these runs do not represent the recipe. `'cell_step'` decorrelates as soon as the time steps differ (they do
between nsub1 and nsub100), so PO chose the default pool RNG and an nsub100 rerun on riker as the control. Numbers in `answer_table_c0.01.md`.

## Answer table, c0.01 (`answer_table_c0.01.md`; M* = stars within R200 of fof halos, f_esc = global ray-traced fesc_RT(R200), x_HII volume-weighted)
| run | z = 7.33: M* [Msun] / f_esc / x_HII | z = 6.69 | z = 5.90 | z = 5.00 |
|---|---|---|---|---|
| RAMSES c0.01 nsub1 (riker) | 1.64e8 / 0.172 / 0.182 | 2.84e8 / 0.147 / 0.302 | 5.33e8 / 0.109 / 0.568 | 1.29e9 / 0.054 / 0.924 |
| RAMSES c0.01 nsub100 (riker) | 1.57e8 / 0.162 / 0.241 | 2.94e8 / 0.144 / 0.408 | 5.26e8 / 0.107 / 0.721 | 1.24e9 / 0.076 / 0.992 |
| RAMSES c0.01 nsub100 (Frontier twin) | 1.58e8 / 0.165 / 0.246 | 2.79e8 / 0.166 / 0.404 | 5.28e8 / 0.105 / 0.711 | 1.29e9 / 0.071 / 0.993 |
| dyablo c0.01 (context) | 1.60e8 / 0.188 / 0.201 | 2.99e8 / 0.152 / 0.334 | 5.70e8 / 0.120 / 0.623 | 1.38e9 / 0.061 / 0.958 |

c0.1 rows and the 0.01 c -> 0.1 c changes (the question of KB section 1) follow when `nosub_c0.1_pool` reaches z = 5.

## Findings so far
1. **c0.01: same sources, same escape, later reionization with nsub1.** M*, intrinsic photon rate, global f_esc (`fesc_z_pool_c0.01.png`)
   and the cumulative photons escaping R200 (2.31e69 vs 2.35e69 by z = 5) agree between nsub1 and nsub100, but nsub1 reionizes later:
   x_HII 0.47 vs 0.62 at z = 6.14, 0.924 vs 0.992 at z = 5 (`xhii_pool_c0.01.png`; delay Delta z ~ 0.3). The two nsub100 realizations agree to ~1%.
2. **Box photon budget (`budget_c0.01.png` / `.txt`, `budget_c0.1.png` / `.txt`, per-output totals in `budget_json/`).** Closure =
   (dN_HII + case-B recombinations + dN_photons in flight) / photons emitted by all stars, cumulative from z = 14.4:

   | z | c0.01 nsub1 | c0.01 nsub100 riker / Frontier | c0.1 nsub1 | c0.1 nsub100 riker / Frontier |
   |---|---|---|---|---|
   | 9.00 | 1.02 | 1.13 / 1.14 | 1.00 | 0.79 / 0.78 |
   | 7.33 | 1.00 | 1.14 / 1.14 | 1.02 | 0.90 / 0.89 |
   | 6.14 | 1.01 | 1.10 / 1.11 | (running) | 0.96 / 0.96 |
   | 5.00 | 1.01 | 1.08 / 1.07 | (running) | 1.01 / 1.02 |

   **nsub1 conserves photons at both c_rad (to 1-2%). nsub100 does not, and the error changes sign with c_rad:** at 0.01 c it gains
   7-15% before z ~ 7.3 (13-14% at z 9-7.3; +7% over z 7.3 -> 5); at 0.1 c it loses 20-28% before z ~ 9, then the deficit shrinks (interval z 7.3 -> 5: +3%)
   and the cumulative closure reaches ~1.0 at z = 5. The two nsub100 realizations agree to <= 0.01 at every z: systematic, not noise.
   At 0.01 c the excess (~1.5e69 photons by z = 5) is about all the hydrogen ionized in the box, enough for the earlier reionization at
   equal f_esc. This supports Joki's hypothesis: subcycled RT with adaptive (per-level) time steps does not conserve photons.
   Caveats: rates from 22 snapshots (trapezoid in time); recombinations are ~90% of the budget. Collisional ionization is excluded
   (snapshot values jump x1000 on fresh hot SN cells; integrating them is meaningless); temperature from pressure, mu = 1/(1+x), pure H.
3. **c_rad trend, interim (z >= 7.33; `budget_json/*`, total M* of all stars):**

   | 0.01 c -> 0.1 c at z = 7.33 | RAMSES nsub1 | RAMSES nsub100 (riker / Frontier) | dyablo (context) |
   |---|---|---|---|
   | x_HII (volume) | 0.181 -> 0.221 (up) | 0.241 / 0.246 -> 0.164 / 0.158 (down) | 0.201 -> 0.213 (up) |
   | M* | 1.727e8 -> 1.715e8 Msun (-0.7%) | 1.659e8 / 1.648e8 -> 1.770e8 / 1.750e8 (+6%) | down (halo M* 1.60e8 -> 1.34e8) |

   nsub100 shows the RAMSES trend of KB section 1 (M* up at 0.1 c), consistent with losing photons early at 0.1 c and gaining them at
   0.01 c. Without subcycling the M* increase disappears and x_HII moves with c_rad as in dyablo. The f_esc trend and the z <= 6.69 rows
   follow when `nosub_c0.1_pool` reaches z = 5.
4. **f_esc vs stellar age (`fesc_age/`, c0.01)**: no systematic nsub1 / nsub100 difference in any age or halo-mass bin at z 11.5-5. Unlike
   dyablo's c_rad effect (young < 3 Myr stars), the subcycling effect is not in the escape from star-forming regions.
5. Context: at c0.01 dyablo's x_HII(z) lies between RAMSES nsub1 and nsub100, closer to nsub1.

## Next
- c0.1: dashboards, f_esc and the answer table when `nosub_c0.1_pool` reaches z = 5; verdict on KB section 1.
- Locating the photon error (not started, PO to decide): idealised RT test across a level boundary with rt_nsubcycle 1 vs 100, at 0.01 c and 0.1 c.

## Files
`xhii_pool_c0.01.png`, `fesc_z_pool_c0.01.png`, `budget_c0.01.png` / `.txt`, `budget_c0.1.png` / `.txt` (c0.1 nsub1 to z = 7.33),
`budget_json/c0.{01,1}_nsub{1,100}_riker/`, `budget_json/c0.{01,1}_nsub100_frontier/` (`b_<nout>.json`, Frontier outputs read in place),
`fesc_age/cmp_pool_nsub1_vs_nsub100_{age,gas}.png` + `.txt`, `answer_table_c0.01.md`. Single-run dashboards (IGM history + z = 7.33,
6.69, 5.90, 5.00): `dashboards/RAMSES_nosub_c0.01/` (nsub1), `dashboards/RAMSES_nosub_c0.01_nsub100ctrl/` (riker nsub100).
Scripts: `pocvirk/ramses_REDS` `reds/analysis/nosub/`.
