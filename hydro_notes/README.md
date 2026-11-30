# hydro_notes

Technical notes on the dyablo hydro used for REDS.

- `hydro_note.pdf` (`hydro_note.tex`, 2026-11-30): first order -> SSP-RK2 + minmod, the other production ingredients
  (e_int-conserving coarsening, RAMSES-like refinement, IC pressure floor, Compton, negative-pressure fallback) and the
  pressure-fix / dual-energy options we tried, with the exact code diffs and the idealised tests (Sedov-Taylor dyablo and
  RAMSES, Zel'dovich pancake at rest and boosted, adiabatic cosmological twin, single SN) and the impact on f_esc.
  Written for D. Aubert and K. Tep.
- `figs/`: figures; `scripts/`: Sedov setups (dyablo inis + job, RAMSES namelists + job), Sedov analysis (exact solution),
  pancake figure script.
- Build: `pdflatex hydro_note.tex` twice (Frontier: `module load Core/24.00 texlive/20220321`).
