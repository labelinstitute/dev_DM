import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
root=Path(__file__).parent
x=pd.read_csv(root/'network_sim.csv'); assert len(x)==72 and not x.duplicated(['gamma','tau','graph','T']).any()
fig,axes=plt.subplots(2,3,figsize=(10.2,5.7),sharex=True,sharey='row')
for j,g in enumerate([0,.5,1]):
 for graph,col,mark in [('complete','tab:blue','o'),('star','tab:orange','s')]:
  for T,ls in [(249,'--'),(999,'-')]:
   a=x[(x.gamma==g)&(x.graph==graph)&(x['T']==T)].sort_values('tau')
   for i,key in enumerate(['share_h' if graph=='complete' else 'share_c','Q']):
    ax=axes[i,j]; ax.errorbar(a.tau,a[key],yerr=1.96*a[key+'_se'],color=col,linestyle=ls,marker=mark,markersize=3,linewidth=1.2,capsize=2,label=f'{graph.capitalize()}, {T+1} dates'); ax.set_xscale('log');ax.set_ylim(0,1.03);ax.grid(alpha=.15)
 axes[0,j].set_title(r'$\gamma='+str(g)+'$');axes[1,j].set_xlabel(r'Developmental timescale $\tau$')
axes[0,0].set_ylabel('Consumption share of\npredicted specialization node');axes[1,0].set_ylabel('Relative welfare')
handles,labels=axes[0,0].get_legend_handles_labels();fig.legend(handles,labels,loc='lower center',ncol=4,frameon=False,fontsize=9);fig.tight_layout(rect=(0,.07,1,1));fig.savefig(root/'figures'/'network_finite_horizon.pdf');plt.close(fig)
