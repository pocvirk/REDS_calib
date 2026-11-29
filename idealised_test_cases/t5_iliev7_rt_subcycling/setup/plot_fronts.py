"""Iliev Test 7 I-fronts by eye: midplane (z = 3.3 kpc) maps around the clump + zoomed axis profiles,
subcycled vs RT-limited ref, for dyablo (production hydro: f = 1, 0.25) and RAMSES-RT (rt_nsubcycle = 1000, 10).
Writes fronts_dyablo.png, fronts_ramses.png. usage: python -I plot_fronts.py
"""
import os, sys, glob, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, TwoSlopeNorm
D = os.path.dirname(os.path.abspath(__file__))
DY = os.path.join(D, "..", "rt_subcycling_iliev_prodhydro")
sys.path.insert(0, DY)
import compare as dy
src = open(os.path.join(D, "compare_ramses.py")).read().replace('if __name__ == "__main__":\n    main()', "")
R = {"__file__": os.path.join(D, "compare_ramses.py"), "__name__": "cr"}; exec(src, R)
L, NB = 6.6, 128; DX = L / NB
TIMES = [3, 10, 15, 50]
XL, YL = (3.6, 6.6), (1.8, 4.8)          # zoom on the clump (kpc)
GREY, BLUE, GREEN = "#7a7a7a", "#2a6fdb", "#1a9e5a"

def grid(x, y, z, q):
    """midplane: mean of the two cell layers around z = 3.3 (cell centres at 3.3 +- dx/2)"""
    ix, iy, iz = (np.floor(a / DX).astype(int) for a in (x, y, z))
    m = (iz == 63) | (iz == 64)
    g = np.zeros((NB, NB)); n = np.zeros((NB, NB))
    np.add.at(g, (iy[m], ix[m]), q[m]); np.add.at(n, (iy[m], ix[m]), 1)
    return g / np.maximum(n, 1)

def axis(x, y, z, q):
    on = (np.abs(y - 3.3) < DX) & (np.abs(z - 3.3) < DX)
    ix = np.floor(x[on] / DX).astype(int)
    return np.bincount(ix, q[on], NB) / np.maximum(np.bincount(ix, minlength=NB), 1)

def dy_fields(f):
    t, c, q = dy.load(f)
    x, y, z = c[:, 0], c[:, 1], c[:, 2]
    return t, {k: (grid(x, y, z, q[k]), axis(x, y, z, q[k])) for k in ("xHI", "T")}

def ra_fields(o):
    t, c = R["read"](o)
    xs = c["scalar_00"]; T = c["pressure"] / c["density"] * R["UV"]**2 * R["MH"] / R["KB"] / (1 + xs)
    return t, {k: (grid(c["x"], c["y"], c["z"], q), axis(c["x"], c["y"], c["z"], q)) for k, q in (("xHI", 1 - xs), ("T", T))}

