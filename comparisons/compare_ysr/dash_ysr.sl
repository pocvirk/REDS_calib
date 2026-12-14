#!/bin/bash
#SBATCH -A AST031
#SBATCH -J dash_ysr
#SBATCH -o /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/reio_v2/dash_ysr-%j.out
#SBATCH -t 02:00:00
#SBATCH -p batch
#SBATCH -q debug
#SBATCH -N 1
# 2026-12-13: dashboard + halo_levels of fid2_ysr15n1 at fid2's dashboard redshifts (aexp matched). usage: sbatch dash_ysr.sl <iter> ...
HERE=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/dyablo_tools/dashboard_dyablo_reio
PYENV=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/pyenv
export FOF_DYABLO=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/dyablo_tools/dyablo_fof/fof
module load cray-python/3.11.7 PrgEnv-gnu cray-hdf5-parallel
. $PYENV/bin/activate
cd /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/reio_v2
R=h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid2_ysr15n1
srun --exact -N 1 -n 1 -c 56 python -I -W ignore $HERE/run_dashboard.py $R --snap "$@" --nproc 14 > $R/dashboard_$SLURM_JOB_ID.log 2>&1; echo "dash rc=$? $(date +%T)"
DASH_NPROC=56 srun --exact -N 1 -n 1 -c 56 python -I -W ignore $HERE/halo_levels.py $R > $R/halo_levels_$SLURM_JOB_ID.log 2>&1; echo "levels rc=$? $(date +%T)"
