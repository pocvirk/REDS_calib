"""2026-11-30 (PO hydro note): dyablo vs RAMSES on the same EdS pancake (Tep et al. App. B), at rest and boosted by a uniform
transverse v_y (Galilean test), with the same treatment in both codes. Columns: fallback only where the energy goes negative (dyablo
production / RAMSES pressure_fix beta 0 = our 3D twins), no fix at all, pressure fix beta = 0.5 (RAMSES / its port in dyablo).
Rows: dyablo, RAMSES. Shows that each code fails where the other fails. Negative T drawn as |T| (dashed). usage: pancake_codes.py out.png [a]"""
import sys, numpy as np
src = open("/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/pancake_eds/plot_eds.py").read()
exec(src.split("Ti = {}")[0])
H = "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/pancake_eds"
Ti = {"dyablo": 317.5 * (zi / 151)**2, "RAMSES": 1.356e-2 / ai**2}
AT = float(sys.argv[2]) if len(sys.argv) > 2 else 2 / 3
P = {("dyablo", 0): ("e_dy_rk2_fbad_ei", "e_dy_rk2_fbad_ei_vy", "dyablo SSP-RK2 + adiabat fallback where p < 0\n(production)"),
     ("RAMSES", 0): ("e_ra_o2_pf0_v0", "e_ra_o2_pf0_vy", "RAMSES MUSCL-Hancock + pressure_fix $\\beta$ = 0\n(advected e_int where e_cons < 0; our 3D twins)"),
     ("dyablo", 1): ("e_dy_rk2_ei", "e_dy_rk2_ei_vy", "dyablo SSP-RK2, smallp floor only"),
     ("RAMSES", 1): ("e_ra_o2_v0", "e_ra_o2_vy", "RAMSES MUSCL-Hancock, no fix"),
     ("dyablo", 2): ("e_dy_rk2_pf_ei", "e_dy_rk2_pf_ei_vy", "dyablo SSP-RK2 + RAMSES pressure fix $\\beta$ = 0.5 (port)"),
     ("RAMSES", 2): ("e_ra_o2_pf_v0", "e_ra_o2_pf_vy", "RAMSES MUSCL-Hancock + pressure_fix $\\beta$ = 0.5")}
fig, ax = plt.subplots(2, 3, figsize=(17, 7.6), sharex=True, sharey=True)
for i, code in enumerate(("dyablo", "RAMSES")):
    X, Ra, Va, Ta = analytic(AT, Ti[code])
    for j in range(3):
        st, bo, lab = P[(code, j)]; a_ = ax[i, j]
        a_.plot(X, Ta, color="orange", lw=5, alpha=0.5, label="analytic (unshocked gas)")
        for nm, tag, c in ((st, "at rest", "k"), (bo, "boosted, v$_y$ = 2400 km/s", "C3")):
            d = load(nm, AT)
            if d is None: print("missing", nm); continue
            s = np.abs(d["x"] - 0.5) < 0.15; m = d["rho"][s]; fsh = m[d["T"][s] > 1e4].sum() / m.sum()
            far = np.median(d["T"][(np.abs(d["x"] - 0.5) > 0.2)])
            a_.plot(d["x"], np.where(d["T"] > 0, d["T"], np.nan), color=c, lw=1.4, label=f"{tag}: T$_{{max}}$ {d['T'].max():.1e} K, shocked {fsh:.0%}")
            if (d["T"] < 0).any():   # negative temperatures: |T| dashed
                a_.plot(d["x"], np.where(d["T"] < 0, -d["T"], np.nan), color=c, lw=1.2, ls="--", label=f"{tag}: |T| where T < 0")
            print(f"{nm:18s} a={d['a']:.3f} T_max {d['T'].max():.2e} shocked {fsh:.2f} far-field median T {far:.2e} T<0 {(d['T'] < 0).sum()}")
        a_.set(yscale="log", ylim=(1e-3, 3e8)); a_.grid(alpha=0.3); a_.set_title(lab, fontsize=9)
        a_.legend(fontsize=7, loc="upper left")
        if j == 0: a_.set_ylabel("T/$\\mu$ [K]")
        if i == 1: a_.set_xlabel("x / L$_{box}$")
fig.suptitle(f"EdS pancake (Tep et al. App. B), a = {AT:.3f} (z = {1/AT-1:.1f}; caustic at z = 1): same treatment in both codes, "
             "at rest (black) and boosted (red); dashed: |T| of cells with T < 0", fontsize=10)
fig.tight_layout(rect=(0, 0, 1, 0.97)); fig.savefig(sys.argv[1], dpi=110); print("wrote", sys.argv[1])
