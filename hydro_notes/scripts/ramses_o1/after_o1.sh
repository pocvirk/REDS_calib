#!/bin/bash
# 2026-11-30 (PO hydro note): after the RAMSES first-order twin (fidmech_c0.01_o1, job 6037507) ends: dashboards at a = 0.10 / 0.12
# (o1; o2 at a = 0.10), photon budgets at z = 9 / 7.33, halo maps (o1 vs o2). Debug QOS, one job at a time. Log: after_o1.log
B=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026; H=$B/analysis/dyablo_tools/dashboard_dyablo_reio
R=$B/runs/ramses_box; F=$B/runs/reio_v2/h2_eps0.03n0.5c0.1_mech_snx2_ssp300; O=$B/runs/hydro_notes/ramses_o1; BOX=5.9603633880615234
cd $O; module load cray-python/3.11.7 >/dev/null 2>&1; . $B/analysis/pyenv/bin/activate; export OMP_NUM_THREADS=1
say() { echo "$(date +%m-%d_%H:%M) $*"; }
waitjob() { while squeue -h -j $1 2>/dev/null | grep -q .; do sleep 60; done; say "job $1 $(sacct -j $1 -X -n -o State,Elapsed | xargs)"; }
waitjob 6037507
outn() { for o in $R/$1/output_*; do nn=${o##*_}; [ -f $o/info_$nn.txt ] && printf "%s %s\n" $((10#$nn)) "$(grep '^aexp' $o/info_$nn.txt | awk '{print $3}')"; done | awk -v a=$2 '{d=$2-a; if(d<0)d=-d; if(d<2e-3) print $1}' | tail -1; }
o1_10=$(outn fidmech_c0.01_o1 0.10); o1_12=$(outn fidmech_c0.01_o1 0.12); o2_10=$(outn fidmech_c0.01 0.10); o2_12=$(outn fidmech_c0.01 0.12)
say "outputs: o1 a=0.10 $o1_10, a=0.12 $o1_12; o2 a=0.10 $o2_10, a=0.12 $o2_12"
[ -n "$o1_10" ] || { say "o1 did not reach a = 0.10: stop"; exit 1; }
j=$(sbatch --parsable -t 01:00:00 -J dash_o1 --export=ALL,DASHBOARD_DIR=$H -o $O/dash_o1-%j.out $H/run_dashboard.sl $R/fidmech_c0.01_o1 --ref $F --name RAMSES_mech_snx2_t10_c0.01_1st_order --snap $o1_10 $o1_12); say "dashboard o1 job $j"; waitjob $j
j=$(sbatch --parsable -t 01:00:00 -J dash_o2 --export=ALL,DASHBOARD_DIR=$H -o $O/dash_o2-%j.out $H/run_dashboard.sl $R/fidmech_c0.01 --ref $F --name RAMSES_mech_snx2_t10_c0.01_fixed --snap $o2_10); say "dashboard o2 a=0.10 job $j"; waitjob $j
for pair in "9.00 $o1_10 $o2_10" "7.33 $o1_12 $o2_12"; do set -- $pair; z=$1
  [ -n "$2" ] && [ -n "$3" ] || continue
  BUDGET_TITLE="RAMSES-RT fiducial recipe: MUSCL-Hancock vs 1st order, z = $z" python -I $B/runs/reio_v2/boxsize/budget_mh.py $O/budget_z$z.png \
    RAMSES_MUSCL-Hancock:$R/fidmech_c0.01/dashboard/halos_iter$(printf %07d $3).txt:$BOX RAMSES_1st_order:$R/fidmech_c0.01_o1/dashboard/halos_iter$(printf %07d $2).txt:$BOX > $O/budget_z$z.txt 2>&1
  say "budget z=$z rc=$?: $(grep '^==' $O/budget_z$z.txt | sed 's/Ndot_int in.*//' | tr '\n' ' ')"
done
cat > maps.sl <<EOS
#!/bin/bash
#SBATCH -A AST031
#SBATCH -J o1maps
#SBATCH -o $O/maps-%j.out
#SBATCH -t 00:45:00
#SBATCH -p batch
#SBATCH -q debug
#SBATCH -N 1
module load cray-python/3.11.7; . $B/analysis/pyenv/bin/activate; cd $O
python -I -W ignore ramses_halo_maps.py 0.12 3 maps_z7.33
python -I -W ignore ramses_halo_maps.py 0.10 3 maps_z9.00
EOS
j=$(sbatch --parsable maps.sl); say "maps job $j"; waitjob $j; tail -12 $O/maps-$j.out
say "finished"
