#!/bin/bash
#SBATCH -A AST031
#SBATCH -J sedov_ra
#SBATCH -o /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/sedov_ramses/sedov_ra-%j.out
#SBATCH -t 00:30:00
#SBATCH -p batch
#SBATCH -q debug
#SBATCH -N 1
# 2026-11-30 (PO hydro note): RAMSES Sedov twins, slope_type 0 (first order) and 1 (MUSCL-Hancock), CPU, 56 ranks.
module load PrgEnv-gnu
B=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026
H=$B/runs/hydro_notes/sedov_ramses
for n in ra_s1 ra_s0; do
  cd $H/$n; date; srun -N 1 -n 56 -c 1 $B/ramses/bin/ramses_rt13d $n.nml > run.log 2>&1; echo "$n rc=$? $(date +%T)"; tail -3 run.log
done
