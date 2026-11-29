"""RAMSES-RT Iliev Test 7 (iliev7_base.nml): rt_nsubcycle = 10/100/1000 vs the RT-limited ref (rt_nsubcycle = 1),
same metrics as runs/rt_subcycling_iliev/compare.py (dyablo): profiles along the clump axis (2x2 cells around y=z=3.3),
max |dxHI|, |dlogT|, |dlog n|, |dv_x| and the I-front (first x > 4 kpc with xHI > 0.5) at 1/3/10/15/50 Myr.
Local reader with boundary support (dyablo_tools ramses_reader asserts nboundary == 0). Usage: python -I compare_ramses.py
"""
import os, re, glob
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = os.path.dirname(os.path.abspath(__file__))
UL, UT, MH, KB = 3.09e21, 3.1556926e13, 1.66e-24, 1.380649e-16
UV = UL / UT
RUNS = [("ns1", "ref (rt_nsubcycle = 1)", "#7a7a7a"), ("ns10", "rt_nsubcycle = 10", "#1a9e5a"),
        ("ns100", "rt_nsubcycle = 100", "#e07b00"), ("ns1000", "rt_nsubcycle = 1000", "#2a6fdb")]
TIMES = [1, 3, 10, 15, 50]

def recs(path):
    b = np.fromfile(path, dtype=np.uint8); out, i = [], 0
    while i < len(b):
        L = int(b[i:i+4].view(np.int32)[0]); out.append(b[i+4:i+4+L]); i += L + 8
    return out

def desc(path):
    return [l.split(",")[1].strip() for l in open(path) if not l.startswith("#")]

def read(outdir):
    n = int(outdir.rstrip("/").split("_")[-1])
    hv = desc(f"{outdir}/hydro_file_descriptor.txt")
    info = open(f"{outdir}/info_{n:05d}.txt").read()
    t = float(re.search(r"time\s*=\s*(\S+)", info).group(1))
    ncpu = len(glob.glob(f"{outdir}/amr_{n:05d}.out*"))
    cells = {v: [] for v in ["x", "y", "z"] + hv}
    for k in range(1, ncpu + 1):
        amr = recs(f"{outdir}/amr_{n:05d}.out{k:05d}"); hyd = recs(f"{outdir}/hydro_{n:05d}.out{k:05d}")
        nc_, lmax, nb = int(amr[0].view(np.int32)[0]), int(amr[3].view(np.int32)[0]), int(amr[5].view(np.int32)[0])
        nx = amr[2].view(np.int32); xb = nx // 2
        numbl = amr[21].view(np.int32).reshape(lmax, nc_).T
        numbb = amr[25].view(np.int32).reshape(lmax, nb).T if nb > 0 else np.zeros((0, lmax), int)
        ir = 29 + (3 if nb > 0 else 0); ih = 6
        off = np.array([[(i & 1), (i >> 1) & 1, (i >> 2) & 1] for i in range(8)], float) - 0.5
        for il in range(lmax):
            dx = 0.5**(il + 1)
            for j in range(nc_ + nb):
                nc = int(numbl[j, il] if j < nc_ else numbb[j - nc_, il]); ih += 2
                if nc == 0: continue
                xg = np.stack([amr[ir + 3 + q].view(np.float64) for q in range(3)], 1)
                son = np.stack([amr[ir + 13 + q].view(np.int32) for q in range(8)], 1)
                ir += 37
                own = j == k - 1
                if own:
                    h = [[hyd[ih + c * len(hv) + q].view(np.float64) for q in range(len(hv))] for c in range(8)]
                ih += 8 * len(hv)
                if not own: continue
                for c in range(8):
                    leaf = (son[:, c] == 0) | (il == lmax - 1)
                    if not leaf.any(): continue
                    pos = (xg[leaf] + off[c] * dx - xb) * 6.6
                    for q, a in enumerate("xyz"): cells[a].append(pos[:, q])
                    for q, v in enumerate(hv): cells[v].append(h[c][q][leaf])
    return t, {v: np.concatenate(a) for v, a in cells.items()}

