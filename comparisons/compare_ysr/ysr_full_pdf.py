"""2026-12-14: fid2 vs fid2_ysr15n1 full comparison PDF at one redshift: compare_dashboard pages + HMF overlay (+occupation)
+ halo_maxlevel_sf side by side. usage: python -I ysr_full_pdf.py Z ITER_FID2 ITER_YSR   (compare_ysr_zZ/ must exist)"""
import sys, os, numpy as np, matplotlib; matplotlib.use("agg"); import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image
z, itf, ity = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); zg = f"{float(z):g}"; out = f"compare_ysr_z{z}"
F = "h2_eps0.03n0.5c0.1_mech_snx2_ssp300_fid2"; Y = F + "_ysr15n1"; V = (4 / 0.67064) ** 3
bins = np.arange(7.0, 10.4, 0.2); c = 0.5 * (bins[1:] + bins[:-1])
fig, ax = plt.subplots(2, 2, figsize=(12, 8), sharex=True, gridspec_kw=dict(height_ratios=[3, 1])); res = {}
for r, it, lab, col in [(F, itf, "fid2 mech t10", "k"), (Y, ity, "fid2+ysr15n1 mech t10", "C0")]:
    d = np.loadtxt(f"{r}/dashboard/halos_iter{it:07d}.txt"); lm = np.log10(d[:, 4])
    n, _ = np.histogram(lm, bins); ns, _ = np.histogram(lm[d[:, 6] > 0], bins); res[r] = (n, ns)
    ax[0, 0].errorbar(c, n / V / 0.2, yerr=np.sqrt(n) / V / 0.2, fmt="o-", color=col, ms=4, label=f"{lab} (N={len(d)})")
    ax[0, 1].plot(c, np.where(n > 0, ns / np.maximum(n, 1), np.nan), "o-", color=col, ms=4, label=lab)
(nf, nsf), (ny, nsy) = res[F], res[Y]
ax[1, 0].plot(c, np.where(nf > 0, ny / np.maximum(nf, 1), np.nan), "o-", color="C0"); ax[1, 0].set_ylim(0.6, 1.4)
ax[1, 1].plot(c, np.where(nsf > 0, nsy / np.maximum(nsf, 1), np.nan), "o-", color="C0"); ax[1, 1].set_yscale("log")
for a in ax[1]: a.axhline(1, color="k", lw=.8)
ax[0, 0].set(yscale="log", ylabel=r"$dn/d\log M_h$ [cMpc$^{-3}$]", title=f"HMF (FoF b=0.15) z={z}")
ax[0, 1].set(yscale="log", ylabel="fraction of halos hosting stars", title=f"occupation fraction z={z}")
ax[1, 0].set(xlabel=r"$\log_{10}M_h$ [M$_\odot$]", ylabel="ysr / fid2"); ax[1, 1].set(xlabel=r"$\log_{10}M_h$ [M$_\odot$]", ylabel="N(star-hosting) ysr/fid2")
for a in ax.flat: a.grid(alpha=.3)
ax[0, 0].legend(fontsize=8); ax[0, 1].legend(fontsize=8)
fig.text(0.01, 0.005, "young-star refinement (15 Myr, +neighbours), box B 4 cMpc/h", fontsize=8, color="0.3")
fig.tight_layout(); fig.savefig(f"{out}/HMF_overlay_z={z}.png", dpi=110); plt.close(fig)
import glob, re
ml = lambda r: next(f for f in glob.glob(f"{r}/dashboard/PDFs/halo_maxlevel_sf_z=*.png") if abs(float(re.search(r"z=([0-9.]+)\.png", f).group(1)) - float(z)) < 1e-3)
a = Image.open(ml(F)); b = Image.open(ml(Y))
m = Image.new("RGB", (a.width + b.width, max(a.height, b.height)), "white"); m.paste(a, (0, 0)); m.paste(b, (a.width, 0))
m.save(f"{out}/halo_maxlevel_sf_fid2_vs_ysr_z={zg}.png")
order = ["xHII", "xHI", "gamma", "tau_planck", "CSFRD", f"UVLF_z={zg}", f"smhm_fesc_z={zg}", f"Halo_SFR_M_z_z={zg}",
         f"HMF_overlay_z={z}", f"halo_maxlevel_sf_fid2_vs_ysr_z={zg}", f"flows_z={zg}"]
with PdfPages(f"{out}/dashboard_compare_full_z{z}.pdf") as pdf:
    for nm in order:
        p = f"{out}/{nm}.png"
        if not os.path.exists(p): print("missing", p); continue
        im = plt.imread(p); h, w = im.shape[:2]; W = 12.0
        f = plt.figure(figsize=(W, W * h / w)); x = f.add_axes([0, 0, 1, 1]); x.imshow(im, interpolation="lanczos"); x.axis("off")
        pdf.savefig(f, dpi=max(150, int(w / W))); plt.close(f)
print(z, "ok; star-hosting halos fid2/ysr", nsf.sum(), nsy.sum())
