"""[rad] rt_subcycling validation: Iliev et al. 2009 Test 5 / Test 7, subcycled RT vs RT-limited steps (ref).

Usage: analysis/pyenv/bin/python compare.py 7  (from runs/rt_subcycling_iliev_prodhydro; copy of ../rt_subcycling_iliev/compare.py, variant sub -> f1)
Writes iliev5.png, iliev7.png and prints the I-front / profile differences.
"""
import glob, re, sys
import numpy as np
import h5py
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# code units: density proton_mass/m3, length kpc, time Myr
KPC_MYR = 3.0856775814913673e19 / 3.15576e13          # m/s
T_FAC = 1.67262192e-27 * KPC_MYR**2 / 1.380649e-23    # p/n -> K
GAMMA = 1.666
REF = "#7a7a7a"
# rt_subcycling variants: run name infix, label, colour (rt_subcycling_dt_fraction = 1, 0.5, 0.25)
VARIANTS = [("f1", "f = 1", "#2a6fdb"), ("f0.5", "f = 0.5", "#e07b00"), ("f0.25", "f = 0.25", "#1a9e5a")]

def variants(test, tend):
    """variants whose final run has finished"""
    ok = []
    for v in VARIANTS:
        try:
            if any("Final" in l for l in open(f"iliev{test}_{v[0]}_t{tend}.log")): ok.append(v)
        except FileNotFoundError:
            pass
    return ok

def log_history(log):
    """time, xion_mean from the scalar_data lines of a run log"""
    t, x = [], []
    for line in open(log):
        m = re.search(r"scalar_data : .*time=(\S+) .*xion_mean=(\S+)", line)
        if m:
            t.append(float(m.group(1))); x.append(float(m.group(2)))
    return np.array(t), np.array(x)

def load(f):
    with h5py.File(f, "r") as h:
        c = h["coordinates"][:][h["connectivity"][:]].mean(axis=1)
        d = {k: h[k][:] for k in ("rho", "e_tot", "rho_vx", "rho_vy", "rho_vz", "rho_HII")}
        t = float(h["scalar_data"].attrs["time"])
    rho = d["rho"]
    v = np.stack([d["rho_vx"], d["rho_vy"], d["rho_vz"]], axis=1) / rho[:, None]
    x = d["rho_HII"] / rho
    p = (GAMMA - 1) * (d["e_tot"] - 0.5 * rho * (v**2).sum(axis=1))
    T = p / ((GAMMA - 1) * 1.5 * rho * (1 + x)) * T_FAC
    return t, c, dict(xHI=1 - x, T=T, n=rho, v=v)

def snapshots(run):
    return sorted(glob.glob(f"{run}/{run}_iter*.h5"))

def ref_at(run, t):
    """ref snapshot closest to time t (outputs are written just after each slice time)"""
    best = None
    for f in snapshots(run):
        with h5py.File(f, "r") as h:
            tf = float(h["scalar_data"].attrs["time"])
        if best is None or abs(tf - t) < abs(best[0] - t):
            best = (tf, f)
    return best[1]

def radial(c, q, centre, edges):
    r = np.linalg.norm(c - centre, axis=1)
    idx = np.digitize(r, edges) - 1
    ok = (idx >= 0) & (idx < len(edges) - 1)
    s = np.bincount(idx[ok], q[ok], len(edges) - 1)
    n = np.bincount(idx[ok], None, len(edges) - 1)
    return s / np.maximum(n, 1)

def front(prof_xHI, centres):
    """first position where the neutral fraction exceeds 0.5"""
    i = np.argmax(prof_xHI > 0.5)
    return centres[i] if prof_xHI[i] > 0.5 else np.nan

