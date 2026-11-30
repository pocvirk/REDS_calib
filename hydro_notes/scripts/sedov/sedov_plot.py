"""2026-11-30 (PO hydro note): Sedov-Taylor test, dyablo 1st order / Euler+slopes / SSP-RK2 (+minmod) vs the exact similarity solution.
Exact solution: Taylor (1950) form, u = Rdot f(eta), rho = rho0 psi(eta), p = rho0 Rdot^2 phi(eta), eta = r/R, R = xi0 (E t^2/rho0)^(1/5),
ODEs integrated inward from the strong-shock jump at eta = 1; xi0 from energy conservation.
usage: python -I sedov_plot.py <out.png>  (reads o1/ es/ rk2/ last outputs)"""
import glob, sys, numpy as np, h5py
from scipy.integrate import solve_ivp
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
g = 5 / 3

def rhs(eta, y):
    f, psi, phi = y
    a = f - eta
    # unknowns f', psi', phi':  a psi' + psi f' = -2 psi f/eta ;  a f' + phi'/psi = 1.5 f ;  a phi'/phi - g a psi'/psi = 3
    M = np.array([[psi, a, 0.0], [a, 0.0, 1 / psi], [0.0, -g * a / psi, a / phi]])
    b = np.array([-2 * psi * f / eta, 1.5 * f, 3.0])
    return np.linalg.solve(M, b)

y0 = [2 / (g + 1), (g + 1) / (g - 1), 2 / (g + 1)]
sol = solve_ivp(rhs, [1.0, 1e-3], y0, rtol=1e-10, atol=1e-12, dense_output=True)
eta = np.linspace(1e-3, 1, 4000); f, psi, phi = sol.sol(eta)
I = np.trapezoid(eta**2 * (0.5 * psi * f**2 + phi / (g - 1)), eta)
xi0 = (25 / (16 * np.pi * I)) ** 0.2
print(f"xi0 = {xi0:.4f} (expected 1.152 for gamma 5/3)")
rho0, t = 1.0, 0.05
with h5py.File(sorted(glob.glob("rk2/rk2_iter0000000.h5"))[0]) as h0:          # energy actually deposited by the blast IC (cells whose centre is inside r)
    _x = h0["coordinates"][()][h0["connectivity"][()]]
    E0 = float(np.sum(h0["e_tot"][()] * np.prod(_x.max(1) - _x.min(1), axis=1))) - 1e-5 / (g - 1)
print(f"E0 deposited = {E0:.4f}")
R = xi0 * (E0 * t**2 / rho0) ** 0.2; Rd = 0.4 * R / t

def load_ramses(run):
    sys.path.insert(0, "/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/analysis/dyablo_tools/dashboard_dyablo_reio")
    from dashboard_reio_dyablo import ramses_reader as rr
    d = sorted(glob.glob(f"../sedov_ramses/{run}/output_*"))[-1]
    c = rr.read_cells(d, nproc=2, rt=False)
    r = np.sqrt((c["x"] - 0.5)**2 + (c["y"] - 0.5)**2 + (c["z"] - 0.5)**2)
    rho, p = c["density"], c["pressure"]
    v = np.sqrt(c["velocity_x"]**2 + c["velocity_y"]**2 + c["velocity_z"]**2)
    vol = 0.5**(3 * c["level"])
    et = p / (g - 1) + 0.5 * rho * v**2
    return d, r, rho, v, p, et, vol

def load(run):
    if run.startswith("ra_"):
        return load_ramses(run)
    fn = sorted(glob.glob(f"{run}/{run}_iter*.h5"))[-1]
    with h5py.File(fn) as h:
        con, xyz = h["connectivity"][()], h["coordinates"][()]
        rho, mx, my, mz, et = (h[k][()] for k in ("rho", "rho_vx", "rho_vy", "rho_vz", "e_tot"))
    cc = xyz[con].mean(1); r = np.linalg.norm(cc - 0.5, axis=1)
    v = np.sqrt(mx**2 + my**2 + mz**2) / rho; p = (g - 1) * (et - 0.5 * rho * v**2)
    vol = np.prod(xyz[con].max(1) - xyz[con].min(1), axis=1)
    return fn, r, rho, v, p, et, vol

runs = [("o1", "dyablo 1st order (piecewise constant, forward Euler)", "#c44e52", "-"), ("es", "dyablo Euler + minmod slopes (2nd order in space only)", "#e0702a", "-"),
        ("rk2", "dyablo SSP-RK2 + minmod (production)", "#2a6fdb", "-"),
        ("ra_s0", "RAMSES 1st order (slope_type 0)", "#c44e52", "--"), ("ra_s1", "RAMSES MUSCL-Hancock (slope_type 1)", "#2a6fdb", "--")]
fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
ax[0].plot(eta, psi, "k-", lw=1.5, label="exact (Sedov-Taylor)"); ax[1].plot(eta, phi, "k-", lw=1.5); ax[2].plot(eta, f, "k-", lw=1.5)
for run, lab, c, ls in runs:
    try: fn, r, rho, v, p, et, vol = load(run)
    except (IndexError, OSError, KeyError) as ex: print("missing", run, ex); continue
    E_run = float(np.sum(et * vol)) - 1e-5 / (g - 1)                 # each run's own blast energy (dyablo 1.20, RAMSES 1.80)
    Rr = xi0 * (E_run * t**2 / rho0) ** 0.2; Rdr = 0.4 * Rr / t
    eb = np.linspace(0, 1.3, 105); ec = 0.5 * (eb[1:] + eb[:-1]); ix = np.digitize(r / Rr, eb) - 1; ok = (ix >= 0) & (ix < len(ec))
    def prof(q): return np.bincount(ix[ok], weights=q[ok] * vol[ok], minlength=len(ec)) / np.maximum(np.bincount(ix[ok], weights=vol[ok], minlength=len(ec)), 1e-30)
    for k, q in enumerate((rho / rho0, p / (rho0 * Rdr**2), v / Rdr)): ax[k].plot(ec, prof(q), color=c, ls=ls, lw=1.8, label=lab)
    pr = prof(rho); Rs = ec[np.argmax(pr)]
    print(f"{run:6s} {fn.split('/')[-1]}: E {E_run:.4f}, rho_max(shell avg) {pr.max():.2f} (exact 4), rho_max(cell) {rho.max():.2f}, "
          f"R(rho peak)/R_exact {Rs:.3f}, p_peak/exact {prof(p / (rho0 * Rdr**2)).max() / phi[-1]:.2f}, cells with rho > 2: {np.sum(vol[rho > 2]) / np.sum(vol[r < Rr]):.3f} of the blast volume")
for k, (yl, lims) in enumerate((("$\\rho/\\rho_0$", (0, 4.5)), ("$p/(\\rho_0 \\dot R^2)$", None), ("$|v|/\\dot R$", None))):
    ax[k].set_xlim(0, 1.25); ax[k].set_xlabel("r / R$_{exact}$ (each run's own energy)"); ax[k].set_ylabel(yl); ax[k].grid(alpha=0.3)
    if lims: ax[k].set_ylim(*lims)
ax[0].legend(fontsize=7.5, loc="upper left")
fig.suptitle(f"Sedov-Taylor blast, static 128$^3$, $\\gamma$ = 5/3, cold ambient (p = 1e-5), t = {t}: shell-averaged profiles in similarity variables (dyablo solid, RAMSES dashed)", fontsize=11)
fig.tight_layout(); fig.savefig(sys.argv[1], dpi=140)
