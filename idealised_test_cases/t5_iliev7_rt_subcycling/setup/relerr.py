"""Iliev Test 7 subcycling errors as RELATIVE errors, same definitions and binning for dyablo and RAMSES.
dyablo: runs/rt_subcycling_iliev_prodhydro (production hydro), f = 1/0.5/0.25 vs RT-limited ref.
RAMSES: runs/rt_subcycling_iliev_ramses, rt_nsubcycle = 10/100/1000 vs time-matched RT-limited ref ns1b.
Along the clump axis (cells with |y-3.3|,|z-3.3| < dx, binned in x by floor(x/dx)), q = xHI, xHII, T, n:
  rel = |q_sub - q_ref| / q_ref per x bin -> max and median over the axis;
  v_x: |dv| / max|v_ref| (v changes sign);
  integrated: neutral H mass within r < 1.2 kpc of the clump centre, and in the whole box: sub/ref - 1.
usage: python -I relerr.py > relerr.log
"""
import os, sys, glob, re
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
DY = os.path.join(D, "..", "rt_subcycling_iliev_prodhydro")
sys.path.insert(0, DY)
import compare as dy                        # dyablo loader (load, ref_at, snapshots, KPC_MYR)
src = open(os.path.join(D, "compare_ramses.py")).read().replace('if __name__ == "__main__":\n    main()', "")
R = {"__file__": os.path.join(D, "compare_ramses.py"), "__name__": "cr"}; exec(src, R)
L, NB = 6.6, 128; DX = L / NB; TIMES = [1, 3, 10, 15, 50]

def stats_from_cells(x, y, z, xHI, T, n, vx):
    on = (np.abs(y - 3.3) < DX) & (np.abs(z - 3.3) < DX)
    ix = np.floor(x[on] / DX).astype(int); cnt = np.maximum(np.bincount(ix, minlength=NB), 1)
    prof = {k: np.bincount(ix, q[on], NB) / cnt for k, q in (("xHI", xHI), ("T", T), ("n", n), ("v", vx))}
    prof["xHII"] = 1 - prof["xHI"]
    r = np.sqrt((x - 5.0)**2 + (y - 3.3)**2 + (z - 3.3)**2)
    mneu = n * (1 - (1 - xHI))  # placeholder replaced below
    mneu = n * xHI
    return prof, mneu[r < 1.2].sum(), mneu.sum()

def dyablo_cells(f):
    t, c, q = dy.load(f)
    return t, stats_from_cells(c[:, 0], c[:, 1], c[:, 2], q["xHI"], q["T"], q["n"] * 1e-6, q["v"][:, 0] * dy.KPC_MYR / 1e3)

def ramses_cells(o):
    t, c = R["read"](o)
    xs = c["scalar_00"]; T = c["pressure"] / c["density"] * R["UV"]**2 * R["MH"] / R["KB"] / (1 + xs)
    return t, stats_from_cells(c["x"], c["y"], c["z"], 1 - xs, T, c["density"], c["velocity_x"] * R["UV"] / 1e5)

def rel(ps, pr):
    out = {}
    for k in ("xHI", "xHII", "T", "n"):
        e = np.abs(ps[k] - pr[k]) / np.maximum(np.abs(pr[k]), 1e-30)
        out[k] = (e.max(), np.median(e))
    e = np.abs(ps["v"] - pr["v"]) / max(np.abs(pr["v"]).max(), 1e-30)
    out["v"] = (e.max(), np.median(e))
    return out

def line(lab, t, ts, tr, s, r):
    (prs, mcs, mbs), (prr, mcr, mbr) = s, r
    e = rel(prs, prr)
    return (f"  {lab:18s} {t:3d} ({tr:6.3f}/{ts:6.3f}) | " + " ".join(f"{e[k][0]:8.2e} {e[k][1]:8.2e} |" for k in ("xHI", "xHII", "T", "n", "v"))
            + f" {mcs/mcr-1:+.2e} {mbs/mbr-1:+.2e}")

hdr = ("  run                  t  (t_ref/t_run) |   xHI max   median |  xHII max  median |    T max   median |    n max   median |"
       " v/vmax max median | M_neu clump  box (sub/ref-1)")
os.chdir(DY)
print("dyablo (production hydro HydroUpdate_RK2_ion), relative errors vs RT-limited ref"); print(hdr)
for t in TIMES:
    tr, r = dyablo_cells(dy.ref_at("iliev7_ref", t))
    for v, lab in (("f1", "f = 1"), ("f0.5", "f = 0.5"), ("f0.25", "f = 0.25")):
        ts, s = dyablo_cells(dy.snapshots(f"iliev7_{v}_t{t}")[-1]); print(line(lab, t, ts, tr, s, r))
os.chdir(D)
def otimes(run):
    out = []
    for o in sorted(glob.glob(f"{D}/{run}/output_*")):
        n = o.split("_")[-1]; out.append((float(re.search(r"time\s*=\s*(\S+)", open(f"{o}/info_{n}.txt").read()).group(1)), o))
    return out
reft = otimes("ns1b")
print("\nRAMSES-RT, relative errors vs time-matched RT-limited ref (ns1b)"); print(hdr)
for t in TIMES:
    for run, lab in (("ns1000", "rt_nsubcycle 1000"), ("ns100", "rt_nsubcycle 100"), ("ns10", "rt_nsubcycle 10")):
        ts, o = min([q for q in otimes(run) if q[0] > 0], key=lambda q: abs(q[0] - t))
        trr, orf = min(reft, key=lambda q: abs(q[0] - ts))
        _, s = ramses_cells(o); _, r = ramses_cells(orf); print(line(lab, t, ts, trr, s, r))
