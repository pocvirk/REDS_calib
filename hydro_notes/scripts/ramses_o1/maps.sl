#!/bin/bash
#SBATCH -A AST031
#SBATCH -J o1maps
#SBATCH -o /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/ramses_o1/maps-%j.out
#SBATCH -t 00:45:00
#SBATCH -p batch
#SBATCH -q debug
#SBATCH -N 1
module load cray-python/3.11.7; . /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/pyenv/bin/activate; cd /lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/hydro_notes/ramses_o1
python -I -W ignore ramses_halo_maps.py 0.12 3 maps_z7.33
python -I -W ignore ramses_halo_maps.py 0.10 3 maps_z9.00
