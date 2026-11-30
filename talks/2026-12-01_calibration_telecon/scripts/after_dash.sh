#!/bin/bash
# 2026-11-30 (PO telecon slides): after dash_fbw job 6037406 (z = 5 dashboards of h2_eps0.03_mech_snx2 and h2_eps0.03n0.5c0.1_mech_snx2):
# refresh their averages tables in REDS_calib, redo path_xhii.png, and a production-hydro "failure" comparison at z = 5.
B=/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026; R=$B/runs/reio_v2; T=$B/REDS_calib; H=$B/analysis/dyablo_tools/dashboard_dyablo_reio
cd $R/talk_20261201 || exit 1; module load cray-python/3.11.7 >/dev/null 2>&1; . $B/analysis/pyenv/bin/activate; export OMP_NUM_THREADS=1
for r in h2_eps0.03_mech_snx2 h2_eps0.03n0.5c0.1_mech_snx2; do cp -u $R/$r/dashboard/averages.txt $T/tables/averages/$r.txt; tail -1 $T/tables/averages/$r.txt | awk -v r=$r '{print r, "z_end", $3, "x", $4}'; done
python -I path_xhii.py path_xhii.png && echo path ok
python -I $H/compare_dashboard.py --out fail_h2_z5 --z 5 --ref $R/h2_eps0.03n0.5c0.1_mech_snx2_ssp300 \
  --title "production hydro, 4 cMpc/h, t_SNII 10 Myr; M_max 100 (5 Myr const-SFR table) unless ssp300" \
  $R/eps0.01_rk2_ei_rr_cmp:eps0.01const_thermal_t10 $R/h2_eps0.03_mech_snx2:eps0.03const_mech_snx2_t10 \
  $R/h2_epsn0.03c0.1:eps0.03n0.5c0.1_thermal_t10 $R/h2_eps0.03n0.5c0.1_mech_snx2:eps0.03n0.5c0.1_mech_snx2_t10 \
  $R/h2_eps0.03n0.5c0.1_mech_snx2_ssp300:fiducial_eps0.03n0.5c0.1_mech_snx2_t10_ssp300 > fail_h2_z5.log 2>&1; echo "compare rc=$?"
M=$R/h2_eps0.03n0.5c0.1_mech_snx2_ssp300; G=""
for q in eps0.01_rk2_ei_rr_cmp:eps0.01const_thermal_t10 h2_eps0.03_mech_snx2:eps0.03const_mech_snx2_t10 h2_epsn0.03c0.1:eps0.03n0.5c0.1_thermal_t10 h2_eps0.03n0.5c0.1_mech_snx2:eps0.03n0.5c0.1_mech_snx2_t10 h2_eps0.03n0.5c0.1_mech_snx2_ssp300:fiducial; do
  d=${q%%:*}; l=${q#*:}; it=$(python -I $R/snap_at.py $R/$d 0.16666667); G="$G $l:$R/$d/dashboard/halos_iter$(printf %07d $it).txt:5.9603633880615234"; done
BUDGET_TITLE="path to the fiducial, z = 5" python -I $R/boxsize/budget_mh.py fail_budget_z5.png $G > fail_budget_z5.txt 2>&1; grep "^==" fail_budget_z5.txt | sed 's/Ndot_int in.*//'
