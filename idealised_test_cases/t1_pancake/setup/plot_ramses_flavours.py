"""2026-11-30 (PO): the RAMSES flavours of the EdS pancake scan (eds_scan_v2_*) on separate panels, T/mu vs x at z = 2 and z = 0,
with the analytic unshocked solution. Negative T drawn as |T| (dashed). usage: plot_ramses_flavours.py out.png"""
import sys
src = open("/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/pancake_eds/plot_eds_scan_v2.py").read()
exec(src.split("Ti = {}")[0].replace('H = os.path.dirname(os.path.abspath(__file__))', 'H = "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/pancake_eds"'))
Ti = 1.356e-2 / ai**2
F = [("e_ra_o1", "1st order, no fix", "0.3"), ("e_ra_o1_pf", "1st order, pressure_fix $\\beta$ = 0.5", "C1"),
     ("e_ra_o2", "MUSCL-Hancock, no fix", "k"), ("e_ra_o2_pf0_v0", "MUSCL-Hancock, pressure_fix $\\beta$ = 0 (our 3D twins)", "C2"),
     ("e_ra_o2_pf", "MUSCL-Hancock, pressure_fix $\\beta$ = 0.5", "C3")]
fig, ax = plt.subplots(len(F), 2, figsize=(13, 2.7 * len(F)), sharex=True, sharey=True)
for j, at in enumerate((1 / 3, 1.0)):
    for i, (n, lab, c) in enumerate(F):
        a_ = ax[i, j]; d = load(n, at)
        if d is None: a_.text(0.5, 0.5, "missing", transform=a_.transAxes); continue
        X, R, V, Ta = analytic(d["a"], Ti)
        a_.plot(X, Ta, color="orange", lw=5, alpha=0.5, label="analytic (unshocked gas)")
        a_.plot(d["x"], np.where(d["T"] > 0, d["T"], np.nan), color=c, marker="o", ms=3, lw=1.2, label="T")
        if (d["T"] < 0).any():
            a_.plot(d["x"], np.where(d["T"] < 0, -d["T"], np.nan), color=c, marker="o", ms=3, mfc="none", lw=1, ls="--", label="|T| where T < 0")
        a_.set(yscale="log", ylim=(1e-3, 3e8)); a_.grid(alpha=0.3)
        a_.set_title(f"RAMSES {lab}, a = {d['a']:.3f} (z = {1/d['a']-1:.2f})", fontsize=9)
        a_.legend(fontsize=7, loc="upper left")
        if j == 0: a_.set_ylabel("T/$\\mu$ [K]")
for a_ in ax[-1]: a_.set_xlabel("x / L$_{box}$")
fig.suptitle("EdS pancake (Tep et al. App. B, caustic at z = 1): RAMSES flavours separately. Left z = 2 (before the caustic), right z = 0", fontsize=11)
fig.tight_layout(rect=(0, 0, 1, 0.98)); fig.savefig(sys.argv[1], dpi=90); print("wrote", sys.argv[1])