def axis_profile(outdir):
    t, c = read(outdir)
    dx = 6.6 / 128
    m = (np.abs(c["y"] - 3.3) < dx) & (np.abs(c["z"] - 3.3) < dx)
    ix = np.floor(c["x"][m] / dx).astype(int)
    xs = c.get("scalar_00", c.get("xHII"))[m]
    rho, p, vx = c["density"][m], c["pressure"][m], c["velocity_x"][m]
    T = p / rho * UV**2 * MH / KB / (1 + xs)
    cnt = np.bincount(ix, minlength=128)
    prof = {k: np.bincount(ix, q, 128) / np.maximum(cnt, 1) for k, q in (("xHI", 1 - xs), ("T", T), ("n", rho), ("v", vx * UV / 1e5))}
    xc = (np.arange(128) + 0.5) * dx
    sel = xc > 4.0
    fr = xc[sel][np.argmax(prof["xHI"][sel] > 0.5)]
    return t, xc, prof, fr

def neutral_mass(outdir):
    """neutral H mass in the box [code units: H/cm3 kpc^3] and in the clump region (r < 1.2 kpc around (5, 3.3, 3.3))"""
    t, c = read(outdir)
    m = c["density"] * (6.6 / 128)**3 * (1 - c["scalar_00"])
    r = np.sqrt((c["x"] - 5.0)**2 + (c["y"] - 3.3)**2 + (c["z"] - 3.3)**2)
    return t, m.sum(), m[r < 1.2].sum()

def integrated(REF, otimes):
    print("Integrated: neutral H mass in r < 1.2 kpc of the clump, run / ref - 1 (ref: RT-limited RAMSES)")
    reft = otimes(REF)
    for t in TIMES:
        row = []
        for run, lab, col in RUNS[1:]:
            cand = [(tt, o) for tt, o in otimes(run) if tt > 0 and abs(tt - t) < 0.6]
            if not cand: continue
            ts_, o = min(cand, key=lambda q: abs(q[0] - t)); trr, orf = min(reft, key=lambda q: abs(q[0] - ts_))
            if abs(trr - ts_) > 0.03: continue
            _, _, mr = neutral_mass(orf); _, _, ms = neutral_mass(o)
            row.append(f"{run} {ms/mr-1:+.4f}")
        print(f"   t = {t:3d} Myr: " + "   ".join(row))

def cross_code():
    """RAMSES ref (ns1) vs dyablo ref (runs/rt_subcycling_iliev/iliev7_ref) at 1/3/10/15/50 Myr, same axis metrics"""
    import sys, h5py
    DY = os.path.join(D, "..", "rt_subcycling_iliev")
    sys.path.insert(0, DY); cwd = os.getcwd(); os.chdir(DY)
    import compare as dy
    print("Cross-code: RAMSES ref (ns1) vs dyablo ref (iliev7_ref): t_R/t_d | front R d [kpc] | max|dxHI| max|dlogT| max|dlog n| max|dvx| [km/s]")
    for it, t in enumerate(TIMES):
        o = f"{D}/ns1/output_{it+2:05d}"
        if not os.path.exists(o): continue
        tr, xc, pr, fr = axis_profile(o)
        tf, c, q = dy.load(dy.ref_at("iliev7_ref", t))
        dx = 6.6 / 128
        on = (np.abs(c[:, 1] - 3.3) < dx) & (np.abs(c[:, 2] - 3.3) < dx)
        ix = np.floor(c[on, 0] / dx).astype(int); cnt = np.bincount(ix, minlength=128)
        pd = {k: np.bincount(ix, (q[k] if k != "v" else q["v"][:, 0] * dy.KPC_MYR / 1e3)[on], 128) / np.maximum(cnt, 1) for k in ("xHI", "T", "n", "v")}
        pd["n"] = pd["n"] * 1e-6          # m^-3 -> cm^-3
        sel = xc > 4.0; fd = xc[sel][np.argmax(pd["xHI"][sel] > 0.5)]
        print(f"   {t:3d} Myr ({tr:6.3f}/{tf:6.3f}) | {fr:6.3f} {fd:6.3f} | {np.abs(pr['xHI']-pd['xHI']).max():.3f} {np.abs(np.log10(pr['T']/pd['T'])).max():.3f} "
              f"{np.abs(np.log10(pr['n']/pd['n'])).max():.3f} {np.abs(pr['v']-pd['v']).max():.2f}")
    os.chdir(cwd)

