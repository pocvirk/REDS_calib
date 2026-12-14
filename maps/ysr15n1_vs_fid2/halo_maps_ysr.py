"""Halo maps fid2 vs fid2_ysr15n1 (young-star refinement), scanning halo mass and redshift (2026-12-14, PO).
Built on halo_porosity_maps.py (raytrace.paint at the finest local cell size around each halo).

  select                      : pick the halos in the fid2 catalogues -> halos.json
                                (per z and log Mh bin: the halo with the highest intrinsic photon rate = most actively
                                star-forming, where ysr acts)
  compute <run> <z> <out.npy> : maps of those halos in <run> at the snapshot of redshift z (halo matched by position:
                                own FoF centre if within 0.5 R200, else fid2's)
  plot                        : one png per (z, halo): rows fid2 / ysr15n1; columns N_H + stars, mass-weighted T,
                                mass-weighted x_HI, finest AMR level along the line of sight; + maps_ysr.pdf
Maps are 4 R200 wide (cube half-width 2 R200), projected through the slab |z| < R200 (z = third box axis)."""
import os, sys, json, glob
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, BoundaryNorm, ListedColormap
B = "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026"
sys.path.insert(0, f"{B}/analysis/dyablo_tools/dashboard_dyablo_reio")
R = f"{B}/runs/reio_v2"
F = f"{R}/h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid2"
Y = f"{R}/h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid2_ysr15n1"
RUNS = {"fid2": (F, "fid2 mech t10"), "ysr": (Y, "fid2+ysr15n1 mech t10")}
ITERS = {"9.00": {"fid2": 11342, "ysr": 18570}, "7.33": {"fid2": 18944, "ysr": 25673},
         "5.90": {"fid2": 29373, "ysr": 35987}, "5.00": {"fid2": 38124, "ysr": 43647}}
BINS = [7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 11.0]
T_YOUNG = 15.0          # Myr, = refine_young_stars_age
KB = 1.380649e-23
HERE = os.path.dirname(os.path.abspath(__file__))


def cat(run, it):
    return np.loadtxt(f"{run}/dashboard/halos_iter{it:07d}.txt")


def select():
    out = {}
    for z, its in ITERS.items():
        out[z] = []
        for lo, hi in zip(BINS[:-1], BINS[1:]):
            for k in RUNS:
                c = cat(RUNS[k][0], its[k]); lm = np.log10(c[:, 4])
                s = np.where((lm >= lo) & (lm < hi) & (c[:, 9] > 0))[0]
                if len(s) == 0:
                    continue
                j = s[np.argmax(c[s, 9])]
                out[z].append(dict(bin=f"{lo:g}-{hi:g}", pick=k, c=c[j, 1:4].tolist(), r200=c[j, 5], mh=c[j, 4]))
        print(z, [(h["bin"], h["pick"], f"{h['mh']:.2e}") for h in out[z]])
    json.dump(out, open(f"{HERE}/halos.json", "w"), indent=1)


