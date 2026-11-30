# t1_pancake: EdS Zel'dovich pancake (Tep et al. App. B setup)

- `eds_z2.png`, `eds_z0.png`, `eds_mesh_z0.png`, `eds_scan_z0.png`, `eds_scan_z2.png`: original figures (2026-11-16/19), kept as they were.
- `eds_scan_z2.png` has **no RAMSES points**: it was made (11-16 20:00) three minutes before the snapshot-time tolerance fix in
  the plotting script (RAMSES writes its z = 2 output at a = 0.345-0.349 instead of 0.333 and was rejected). Not a missing run.
- `eds_scan_v2_z2.png`, `eds_scan_v2_z0.png`, `eds_scan_v2_summary.txt` (2026-11-30, `setup/plot_eds_scan_v2.py`): same scan with
  the RAMSES points restored, plus RAMSES MUSCL-Hancock + `pressure_fix` `beta_fix=0` (the setup of our RAMSES 3D twins).
  At z = 2 that RAMSES setup heats the converging gas around the mid-plane (x = 0.33-0.67) to 1e4-6e5 K (analytic 0.1-0.2 K),
  like RAMSES without a fix there; only beta_fix = 0.5 keeps it cold, and that setting fails the Galilean (boosted) test.
- `eds_ramses_flavours.png` (2026-11-30, `setup/plot_ramses_flavours.py`): the five RAMSES flavours on separate panels, T/mu at
  z = 2 and z = 0 (negative T as |T|, dashed). Only `pressure_fix` beta = 0.5 (1st order and MUSCL-Hancock) stays on the adiabat
  at z = 2; beta = 0 (our 3D twins) heats the converging gas to 1e4-6e5 K at z = 2 and is right outside the shock at z = 0.
