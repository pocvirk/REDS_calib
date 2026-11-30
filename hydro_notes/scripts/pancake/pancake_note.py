"""2026-11-30 (PO hydro note): EdS Zel'dovich pancake (Tep et al. App. B setup, runs/pancake_eds), focused figure for the note.
Rows: T/mu and rho along x. Columns: z = 2 (before the caustic), z = 0. Top block: scheme (no fix); bottom block: pressure fix.
Reuses the readers of runs/pancake_eds/plot_eds.py (exec of its definitions)."""
import sys, numpy as np
src = open("/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/pancake_eds/plot_eds.py").read()
exec(src.split("Ti = {}")[0])
H = "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/pancake_eds"
Ti = {"dyablo": 317.5 * (zi / 151)**2, "RAMSES": 1.356e-2 / ai**2}
A = [("e_dy_o1", "dyablo 1st order", "#c44e52", "--"), ("e_dy_o2", "dyablo Euler + minmod slopes", "#e0702a", ":"),
     ("e_dy_rk2_ei", "dyablo SSP-RK2 + minmod, smallp floor", "#8fb8f0", "-"), ("e_dy_rk2_fbad_ei", "dyablo SSP-RK2 + minmod + adiabat fallback (production)", "#2a6fdb", "-"),
     ("e_ra_o1", "RAMSES 1st order (slope_type 0)", "0.55", "--"), ("e_ra_o2", "RAMSES MUSCL-Hancock (slope_type 1)", "0.25", "-")]
B = [("e_dy_rk2_fbad_ei", "dyablo SSP-RK2, no fix (production)", "#2a6fdb", "-"), ("e_dy_o1_pf_nc", "dyablo 1st order + pressure fix $\\beta$ = 0.5", "#8172b3", "--"),
     ("e_ra_o2", "RAMSES MUSCL-Hancock, no fix", "0.4", "-"), ("e_ra_o2_pf", "RAMSES MUSCL-Hancock + pressure_fix $\\beta$ = 0.5", "#1f9e6e", "-")]
fig, ax = plt.subplots(4, 2, figsize=(12, 13), sharex=True)
for j, at in enumerate((1 / 3, 1.0)):
    X, Ra, Va, Ta = analytic(at, Ti["dyablo"])
    for blk, runs in enumerate((A, B)):
        aT, aR = ax[2 * blk, j], ax[2 * blk + 1, j]
        aT.plot(X, Ta, color="orange", lw=5, alpha=0.5, label="analytic (unshocked gas)"); aR.plot(X, Ra, color="orange", lw=5, alpha=0.5)
        for name, lab, c, ls in runs:
            d = load(name, at)
            if d is None: print("missing", name, at); continue
            aT.plot(d["x"], np.maximum(d["T"], 1e-3), color=c, ls=ls, lw=1.6, label=lab); aR.plot(d["x"], d["rho"], color=c, ls=ls, lw=1.6)
            print(f"z={1/at-1:.0f} {name:14s} T_max {d['T'].max():.2e}  rho_max {d['rho'].max():.1f}  T(x<0.2) median {np.median(d['T'][d['x'] < 0.2]):.2e}  T<0 cells {(d['T'] < 0).sum()}")
        aT.set(yscale="log", ylim=(1e-3, 3e8), ylabel="T/$\\mu$ [K]"); aR.set(yscale="log", ylim=(0.2, 120), ylabel="$\\rho/\\bar\\rho$")
        aT.set_title(f"z = {1/at-1:.0f}: " + ("hydro scheme (no fix)" if blk == 0 else "pressure fix"), fontsize=10)
        for a_ in (aT, aR): a_.grid(alpha=0.3)
        if j == 0: aT.legend(fontsize=7.5, loc="upper left")
for a_ in ax[-1]: a_.set_xlabel("x / L$_{box}$")
fig.suptitle("EdS Zel'dovich pancake (Tep et al. App. B setup: 64 Mpc/h, z$_c$ = 1, z$_i$ = 50, 64$^3$ + 2 levels); negative T clipped at 1e-3 K", fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.98)); fig.savefig(sys.argv[1], dpi=110)