def compute(key, z, out):
    from scipy.spatial import cKDTree
    import h5py
    from dashboard_reio_dyablo import galaxies
    from dashboard_reio_dyablo.run import DyabloRun, MPC, MP
    rundir, label = RUNS[key]; it = ITERS[z][key]
    run = DyabloRun(rundir)
    snap = {i: (g, p) for i, g, p in run.snapshots()}; gf, pf = snap[it]
    a = run.snapshot_aexp(gf); L = run.lbox_mpc
    C = cat(rundir, it)
    with h5py.File(gf) as h:
        rho, rhii, e = h["rho"][()], h["rho_HII"][()], h["e_tot"][()]
        ek = 0.5 * (h["rho_vx"][()]**2 + h["rho_vy"][()]**2 + h["rho_vz"][()]**2) / rho
        lev = h["level"][()]
    dx = L / (run.bx * 2.0**lev)
    nh = rho / MP / a**3 * 1e-6
    xh = np.clip(rhii / rho, 0, 1)
    mu = 1 / (0.76 * (1 + xh) + 0.06)
    T = (2 / 3) * (e - ek) / rho * (MPC / 3.15576e13)**2 / a**2 * MP / KB * mu
    del e, ek, rhii
    cc = run.cell_centers(gf)
    tree = cKDTree(cc, boxsize=L * (1 + 1e-12))
    spos, smass, sm_init, sage = galaxies.star_arrays(run, pf, a)
    from dashboard_reio_dyablo import raytrace
    tocm = a * MPC * 100
    res = dict(label=label, a=a, z=1 / a - 1, it=it, lmax=int(lev.max()), halos=[])
    for hsel in json.load(open(f"{HERE}/halos.json"))[z]:
        c0 = np.array(hsel["c"]); r0 = hsel["r200"]
        d = np.sqrt(np.sum(((C[:, 1:4] - c0 + 0.5 * L) % L - 0.5 * L)**2, axis=1)); j = int(np.argmin(d))
        own = d[j] < 0.5 * r0 and 0.5 < C[j, 4] / hsel["mh"] < 2
        h = C[j] if own else None
        c, r200 = (h[1:4], h[5]) if own else (c0, r0)
        half = 2 * r200
        idx = np.array(tree.query_ball_point(c, np.sqrt(3) * half + dx.max()), dtype=int)
        rel = (cc[idx] - c + 0.5 * L) % L - 0.5 * L
        G = {}
        for name, v in (("nh", nh), ("nhi", nh * (1 - xh)), ("nhT", nh * T), ("lev", lev.astype(float))):
            G[name], dv, lo = raytrace.paint(rel, dx[idx], v[idx], half)
        n = G["nh"].shape[0]; zc = lo + (np.arange(n) + 0.5) * dv; sl = np.abs(zc) < r200; dl = dv * tocm
        NH = G["nh"][:, :, sl].sum(-1) * dl
        NHI = G["nhi"][:, :, sl].sum(-1) * dl
        Tm = G["nhT"][:, :, sl].sum(-1) / np.maximum(G["nh"][:, :, sl].sum(-1), 1e-300)
        LV = G["lev"][:, :, sl].max(-1)
        rs = (spos - c + 0.5 * L) % L - 0.5 * L
        inbox = np.all(np.abs(rs[:, :2]) < half, axis=1) & (np.abs(rs[:, 2]) < r200)
        rr = np.sqrt(np.sum(rs**2, axis=1))
        res["halos"].append(dict(bin=hsel["bin"], pick=hsel["pick"], own=bool(own), c=c, r200=r200, ext=half * 1e3, dv=dv * 1e3,
                                 mh=h[4] if own else np.nan, mstar=h[7] if own else np.nan,
                                 fesc_rt=h[15] if own else np.nan, ndot=h[9] if own else np.nan,
                                 NH=NH, NHI=NHI, T=Tm, LV=LV,
                                 young=rs[inbox & (sage < T_YOUNG)][:, :2] * 1e3, old=rs[inbox & (sage >= T_YOUNG)][:, :2] * 1e3,
                                 n_young_r200=int(np.sum((rr < r200) & (sage < T_YOUNG)))))
        print(f"{label} z={z} bin {hsel['bin']}: own={own} Mh {res['halos'][-1]['mh']:.2e} R200 {r200 * 1e3:.1f} ckpc "
              f"voxel {dv * 1e3:.2f} ckpc n {n}, young<R200 {res['halos'][-1]['n_young_r200']}", flush=True)
    np.save(out, res, allow_pickle=True)


