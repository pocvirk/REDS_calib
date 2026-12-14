# Young-star refinement (ysr15n1) vs fid2, box B 4 cMpc/h (2026-12-13/14)

Runs (reio_v2): `h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid2` (fid2, mech, t10) and `..._fid2_ysr15n1` = fid2 + `[amr] refine_young_stars = true`,
`refine_young_stars_age = 15 Myr`, `refine_young_stars_neighbors = 1` (pocvirk/dyablo REDS_hydro 30df34c2): blocks containing a
star younger than 15 Myr, and their 26 neighbours, are held at level_max (10). Both pool RNG, to z = 5.

`dashboard_compare_full_z<z>.pdf` (z = 10.11 ... 5.00): compare_dashboard pages + HMF overlay with occupation fraction + halo_maxlevel_sf
side by side. Maps: `../../maps/ysr15n1_vs_fid2/`.

| | fid2 | ysr15n1 |
|---|---|---|
| stars formed z = 11 / 9 / 7.4 / 5 | +0 (ref) | +35% / +24% / +12% / -5% |
| global f_esc ray-traced (M1) at z = 5 | 0.066 (0.090) | 0.093 (0.134) |
| f_esc in halos < 3e8 Msun at z = 5 | 0.34 | 0.36 |
| z at x_HII = 0.1 / 0.5 / 0.9 | 8.29 / 6.24 / 5.19 | 8.84 / 6.46 / 5.43 |
| x_HII at z = 5 | 0.956 | 0.994 |
| star-forming halos at level 10 (z = 8) | none below ~2e8 Msun | 100% at all masses |
| cost | 1 | ~1.3x wall-clock (steps 2.4x early, 1.15x cumulative at z = 5) |

Early on the extra SF is in small halos with unchanged f_esc; at z <~ 6 the stellar mass is ~5% lower (earlier reionization) but
f_esc is ~30-40% higher in 3e8-1e10 Msun halos: holding SN / young-star blocks at level 10 opens more channels there (maps).
