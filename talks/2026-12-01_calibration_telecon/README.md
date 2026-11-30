# Calibration telecon, 2026-12-01 (beamer)

`talk.pdf` (built from `talk.tex`: `pdflatex talk.tex` twice; on Frontier `module load Core/24.00 texlive/20220321`).
28 slides + 4 backup (2026-11-30 late: + mech vs thermal maps, hydro-scheme maps, JWST detection stamps, 64 cMpc/h cost estimate). Story: dashboard -> constant-eps failure -> sqrt(n) SF -> mechanical FB -> MEGATREND and the FB-strength
campaign (partial trend) -> SN x2 + BPASS M_max 300 -> fiducial -> RAMSES-RT consistency -> c_red 0.01c vs 0.1c -> 4 vs 8 cMpc/h
-> status -> open questions (RAMSES vs dyablo c_red response last).

Numbers come from `JOURNAL.md`, `FIDUCIAL_SETUP.md` and the `comparisons/` sets.

| figure (figs/) | source |
|---|---|
| `dash_*` | `dashboards/h2_eps0.03n0.5c0.1_mech_snx2_ssp300/` (fiducial v1) |
| `fail_cf_*`, `fail_h2_*` | `comparisons/compare_cf_z5`, `compare_h2_z5` |
| `twins_*` | `comparisons/compare_twins_z5.00` |
| `lmax9_csfrd` | `comparisons/compare_lmax9/z5.00` |
| `fbwA_xhii`, `mmax_xhii`, `fbtrend_z9` | `comparisons/compare_fbw_A_z5.00`, `compare_fbw_M_z5.00`, `fbw_trend/fbtrend_a0.100` |
| `ramses_*` | `comparisons/ramses_box_cmp_fidmech_c0.01/z5.00` |
| `crad_fesc_age` | `comparisons/crad_0.01c_vs_0.1c/fesc_age/crad_raccel_fesc_age.png` |
| `box_uvlf`, `boxC_mock_lf` | `comparisons/box_size_4_vs_8mpc`, `boxC_lf_postproc/mock_photometry` |
| `da_test` | `comparisons/compare_da_test.png` |
| **new** `megatrend` | `scripts/megatrend.py` (M*, f_esc, escaping rate, x_HII vs SN energy, series A/B, z = 9 / 6.7 / 5, from `fbw_trend/*.txt`) |
| **new** `crad_ratio` | `scripts/crad_ratio.py` (0.1c / 0.01c ratios, dyablo `compare_crad_raccel` and RAMSES `compare_crad_codes` budgets) |
| **new** `path_xhii` | `scripts/path_xhii.py` (x_HII(z) along the path to the fiducial, `tables/averages`; two curves stop at z ~ 7.3) |
| **new** `box_*_z5` | `compare_dashboard.py` fiducial 4 vs 8 cMpc/h at z = 5 (runs/reio_v2/talk_20261201/box_z5) |
| **new** `maps_fb_halo*`, `maps_fb_summary.txt` | `scripts/halo_maps_fb.py` (copy of `halo_porosity_maps.py`): fiducial vs thermal twin, same halos, z = 7.33 (AT=0.12, HALOS=0,1,5,20); sky maps on -3..0 |
| **new** `hydro_mech_halo2`, `hydro_th_halo2` | crops of `maps/porosity_z9/halo_porosity_2.png` (1st order vs production hydro, z = 9) |
| **new** `detect_stamps_z6.69` | `scripts/detect_stamps.py` (copy of boxC_lf_postproc `halo_maps.py`, slide layout): `--logm 10.25 10.5 99 --surveys JADES` on `boxC_iter0070666.npz` |
| **new** `fail2_*` | production-hydro failure set at z = 5 (`scripts/after_dash.sh`: compare_dashboard of const 0.01 thermal, const 0.03 mech 2x, sqrt(n) thermal, sqrt(n) mech 2x, fiducial); budgets in `figs/fail_budget_z5.txt` |
