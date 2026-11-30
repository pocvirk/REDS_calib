# 2026-11-30 (PO telecon slides): reionization histories along the path to the fiducial (REDS_calib/tables/averages), 4 cMpc/h, production hydro.
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
T='/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/REDS_calib/tables/averages/'
runs=[('eps0.01_rk2_ei_rr_cmp','const eps 0.01, thermal 1x SN (M* 1.1e10)','#888888','-'),
      ('h2_eps0.03_mech_snx2','const eps 0.03, mech 2x SN','#c44e52',':'),
      ('h2_epsn0.03c0.1','sqrt(n) eps, thermal 1x SN (M* 7.0e9)','#8172b3','-'),
      ('h2_eps0.03n0.5c0.1_mech_snx2','sqrt(n) eps, mech 2x SN','#e0702a',':'),
      ('h2_eps0.03_mech_snx2_ssp300','const eps 0.03, mech 2x SN, M$_{max}$ 300 (M* 1.8e9)','#c44e52','-'),
      ('h2_eps0.03n0.5c0.1_mech_snx2_ssp300','fiducial: sqrt(n) eps, mech 2x SN, M$_{max}$ 300 (M* 1.4e9)','k','-')]
Z5={'h2_eps0.03_mech_snx2':'0.30','h2_eps0.03n0.5c0.1_mech_snx2':'0.44'}   # README run index (z = 5 values)
fig,ax=plt.subplots(figsize=(8,5))
for r,l,c,ls in runs:
    d=np.loadtxt(T+r+'.txt'); ax.plot(d[:,2],d[:,3],color=c,ls=ls,lw=2.5 if r.endswith('ssp300') and 'n0.5' in r else 2,label=l+('  [%.2f]'%d[-1,3] if d[-1,2]<5.05 else '  [%s at z=5; curve to z=%.1f]'%(Z5[r],d[-1,2])))
ob=[('Davies+18',[7.09,7.54],[0.52,0.40],[[0.26,0.20],[0.26,0.23]],'o','r'),('Mason+18',[7.0],[0.41],[[0.11],[0.15]],'p','g'),
    ('Greig+17',[7.1],[0.60],[[0.21],[0.19]],'v','b'),('Hoag+19',[7.6],[0.12],[[0.05],[0.10]],'s','c')]
for n,z,x,e,m,c in ob: ax.errorbar(z,x,yerr=e,fmt=m,color=c,ms=6,capsize=2,label=n)
ax.set_xlim(4.9,12); ax.set_ylim(0,1); ax.set_xlabel('z'); ax.set_ylabel('x$_{HII}$ (volume)'); ax.invert_xaxis(); ax.grid(alpha=.3)
ax.legend(fontsize=8,loc='upper left',frameon=False,title='4 cMpc/h, production hydro, t$_{SN}$ 10 Myr; M$_{max}$ 100 unless stated; [x$_{HII}$(z=5)], M*(z=5) in halos',title_fontsize=8)
fig.tight_layout(); fig.savefig(sys.argv[1],dpi=150)