def plot():
    from matplotlib.backends.backend_pdf import PdfPages
    lcm = ListedColormap(["#d9d9d9", "#9ecae1", "#6baed6", "#3182bd", "#08519c", "#e6550d"])
    lnorm = BoundaryNorm(np.arange(4.5, 11.5, 1), lcm.N)
    pngs = []
    for z in ITERS:
        D = {k: np.load(f"{HERE}/maps_{k}_z{z}.npy", allow_pickle=True).item() for k in RUNS}
        for k_h in range(len(D["fid2"]["halos"])):
            fig, axs = plt.subplots(2, 4, figsize=(18, 8.2), constrained_layout=True)
            for i, k in enumerate(RUNS):
                r = D[k]; h = r["halos"][k_h]; e = h["ext"]; ext = [-e, e, -e, e]
                xhi = h["NHI"] / np.maximum(h["NH"], 1e-300)
                panels = [(h["NH"], LogNorm(1e19, 1e23), "viridis", "N$_H$ [cm$^{-2}$] + stars"),
                          (h["T"], LogNorm(1e2, 1e7), "inferno", "mass-weighted T [K]"),
                          (np.clip(xhi, 1e-6, 1), LogNorm(1e-6, 1), "magma_r", "mass-weighted x$_{HI}$"),
                          (h["LV"], lnorm, lcm, "finest AMR level along the line of sight")]
                for j, (img, nrm, cm, tl) in enumerate(panels):
                    ax = axs[i, j]
                    im = ax.imshow(img.T, origin="lower", extent=ext, norm=nrm, cmap=cm, interpolation="nearest")
                    ax.add_patch(plt.Circle((0, 0), h["r200"] * 1e3, fill=False, color="w" if j < 3 else "k", lw=0.8, ls="--"))
                    if j == 0 and len(h["old"]):
                        ax.plot(h["old"][:, 0], h["old"][:, 1], ".", ms=1.0, color="w", alpha=0.35)
                    if len(h["young"]):
                        ax.plot(h["young"][:, 0], h["young"][:, 1], "o", ms=2.5 if j == 0 else 1.6, mfc="cyan", mec="k",
                                mew=0.3 if j == 0 else 0.15, alpha=1 if j == 0 else 0.8)
                    ax.set_xlim(-e, e); ax.set_ylim(-e, e)
                    ax.set_title(tl if i == 0 else "", fontsize=9); ax.tick_params(labelsize=7)
                    if j == 0:
                        ax.set_ylabel(f"{r['label']}\nckpc", fontsize=9)
                    if i == 1:
                        ax.set_xlabel("ckpc", fontsize=8)
                    cb = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.02); cb.ax.tick_params(labelsize=7)
                    if j == 3:
                        cb.set_ticks(range(5, 11))
                axs[i, 0].text(0.02, 0.98, f"M$_h$ {h['mh']:.2e}  M$_*$ {h['mstar']:.2e}\nf$_{{esc}}$(RT) {h['fesc_rt']:.3f}"
                               f"  N(<15 Myr, <R$_{{200}}$) {h['n_young_r200']}\nvoxel {h['dv']:.2f} ckpc" + ("" if h["own"] else "\n(no matched FoF halo: centre of the picking run)"),
                               transform=axs[i, 0].transAxes, va="top", fontsize=8, color="w")
            h0 = D["fid2"]["halos"][k_h]
            pk = "fid2" if h0["pick"] == "fid2" else "ysr15n1"
            fig.suptitle(f"z = {z}, log M$_h$ bin {h0['bin']}: most actively star-forming {pk} halo of the bin, same halo in both runs; "
                         f"4 R$_{{200}}$ wide, projected through |z| < R$_{{200}}$ (dashed: R$_{{200}}$); stars: cyan < 15 Myr, "
                         f"white older (first panel); level 10 cell = {D['fid2']['halos'][k_h].get('dx10', 1.46):.2f} ckpc", fontsize=10)
            fig.text(0.01, 0.002, "young-star refinement (15 Myr, +neighbours) vs fid2, box B 4 cMpc/h", fontsize=8, color="0.3")
            p = f"{HERE}/map_z{z}_bin{h0['bin']}_pick{h0['pick']}.png"; fig.savefig(p, dpi=90); plt.close(fig); pngs.append(p)
            print("wrote", p)
    with PdfPages(f"{HERE}/maps_ysr.pdf") as pdf:
        for p in pngs:
            im = plt.imread(p); hgt, w = im.shape[:2]; W = 12.0
            f = plt.figure(figsize=(W, W * hgt / w)); x = f.add_axes([0, 0, 1, 1]); x.imshow(im, interpolation="lanczos"); x.axis("off")
            pdf.savefig(f, dpi=max(150, int(w / W))); plt.close(f)
    print("wrote", f"{HERE}/maps_ysr.pdf")


if __name__ == "__main__":
    {"select": lambda: select(), "compute": lambda: compute(*sys.argv[2:5]), "plot": lambda: plot()}[sys.argv[1]]()
