"""Analytical recovery regions for Anna and Emma's binary example."""
import matplotlib.pyplot as plt
from pathlib import Path
h,l,b=2.4,1.,1.2
theta=l/(h+l); eta=b*l/(b*(h+l)-1)
fig,ax=plt.subplots(figsize=(8,2.9))
fig.subplots_adjust(left=.05,right=.98,bottom=.27,top=.79)
for a,z,c in [(0,theta,'#E9EDF0'),(theta,eta,'#F2E1C8'),(eta,1,'#D8E6EB')]: ax.axvspan(a,z,color=c,zorder=0)
for a in [theta,eta]: ax.axvline(a,color='#52616B',ls='--',lw=1.4)
ax.text(theta/2,.46,'No eventual\nrecovery',ha='center',va='center',fontsize=11)
ax.text((1+eta)/2,.46,'Eventual and uninterrupted\nrecovery',ha='center',va='center',fontsize=11)
ax.annotate('Eventual recovery,\nnot uninterrupted',xy=((theta+eta)/2,.68),xytext=((theta+eta)/2,1.12),ha='center',va='bottom',fontsize=10,arrowprops=dict(arrowstyle='-',color='#52616B',lw=1.1),annotation_clip=False)
ax.set(xlim=(0,1),ylim=(0,1),yticks=[],xlabel=r'Exposure exponent $\nu$ in $m=\lfloor n^\nu\rfloor$')
ax.set_xticks([0,theta,eta,1],['0',r'$\theta\simeq0.294$',r'$\eta\simeq0.390$','1'],fontsize=10)
for spine in ['top','right','left']:ax.spines[spine].set_visible(False)
fig.savefig(Path(__file__).parent/'figures/section5_recovery.pdf')