def test5(times=(10, 30, 100, 200, 500)):
    L, centre = 30.0, np.array([15.0, 15.0, 15.0])
    edges = np.linspace(0, 15, 129); rc = 0.5 * (edges[1:] + edges[:-1])
    fig, ax = plt.subplots(2, 3, figsize=(15, 8.5))
    tr, xr = log_history("iliev5_ref.log")
    R = lambda x: (3 * x * L**3 / (4 * np.pi))**(1 / 3)
    vs = variants(5, times[-1])
    hist = {v[0]: log_history(f"iliev5_{v[0]}_t{times[-1]}.log") for v in vs}
    ax[0, 0].plot(tr, R(xr), color=REF, lw=2, label="ref (RT-limited steps)")
    for v, lab, col in vs:
        ax[0, 0].plot(hist[v][0], R(hist[v][1]), color=col, lw=1.5, ls="--", label=f"rt_subcycling {lab}")
    ax[0, 0].set(xlabel="t [Myr]", ylabel="R_I = (3 V_ion / 4π)^1/3 [kpc]", title="Test 5: I-front radius")
    ax[0, 0].legend(frameon=False)
    print("Test 5  variant t[Myr]   R_ref   R_sub  dR/R  | front(xHI=0.5) ref sub | max|dxHI| max|dlogT| max|dlog n| (r<1.2 front_ref)")
    styles = dict(zip(times, ["-", "--", "-.", ":", (0, (5, 1))]))
    for t in times:
        tf, c, q = load(ref_at("iliev5_ref", t))
        pr = {k: radial(c, q[k], centre, edges) for k in ("xHI", "T", "n")}
        Rr, fr = np.interp(tf, tr, R(xr)), front(pr["xHI"], rc)
        inside = rc < 1.2 * fr
        panels = ((ax[0, 1], "xHI", "neutral fraction"), (ax[0, 2], "T", "T [K]"), (ax[1, 0], "n", "n [m^-3]"))
        for a, k, lab in panels:
            a.plot(rc, pr[k], color=REF, lw=2, ls=styles[t])
            a.set(xlabel="r [kpc]", ylabel=lab, yscale="log")
        for v, vlab, col in vs:
            sf, cs, qs = load(snapshots(f"iliev5_{v}_t{t}")[-1])
            ps = {k: radial(cs, qs[k], centre, edges) for k in ("xHI", "T", "n")}
            Rs, fs = np.interp(sf, hist[v][0], R(hist[v][1])), front(ps["xHI"], rc)
            print(f"        {vlab:8s} {t:5d} ({tf:6.1f}/{sf:6.1f})  {Rr:6.3f} {Rs:6.3f} {Rs/Rr-1:+.4f} | {fr:6.3f} {fs:6.3f} | "
                  f"{np.abs(ps['xHI']-pr['xHI'])[inside & (pr['n'] > 0)].max():.3f} {np.abs(np.log10(ps['T']/pr['T']))[inside & (pr['n'] > 0)].max():.3f} "
                  f"{np.abs(np.log10(ps['n']/pr['n']))[inside & (pr['n'] > 0)].max():.3f}")
            for a, k, lab in panels:
                a.plot(rc, ps[k], color=col, lw=1, ls=styles[t])
        ax[1, 1].plot([], [], color="k", ls=styles[t], label=f"{t} Myr")
    ax[1, 1].legend(frameon=False, title="snapshot"); ax[1, 1].axis("off")
    ax[1, 2].plot(tr, xr, color=REF, lw=2)
    for v, vlab, col in vs: ax[1, 2].plot(*hist[v], color=col, lw=1.2, ls="--")
    ax[1, 2].set(xlabel="t [Myr]", ylabel="volume ionized fraction", title="xion_mean")
    fig.suptitle("Iliev Test 5 (HII region expansion, hydro on), 128³, c_rad = 0.01c: grey = ref, colours = rt_subcycling_dt_fraction f")
    fig.tight_layout(); fig.savefig("iliev5.png", dpi=110)

