# 2026-11-30 (PO telecon slides): c_rad 0.1c / 0.01c ratios of M*, global f_esc (ray-traced, = Ndot_esc/Ndot_int) and escaping photon rate,
# dyablo clean pair (both reion_accel, da 1.05: REDS_calib/comparisons/compare_crad_raccel) and RAMSES-RT pair (fidmech_c0.01 / _c0.1: compare_crad_codes).
import re, glob, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
C='/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/REDS_calib/comparisons/'
def read(d,lo,hi):
    out={}
    for f in glob.glob(C+d+'/budget_z*.txt'):
        for l in open(f):
            m=re.match(r'== (\S+) z=([\d.]+) .*M\* ([\d.e+]+) Msun, Ndot_int ([\d.e+]+), Ndot_esc\(RT\) ([\d.e+]+)',l)
            if m: out.setdefault(round(float(m.group(2)),2),{})[m.group(1)]=np.array(list(map(float,m.group(3,4,5))))
    z=sorted(out); r=[]
    for zz in z:
        a,b=out[zz][lo],out[zz][hi]; r.append((b[0]/a[0],(b[2]/b[1])/(a[2]/a[1]),b[2]/a[2]))
    return np.array(z),np.array(r)
P=[('dyablo (clean pair, both reion_accel)','compare_crad_raccel','mech_snx2_t10_c0.01_reion_accel','mech_snx2_t10_c0.1_reion_accel','#2a6fdb','o'),
   ('RAMSES-RT','compare_crad_codes','RAMSES_mech_snx2_t10_c0.01','RAMSES_mech_snx2_t10_c0.1','#e0702a','s')]
fig,ax=plt.subplots(1,3,figsize=(12,3.8),sharex=True)
for lab,d,lo,hi,c,mk in P:
    z,r=read(d,lo,hi); print(lab,z,np.round(r,3).tolist())
    for j in range(3): ax[j].plot(z,r[:,j],marker=mk,color=c,lw=2,ms=7,label=lab)
for j,t in enumerate(['M* (0.1c / 0.01c)','global f_esc (0.1c / 0.01c)','escaping photons (0.1c / 0.01c)']):
    ax[j].axhline(1,color='0.5',lw=1); ax[j].set_title(t,fontsize=11); ax[j].set_xlabel('z'); ax[j].set_ylim(0.7,1.3); ax[j].grid(alpha=.3); ax[j].invert_xaxis() if j==0 else None
ax[0].legend(fontsize=9,loc='upper left',frameon=False)
fig.text(0.01,0.01,'fiducial recipe: smooth SF eps0.03 (n/n_th)^0.5 <= 0.1, mech FB 2x SN, t_SNII 10 Myr, M_max 300, 4 cMpc/h; f_esc ray-traced through R200',fontsize=8,color='0.3')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(sys.argv[1],dpi=150)
