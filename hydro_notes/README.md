# hydro_notes

Technical notes on the dyablo hydro used for REDS.

- `hydro_note.pdf` (`hydro_note.tex`, 2026-11-30): first order -> SSP-RK2 + minmod, the other production ingredients
  (e_int-conserving coarsening, RAMSES-like refinement, IC pressure floor, Compton, negative-pressure fallback) and the
  pressure-fix / dual-energy options we tried, with the exact code diffs and the idealised tests (Sedov-Taylor dyablo and
  RAMSES, Zel'dovich pancake at rest and boosted, adiabatic cosmological twin, single SN) and the impact on f_esc,
  including a first-order RAMSES-RT twin of the fiducial run (slope_type 0, z = 9 and 7.33; being continued to z = 5).
  Written for D. Aubert and K. Tep.
- `figs/`: figures; `scripts/`: Sedov setups (dyablo inis + job, RAMSES namelists + job), Sedov analysis (exact solution),
  pancake figure script, `ramses_o1/` (first-order RAMSES-RT twin: namelist, analysis chain, halo maps with young stars + f_esc sky maps (ramses_halo_maps2.py), x_HII plot).
- Build: `pdflatex hydro_note.tex` twice (Frontier: `module load Core/24.00 texlive/20220321`).
