# 2026-11-30 (PO telecon slides): MEGATREND summary of the FB-strength campaign from REDS_calib/comparisons/fbw_trend/fbtrend_a*.txt.
# M*, global f_esc (ray-traced), escaping photon rate and x_HII vs specific SN energy, series A (smooth) and B (bursty), at z = 9, 6.69, 5.
import re, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
D='/lustre/orion/ast031/proj-shared/pocvirk/CoDaIII/prod_sr/pocvirk/dyablo/28102026/REDS_calib/comparisons/fbw_trend/'
rows=[]
for a in ['0.100','0.130','0.167']:
    for l in open(D+'fbtrend_a%s.txt'%a):
        p=l.split()
        if len(p)==9 and p[0] in ("A","B"):
            k=int(re.search(r'snx(\d+)',p[1]).group(1)); rows.append((p[0],float(a),2e49*k,*map(float,p[3:9])))
R=np.array([r[1:] for r in rows]); S=np.array([r[0] for r in rows])
cols={0.100:'#2a6fdb',0.130:'#e0702a',0.167:'#1f9e6e'}
fig,ax=plt.subplots(1,4,figsize=(15,4.1))
Y=[(2,'M* in halos [Msun]'),(4,'global f_esc (ray-traced)'),(6,'escaping photons [s$^{-1}$]'),(7,'x$_{HII}$ (volume)')]
for s,mk,ls in [('A','o','-'),('B','s','--')]:
    for a,c in cols.items():
        m=(S==s)&(R[:,0]==a); o=np.argsort(R[m,1])
        for j,(i,lab) in enumerate(Y):
            ax[j].loglog(R[m,1][o],R[m,i][o],ls=ls,marker=mk,color=c,ms=7,lw=2)
for j,(i,lab) in enumerate(Y):
    ax[j].set_ylabel(lab); ax[j].set_xlabel('SN energy per Msun formed [erg]'); ax[j].grid(alpha=.3,which='both')
    for x,t in [(0.85e49,'MEGATRON\nfiducial'),(4.2e49,'MEGATRON\nBursty')]:
        ax[j].axvline(x,color='0.6',lw=1,ls=':')
    ax[j].set_xlim(6e48,3e50)
ax[0].text(0.85e49,ax[0].get_ylim()[0]*1.3,' MEGATRON\n fiducial',fontsize=7,color='0.4'); ax[0].text(4.2e49,ax[0].get_ylim()[0]*1.3,' MEGATRON\n Bursty',fontsize=7,color='0.4')
from matplotlib.lines import Line2D
h=[Line2D([],[],color=c,lw=2,label='z = %.2g'%(1/a-1)) for a,c in cols.items()]+[Line2D([],[],color='k',marker='o',ls='-',label='A: smooth SF, eps 0.03 (n/n$_{th}$)$^{0.5}$, t$_{SN}$ 10 Myr'),Line2D([],[],color='k',marker='s',ls='--',label='B: bursty SF, eps 0.3, n$_{th}$ 10, t$_{SN}$ 3 Myr')]
fig.legend(handles=h,loc='lower center',ncol=5,fontsize=9,frameon=False)
fig.tight_layout(rect=(0,0.08,1,1)); fig.savefig(sys.argv[1],dpi=150)
