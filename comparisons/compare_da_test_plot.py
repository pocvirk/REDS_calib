# 2026-11-30 (PO): da = 1.01 test. Star-particle count (mass_star = 1e4 Msun, so ~ M*) and mean x_HII vs a, from averages.txt.
# Left: 4 cMpc/h box (fiducial 0.01c no reion_accel / raccel da 1.05 / raccel da 1.01). Right: box C (8 cMpc/h) 0.01c / 0.1c da 1.05 (killed) / 0.1c da 1.01.
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
M='h2_eps0.03n0.5c0.1_mech_snx2_ssp300'; B='boxC_'+M
sets=[('4 cMpc/h box (mech FB 2x SN, t_SNII 10 Myr, M_max 300)',
       [(M,'fiducial: 0.01c, f 0.25, no reion_accel, da 1.05'),(M+'_raccel','0.01c, reion_accel, da 1.05'),(M+'_raccel_da1.01','0.01c, reion_accel, da 1.01')]),
      ('box C 8 cMpc/h (mech FB 2x SN, t_SNII 10 Myr, M_max 300)',
       [(B,'0.01c, f 0.25, no reion_accel, da 1.05'),(B+'_crad0.1/da1.05_killed_20261129','0.1c, f 1, reion_accel, da 1.05 (killed)'),(B+'_crad0.1','0.1c, f 1, reion_accel, da 1.01')])]
col=['#2a6fdb','#e0702a','#1f9e6e']
def load(d):
    a=np.loadtxt(d+'/averages.txt'); a=a[np.argsort(a[:,0])]; return a[:,0],a[:,8],a[:,3]
fig,ax=plt.subplots(3,2,figsize=(11,10),sharex='col',gridspec_kw=dict(height_ratios=[2,1.2,1.5]))
for j,(ttl,runs) in enumerate(sets):
    D=[load(d) for d,_ in runs]; amax=min(D[k][0].max() for k in (0,2) )
    for k,((d,l),(a,n,x)) in enumerate(zip(runs,D)):
        m=n>0; ax[0,j].semilogy(a[m],n[m],color=col[k],lw=2,label=l)
        ax[2,j].semilogy(a,x,color=col[k],lw=2)
        if k: g=(a>0.05)&(a<=D[0][0].max())&(n>0); ax[1,j].plot(a[g],n[g]/np.interp(a[g],D[0][0],D[0][1]),color=col[k],lw=2)
        print(ttl[:6],l,'first star a=%.5f'%a[np.argmax(n>0)],'last a=%.4f N=%d'%(a[-1],n[-1]))
    ax[1,j].axhline(1,color='0.5',lw=1); ax[1,j].set_ylim(0.5,1.3); ax[0,j].set_title(ttl,fontsize=10)
    ax[0,j].set_ylabel('N star particles (~ M*/1e4 Msun)'); ax[1,j].set_ylabel('N / N(%s)'%('fiducial' if j==0 else 'box C 0.01c'))
    ax[2,j].set_ylabel('mean x_HII (volume)'); ax[2,j].set_xlabel('a')
    ax[0,j].legend(fontsize=8,loc='upper left'); ax[0,j].set_xlim(0.045,max(D[0][0].max(),D[2][0].max())*1.01 if j==0 else D[2][0].max()*1.03)
    for r in range(3): ax[r,j].grid(alpha=0.3)
fig.suptitle('da = 1.01 restores the fiducial SF history when reion_accel / f = 1 lift the early RT time-step limit',fontsize=11)
fig.tight_layout(); fig.savefig(sys.argv[1],dpi=130)
