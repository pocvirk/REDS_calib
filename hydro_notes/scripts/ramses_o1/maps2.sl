#!/bin/bash
#SBATCH -A AST031
#SBATCH -J o1maps2
#SBATCH -o /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/ramses_o1/maps2-%j.out
#SBATCH -t 01:00:00
#SBATCH -p batch
#SBATCH -q debug
#SBATCH -N 1
# 2026-11-30 (PO): RAMSES o1 vs o2 halo maps with young stars + f_esc sky map (ramses_halo_maps2.py)
module load cray-python/3.11.7; . /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/pyenv/bin/activate; cd /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/ramses_o1; export OMP_NUM_THREADS=1
for z in 7.33 9.00; do a=$(python3 -c "print(1/(1+$z))")
  AT=$a python -I -W ignore ramses_halo_maps2.py compute /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/ramses_box/fidmech_c0.01 "RAMSES MUSCL-Hancock" m2_o2_z$z.npy
  AT=$a python -I -W ignore ramses_halo_maps2.py compute /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/ramses_box/fidmech_c0.01_o1 "RAMSES 1st order" m2_o1_z$z.npy
  AT=$a OUT=ramses_o1_maps_z$z python -I -W ignore ramses_halo_maps2.py plot m2_o2_z$z.npy m2_o1_z$z.npy
done