def figure(rows, labels, title, out):
    """rows: list of (t, ref, sub1, sub2) field dicts; labels: (ref, sub1, sub2)"""
    nr = len(rows)
    fig, ax = plt.subplots(nr, 7, figsize=(28, 4.0 * nr), constrained_layout=True)
    ext = [0, L, 0, L]; xc = (np.arange(NB) + 0.5) * DX
    for i, (t, ref, s1, s2) in enumerate(rows):
        for j, (fd, lab) in enumerate(((ref, labels[0]), (s1, labels[1]), (s2, labels[2]))):
            a = ax[i, j]
            im = a.imshow(np.clip(fd["xHI"][0], 1e-6, 1), origin="lower", extent=ext, cmap="Blues", norm=LogNorm(1e-6, 1))
            a.contour(xc, xc, ref["xHI"][0], [0.5], colors="#d62728", linewidths=1.2)
            if j > 0: a.contour(xc, xc, fd["xHI"][0], [0.5], colors="k", linewidths=1.0, linestyles="--")
            a.set(xlim=XL, ylim=YL, title=f"{lab}  t = {t} Myr", xlabel="x [kpc]", ylabel="y [kpc]")
        fig.colorbar(im, ax=ax[i, 2], label="neutral fraction xHI (midplane)")
        a = ax[i, 3]
        r = np.log10(np.clip(s1["xHI"][0], 1e-8, 1) / np.clip(ref["xHI"][0], 1e-8, 1))
        im2 = a.imshow(r, origin="lower", extent=ext, cmap="RdBu_r", norm=TwoSlopeNorm(0, -0.3, 0.3))
        a.contour(xc, xc, ref["xHI"][0], [0.5], colors="k", linewidths=0.8)
        a.set(xlim=XL, ylim=YL, title=f"log10 xHI({labels[1]} / ref)", xlabel="x [kpc]", ylabel="y [kpc]")
        fig.colorbar(im2, ax=a, label="dex (clipped at +-0.3)")
        for k, a, lab in (("xHI", ax[i, 4], "xHI on the clump axis"), ("T", ax[i, 5], "T [K] on the clump axis")):
            for fd, l_, col, lw, ls in ((ref, labels[0], GREY, 2.5, "-"), (s1, labels[1], BLUE, 1.3, "--"), (s2, labels[2], GREEN, 1.3, ":")):
                a.plot(xc, fd[k][1], color=col, lw=lw, ls=ls, label=l_)
            a.set(xlim=XL, yscale="log", xlabel="x along the axis [kpc]", ylabel=lab, title=f"t = {t} Myr")
            a.grid(alpha=0.25)
        ax[i, 4].set_ylim(1e-6, 2)
        a = ax[i, 6]
        for fd, l_, col, ls in ((s1, labels[1], BLUE, "--"), (s2, labels[2], GREEN, ":")):
            for k, mk in (("xHI", "o"), ("T", "s")):
                e = np.abs(fd[k][1] - ref[k][1]) / np.maximum(np.abs(ref[k][1]), 1e-30)
                a.plot(xc, np.maximum(e, 1e-7), color=col, lw=1.2, ls=ls, marker=mk, ms=2.5, label=f"{l_}: {k}")
        a.set(xlim=XL, ylim=(1e-6, 2), yscale="log", xlabel="x along the axis [kpc]", ylabel="|q - q_ref| / q_ref on the axis", title=f"relative error, t = {t} Myr")
        a.grid(alpha=0.25)
    ax[0, 4].legend(frameon=False, loc="lower right", fontsize=9)
    ax[0, 6].legend(frameon=False, loc="upper left", fontsize=8, ncol=2)
    fig.suptitle(title + "   (red: ref I-front xHI = 0.5; black dashed: subcycled run's front)", fontsize=13)
    fig.savefig(out, dpi=90)
    print("wrote", out)

# dyablo
os.chdir(DY)
rows = []
for t in TIMES:
    tr, ref = dy_fields(dy.ref_at("iliev7_ref", t))
    _, a = dy_fields(dy.snapshots(f"iliev7_f1_t{t}")[-1]); _, b = dy_fields(dy.snapshots(f"iliev7_f0.25_t{t}")[-1])
    rows.append((t, ref, a, b))
figure(rows, ("ref (no subcycling)", "f = 1", "f = 0.25"),
       "dyablo Iliev Test 7, production hydro (HydroUpdate_RK2_ion), 128³, c = 0.01c", os.path.join(D, "fronts_dyablo.png"))
# RAMSES
os.chdir(D)
def otimes(run):
    out = []
    for o in sorted(glob.glob(f"{D}/{run}/output_*")):
        n = o.split("_")[-1]; out.append((float(re.search(r"time\s*=\s*(\S+)", open(f"{o}/info_{n}.txt").read()).group(1)), o))
    return out
reft = otimes("ns1b"); rows = []
for t in TIMES:
    ts, o = min([q for q in otimes("ns1000") if q[0] > 0], key=lambda q: abs(q[0] - t))
    _, orf = min(reft, key=lambda q: abs(q[0] - ts))
    _, o10 = min([q for q in otimes("ns10") if q[0] > 0], key=lambda q: abs(q[0] - t))
    _, ref = ra_fields(orf); _, a = ra_fields(o); _, b = ra_fields(o10)
    rows.append((t, ref, a, b))
figure(rows, ("ref (rt_nsubcycle 1)", "rt_nsubcycle 1000", "rt_nsubcycle 10"),
       "RAMSES-RT Iliev Test 7, 128³, c = 0.01c (ref time-matched to the 1000 run)", os.path.join(D, "fronts_ramses.png"))