def test7(times=(1, 3, 10, 15, 50)):
    L = 6.6
    fig, ax = plt.subplots(2, 3, figsize=(15, 8.5))
    tr, xr = log_history("iliev7_ref.log")
    vs = variants(7, times[-1])
    hist = {v[0]: log_history(f"iliev7_{v[0]}_t{times[-1]}.log") for v in vs}
    print("Test 7  variant t[Myr]   front along axis ref sub [kpc] | max|dxHI| max|dlogT| max|dlog n| max|dvx| [km/s] (axis)")
    styles = dict(zip(times, ["-", "--", "-.", ":", (0, (5, 1))]))
    for t in times:
        out = []
        for f in [ref_at("iliev7_ref", t)] + [snapshots(f"iliev7_{v}_t{t}")[-1] for v, _, _ in vs]:
            tf, c, q = load(f)
            dx = L / 128
            on_axis = (np.abs(c[:, 1] - 3.3) < dx) & (np.abs(c[:, 2] - 3.3) < dx)
            o = np.argsort(c[on_axis, 0]); xs_ = c[on_axis, 0][o]
            # average the 2x2 cells around the axis at each x
            xu, inv = np.unique(np.round(xs_ / dx).astype(int), return_inverse=True)
            prof = {k: np.bincount(inv, (q[k] if k != "v" else q["v"][:, 0])[on_axis][o]) / np.bincount(inv)
                    for k in ("xHI", "T", "n", "v")}
            # I-front: in the clump (x > 4.2), first x where xHI > 0.5
            xc = (xu + 0.5) * dx
            m = xc > 4.0
            out.append((tf, xc, prof, xc[m][np.argmax(prof["xHI"][m] > 0.5)]))
        (tfr, xc, pr, fr) = out[0]
        panels = ((ax[0, 0], "xHI", "neutral fraction", True), (ax[0, 1], "T", "T [K]", True),
                  (ax[0, 2], "n", "n [m^-3]", True), (ax[1, 0], "v", "v_x [km/s]", False))
        for a, k, lab, log in panels:
            f = KPC_MYR / 1e3 if k == "v" else 1
            a.plot(xc, pr[k] * f, color=REF, lw=2, ls=styles[t])
            a.set(xlabel="x along the clump axis [kpc]", ylabel=lab, yscale="log" if log else "linear")
        for (v, vlab, col), (tfs, _, ps, fs) in zip(vs, out[1:]):
            print(f"        {vlab:8s} {t:5d} ({tfr:5.2f}/{tfs:5.2f})  {fr:6.3f} {fs:6.3f} | {np.abs(ps['xHI']-pr['xHI']).max():.3f} "
                  f"{np.abs(np.log10(ps['T']/pr['T'])).max():.3f} {np.abs(np.log10(ps['n']/pr['n'])).max():.3f} "
                  f"{np.abs(ps['v']-pr['v']).max()*KPC_MYR/1e3:.2f}")
            for a, k, lab, log in panels:
                f = KPC_MYR / 1e3 if k == "v" else 1
                a.plot(xc, ps[k] * f, color=col, lw=1, ls=styles[t])
        ax[1, 1].plot([], [], color="k", ls=styles[t], label=f"{t} Myr")
    ax[1, 1].legend(frameon=False, title="snapshot"); ax[1, 1].axis("off")
    ax[1, 2].plot(tr, xr, color=REF, lw=2, label="ref")
    for v, vlab, col in vs: ax[1, 2].plot(*hist[v], color=col, lw=1.2, ls="--", label=vlab)
    ax[1, 2].legend(frameon=False)
    ax[1, 2].set(xlabel="t [Myr]", ylabel="volume ionized fraction", title="xion_mean")
    fig.suptitle("Iliev Test 7 (clump photo-evaporation, hydro on), 128³, c_rad = 0.01c: grey = ref, colours = rt_subcycling_dt_fraction f")
    fig.tight_layout(); fig.savefig("iliev7.png", dpi=110)

if __name__ == "__main__":
    which = sys.argv[1:] or ["5", "7"]
    if "7" in which: test7()
    if "5" in which: test5()
