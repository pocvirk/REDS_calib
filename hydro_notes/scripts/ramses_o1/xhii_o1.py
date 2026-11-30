"""2026-11-30 (PO hydro note): volume-weighted x_HII(z) of the RAMSES-RT fiducial (MUSCL-Hancock) vs its 1st-order twin."""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R = "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/ramses_box"
fig, ax = plt.subplots(figsize=(5, 3.6))
for r, lab, c in [("fidmech_c0.01", "MUSCL-Hancock (slope_type 1)", "C0"), ("fidmech_c0.01_o1", "1st order (slope_type 0)", "C3")]:
    d = np.loadtxt(f"{R}/{r}/dashboard/averages.txt"); m = d[:, 2] < 20
    ax.semilogy(d[m, 2], d[m, 3], c, lw=2, label=lab)
ax.set_xlabel("z"); ax.set_ylabel(r"$x_{\rm HII}$ (volume-weighted)"); ax.set_xlim(14, 5); ax.set_ylim(1e-3, 1.05)
ax.set_title("RAMSES-RT fiducial recipe, $c_{\\rm red}=0.01c$", fontsize=9); ax.grid(alpha=.3); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(sys.argv[1], dpi=150); print("wrote", sys.argv[1])