def main():
    print("xHII descriptor:", [v for v in desc(glob.glob(f"{D}/ns1/output_00001/hydro_file_descriptor.txt")[0]) ])
    fig, ax = plt.subplots(2, 3, figsize=(15, 8.5))
    styles = dict(zip(TIMES, ["-", "--", "-.", ":", (0, (5, 1))]))
    print("Test 7 RAMSES  run      t[Myr]  front ref run [kpc] | max|dxHI| max|dlogT| max|dlog n| max|dvx| [km/s] (axis)")
    def otimes(run):
        out = []
        for o in sorted(glob.glob(f"{D}/{run}/output_*")):
            n = o.split("_")[-1]
            tt = float(re.search(r"time\s*=\s*(\S+)", open(f"{o}/info_{n}.txt").read()).group(1))
            out.append((tt, o))
        return out
    REF = "ns1b" if os.path.exists(f"{D}/ns1b/output_00002") else "ns1"
    reft = otimes(REF)
    print(f"reference run: {REF} (outputs at the subcycled runs' exact times)")
    for t in TIMES:
        drawn_ref = False
        for run, lab, col in RUNS[1:]:
            cand = [(tt, o) for tt, o in otimes(run) if tt > 0 and abs(tt - t) < 0.6]
            if not cand: continue
            ts_, o = min(cand, key=lambda q: abs(q[0] - t))
            trr, orf = min(reft, key=lambda q: abs(q[0] - ts_))
            if abs(trr - ts_) > 0.03: print(f"   no ref output near t = {ts_:.3f} (closest {trr:.3f})"); continue
            tr, xc, pr, fr = axis_profile(orf)
            ts, _, ps, fs = axis_profile(o)
            panels = ((ax[0, 0], "xHI", "neutral fraction", True), (ax[0, 1], "T", "T [K]", True),
                      (ax[0, 2], "n", "n [H/cm3]", True), (ax[1, 0], "v", "v_x [km/s]", False))
            if not drawn_ref:
                for a, k, l_, lg in panels:
                    a.plot(xc, pr[k], color=RUNS[0][2], lw=2, ls=styles[t]); a.set(xlabel="x along the clump axis [kpc]", ylabel=l_, yscale="log" if lg else "linear")
                drawn_ref = True
            print(f"               {run:7s} {t:4d} ({tr:6.3f}/{ts:6.3f})  {fr:6.3f} {fs:6.3f} | {np.abs(ps['xHI']-pr['xHI']).max():.3f} "
                  f"{np.abs(np.log10(ps['T']/pr['T'])).max():.3f} {np.abs(np.log10(ps['n']/pr['n'])).max():.3f} {np.abs(ps['v']-pr['v']).max():.2f}")
            for a, k, l_, lg in panels: a.plot(xc, ps[k], color=col, lw=1, ls=styles[t])
        ax[1, 1].plot([], [], color="k", ls=styles[t], label=f"{t} Myr")
    for run, lab, col in RUNS: ax[1, 2].plot([], [], color=col, lw=2, label=lab)
    ax[1, 1].legend(frameon=False, title="snapshot"); ax[1, 1].axis("off")
    ax[1, 2].legend(frameon=False, loc="center"); ax[1, 2].axis("off")
    integrated(REF, otimes)
    try:
        cross_code()
    except Exception as e:
        print("cross-code comparison failed:", repr(e))
    fig.suptitle("RAMSES-RT Iliev Test 7 (clump photo-evaporation, hydro on), 128³, c_rad = 0.01c: grey = RT-limited ref, colours = rt_nsubcycle")
    fig.tight_layout(); fig.savefig(f"{D}/iliev7_ramses.png", dpi=110)
    for run, _, _ in RUNS + [("ns1b", "", "")]:
        if not os.path.exists(f"{D}/{run}/run.log"): continue
        sub = [int(x) for x in re.findall(r"RT-step with\s+(\d+) subcycles", open(f"{D}/{run}/run.log").read())]
        st = re.findall(r"Fine step=\s*(\d+)", open(f"{D}/{run}/run.log").read())
        if sub: print(f"{run}: {st[-1] if st else '?'} hydro steps, RT subcycles/step median {int(np.median(sub))} max {max(sub)}")
        elif st: print(f"{run}: {st[-1]} steps (no subcycling)")

if __name__ == "__main__":
    main()
