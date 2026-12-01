# 2026-12-01 (telecon backup): c_rad 0.01c vs 0.1c in the 8 cMpc/h box (box C, 0.1c run stopped at z=8.54 by queue priority)
# vs the clean 4 cMpc/h pair, from the runtime averages (no dashboard needed). usage: python boxC_crad.py out.png
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
D='/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/runs/reio_v2/'
B='h2_eps0.03n0.5c0.1_mech_snx2_ssp300'
def rd(r):
    a=np.loadtxt(D+r+'/averages.txt'); a=a[np.argsort(a[:,0])]; return 1/a[:,0]-1,a[:,3],a[:,8]
pairs=[('8 cMpc/h', 'boxC_'+B, 'boxC_'+B+'_crad0.1', '-'),
       ('4 cMpc/h', B+'_raccel', B+'_crad0.1', '--')]
C1,C2='#2a6fdb','#e0702a'
fig,ax=plt.subplots(1,2,figsize=(11,4.2))
zg=np.linspace(14,5,400)
for lab,lo,hi,ls in pairs:
    z0,x0,n0=rd(lo); z1,x1,n1=rd(hi)
    ax[0].plot(z0,x0,ls,color=C1,lw=2,label=f'{lab}, 0.01c'); ax[0].plot(z1,x1,ls,color=C2,lw=2,label=f'{lab}, 0.1c')
    zz=zg[(zg<=min(z0.max(),z1.max()))&(zg>=max(z0.min(),z1.min()))&(zg<=12)]
    ix=lambda z,y: np.interp(-zz,-z,y)
    ax[1].plot(zz,ix(z1,x1)/ix(z0,x0),ls,color='#1a1a1a',lw=2,label=f'{lab}: $x_{{HII}}$')
    ax[1].plot(zz,ix(z1,n1)/ix(z0,n0),ls,color='#9a9a9a',lw=2,label=f'{lab}: stars formed')
    print(lab,'z=9 x ratio %.2f stars %.2f'%(np.interp(-9,-z1,x1)/np.interp(-9,-z0,x0),np.interp(-9,-z1,n1)/np.interp(-9,-z0,n0)))
ax[0].set(yscale='log',xlim=(14,5),ylim=(1e-3,1.05),xlabel='z',ylabel='volume-weighted $x_{HII}$'); ax[0].axvline(8.54,color='0.6',lw=1,ls=':')
ax[0].text(8.45,1.3e-3,'8 cMpc/h 0.1c\nstops here',fontsize=8,color='0.4')
ax[1].axhline(1,color='0.6',lw=1); ax[1].set(xlim=(12,5),ylim=(0.6,1.8),xlabel='z',ylabel='0.1c / 0.01c')
for a in ax: a.grid(alpha=.3); a.legend(fontsize=8,frameon=False,loc='upper left')
fig.text(0.01,0.01,'fiducial recipe: SF eps0.03 (n/n_th)^0.5 <= 0.1, mech FB 2x SN, t_SNII 10 Myr, M_max 300. 8 cMpc/h 0.1c also has da 1.01, f=1 (4 cMpc/h: no effect on x_HII)',fontsize=7.5,color='0.3')
fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(sys.argv[1],dpi=150)
