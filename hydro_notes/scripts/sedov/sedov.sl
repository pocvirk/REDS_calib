#!/bin/bash
#SBATCH -A AST031
#SBATCH -J sedov
#SBATCH -o /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/sedov/sedov-%j.out
#SBATCH -t 00:30:00
#SBATCH -p batch
#SBATCH -q debug
#SBATCH -N 1
# 2026-11-30 (PO hydro note): Sedov 1st order / Euler+slopes / RK2 with build_avg (same hydro code as production).
D=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/dyablo_mg
H=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/sedov
module purge; source $D/build_gpu/env_frontier_gpu.sh
export OMP_NUM_THREADS=7 OMP_PROC_BIND=true MPICH_GPU_SUPPORT_ENABLED=1 MPICH_GPU_IPC_ENABLED=0
cd $H
for n in rk2 es o1; do
  date; srun -N 1 -n 8 -c 7 --gpus-per-task=1 --gpu-bind=closest $D/build_avg/dyablo/bin/dyablo $H/$n.ini > $H/$n.log 2>&1; echo "$n rc=$? $(date +%T)"
done
