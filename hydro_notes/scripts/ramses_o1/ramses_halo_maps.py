"""2026-11-30 (PO hydro note): RAMSES-RT fiducial (fidmech_c0.01, MUSCL-Hancock slope_type 1) vs its first-order twin
(fidmech_c0.01_o1, slope_type 0): N_H, N_HI and mass-weighted T through the slab |z| < R200 of the same massive halos
(centres and R200 from the slope-1 run's FoF catalogue), painted at the finest level. f_esc per halo from each run's dashboard.
usage (compute node): python -I ramses_halo_maps.py AEXP NHALO out_prefix"""
import sys, glob, os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
sys.path.insert(0, "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/dyablo_tools/dashboard_dyablo_reio")
from dashboard_reio_dyablo import ramses_reader as rr
R = "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/ramses_box"
RUNS = [("fidmech_c0.01", "RAMSES MUSCL-Hancock (slope_type 1)"), ("fidmech_c0.01_o1", "RAMSES 1st order (slope_type 0)")]
AT, NH, OUT = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
L, LMAX, MP, KB, XH = 5.9603633880615234, 12, 1.67262192e-24, 1.380649e-16, 0.76

def output_at(run, at):
    best = None
    for d in sorted(glob.glob(f"{R}/{run}/output_*")):
        f = glob.glob(f"{d}/info_[0-9]*.txt")
        if not f: continue
        a = float([l for l in open(f[0]) if l.startswith("aexp")][0].split("=")[1])
        if best is None or abs(a - at) < abs(best[0] - at): best = (a, d)
    return best

def catalogue(run, d):
    n = int(d.split("_")[-1]); f = f"{R}/{run}/dashboard/halos_iter{n:07d}.txt"
    return np.loadtxt(f) if os.path.exists(f) else None

a_ref, d_ref = output_at(RUNS[0][0], AT)
ref = catalogue(RUNS[0][0], d_ref); top = ref[np.argsort(-ref[:, 4])[:NH]]
res = {}
for run, lab in RUNS:
    a, d = output_at(run, AT); print(run, d, f"a = {a:.4f}", flush=True)
    inf = {l.split("=")[0].strip(): float(l.split("=")[1]) for l in open(glob.glob(f"{d}/info_[0-9]*.txt")[0]) if "=" in l and l.split("=")[0].strip() in ("unit_l", "unit_d", "unit_t")}
    c = rr.read_cells(d, rt=False)
    rho = c["density"] * inf["unit_d"]; nh = XH * rho / MP; x = np.clip(c["scalar_00"], 0, 1)
    mu = 1 / (XH * (1 + x) + 0.06)
    T = c["pressure"] / c["density"] * (inf["unit_l"] / inf["unit_t"])**2 * MP / KB * mu
    pos = np.stack([c["x"], c["y"], c["z"]], 1); lev = c["level"].astype(int); dxc = 0.5**lev   # box units
    cat = catalogue(run, d); res[run] = dict(a=a, lab=lab, halos=[])
    for h in top:
        # snap the map grid to the finest AMR grid so cell edges fall on pixel edges (v1 left 1-px gaps/overlaps)
        pix = 0.5**LMAX; cen = np.round(h[1:4] / L / pix) * pix; r200 = h[5] / L; npx = 2 * int(np.ceil(2 * r200 / pix)); half = npx / 2 * pix
        rel = (pos - cen + 0.5) % 1 - 0.5
        sel = np.all(np.abs(rel[:, :2]) < half + dxc[:, None], 1) & (np.abs(rel[:, 2]) < r200)
        NHm = np.zeros((npx, npx)); NHI = np.zeros_like(NHm); MT = np.zeros_like(NHm); M = np.zeros_like(NHm)
        for l in np.unique(lev[sel]):
            s = sel & (lev == l); dx = 0.5**l
            # each cell deposits column n dl over its xy footprint (cell extent, slab-clipped along z)
            dz = np.clip(np.minimum(rel[s, 2] + dx / 2, r200) - np.maximum(rel[s, 2] - dx / 2, -r200), 0, None) * inf["unit_l"]
            i0 = np.rint((rel[s, 0] - dx / 2 + half) / pix).astype(int); j0 = np.rint((rel[s, 1] - dx / 2 + half) / pix).astype(int)
            k = max(1, int(round(dx / pix)))
            for di in range(k):
                for dj in range(k):
                    ii, jj = i0 + di, j0 + dj; ok = (ii >= 0) & (ii < npx) & (jj >= 0) & (jj < npx)
                    w = dz[ok]
                    np.add.at(NHm, (ii[ok], jj[ok]), nh[s][ok] * w); np.add.at(NHI, (ii[ok], jj[ok]), nh[s][ok] * (1 - x[s][ok]) * w)
                    np.add.at(MT, (ii[ok], jj[ok]), nh[s][ok] * w * T[s][ok]); np.add.at(M, (ii[ok], jj[ok]), nh[s][ok] * w)
        fe = np.nan
        if cat is not None:
            dd = np.linalg.norm(((cat[:, 1:4] - h[1:4] + L / 2) % L) - L / 2, axis=1); j = np.argmin(dd)
            if dd[j] < 0.5 * h[5]: fe, ms = cat[j, 15], cat[j, 7]
        res[run]["halos"].append(dict(NH=NHm, NHI=NHI, T=MT / np.maximum(M, 1e-300), ext=half * L * 1e3, r200=h[5] * 1e3, mh=h[4], fesc=fe))
        print(f"  halo Mh {h[4]:.2e}: f_esc_RT {fe:.3f}", flush=True)
for k in range(NH):
    fig, ax = plt.subplots(len(RUNS), 3, figsize=(13, 4.0 * len(RUNS)))
    for i, (run, _) in enumerate(RUNS):
        h = res[run]["halos"][k]; e = h["ext"]; ext = [-e, e, -e, e]
        for j, (img, nrm, cm, tl) in enumerate(((h["NH"], LogNorm(1e19, 1e23), "viridis", "N$_H$ [cm$^{-2}$]"),
                                                (np.maximum(h["NHI"], 1e14), LogNorm(1e16, 1e23), "magma_r", "N$_{HI}$ [cm$^{-2}$]"),
                                                (h["T"], LogNorm(1e2, 1e7), "inferno", "mass-weighted T [K]"))):
            im = ax[i, j].imshow(img.T, origin="lower", extent=ext, norm=nrm, cmap=cm)
            ax[i, j].add_patch(plt.Circle((0, 0), h["r200"], fill=False, color="w", ls="--", lw=0.8))
            ax[i, j].set_title((f"{res[run]['lab']} (f_esc {h['fesc']:.3f}): " if j == 0 else "") + tl, fontsize=8)
            plt.colorbar(im, ax=ax[i, j], fraction=0.046, pad=0.02)
    fig.suptitle(f"RAMSES-RT fiducial recipe, same ICs, z = {1/AT-1:.2f}: halo of M$_h$ = {res[RUNS[0][0]]['halos'][k]['mh']:.1e} M$_\\odot$, slab |z| < R$_{{200}}$ (dashed), axes in ckpc", fontsize=10)
    fig.tight_layout(); fig.savefig(f"{OUT}_halo{k}.png", dpi=90)
print("done")
