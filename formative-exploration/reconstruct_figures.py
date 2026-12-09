"""Reconstructed plotting code, v38. No digitized numerical inputs.
Analytical parameters come from v37 captions/proofs; graph layouts from archived PDFs.
Welfare data come from archived original simulations. Originals are never overwritten.
"""
from pathlib import Path
from itertools import combinations
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'regenerated_figures'; OUT.mkdir(exist_ok=True)
BLUE='#234b70'; ORANGE='#b8752e'; GRAY='#657480'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
def save(fig,name):
    fig.savefig(OUT/(name+'.pdf'),bbox_inches='tight',pad_inches=.06); plt.close(fig)
def graph(ax,xy,edges,selected=(),neighbors=(),labels=None,highlight=(),radius=.09):
    for i,j in edges:
        hot=(i,j) in highlight or (j,i) in highlight
        ax.plot([xy[i][0],xy[j][0]],[xy[i][1],xy[j][1]],color='#27665f' if hot else GRAY,lw=2 if hot else 1.2,zorder=1)
    for i,(x,y) in enumerate(xy):
        ax.add_patch(Circle((x,y),radius,facecolor=BLUE if i in selected else '#c4dfda' if i in neighbors else 'white',edgecolor=GRAY,lw=1.1,zorder=2))
        if labels: ax.text(x,y,labels[i],ha='center',va='center',color='white' if i in selected else 'black',zorder=3)
    ax.set_aspect('equal'); ax.autoscale_view(); ax.margins(.17); ax.axis('off')
def ring(n):
    a=np.pi/2-np.arange(n)*2*np.pi/n
    return np.column_stack([np.cos(a),np.sin(a)])
# Figure 2: five-node ring plus gaming, adjacent to music, sports and drawing.
fig,ax=plt.subplots(figsize=(6,4.3)); xy=np.vstack([ring(5),[0,0]])
outer=[(i,(i+1)%5) for i in range(5)]; links=[(5,i) for i in [0,2,4]]
graph(ax,xy,outer+links,[5],[0,2,4],list(map(str,range(1,7))),links,radius=.086)
for i,name in enumerate(['Music','Reading','Sports','Science','Drawing','Gaming']):
    x,y=xy[i]; ax.text(x-.27 if i==5 else x,y+(.16 if i in [0,1,4] else -.16),name,ha='center',va='center',fontfamily='DejaVu Serif')
ax.set_xlim(-1.28,1.28); ax.set_ylim(-1.15,1.25); save(fig,'opportunity_graph')
# S2: exact logistic probabilities, not simulated or fitted.
b=np.linspace(0,5,501); F=lambda z:1/(1+np.exp(-z)); g=(F(1.75*b)+F(-.35*b)+F(.7*b)+F(-1.4*b))/4; r=(1+F(-.35*b)+F(.7*b)+F(-1.4*b))/4
assert g[0]==.5 and r[0]==.625
fig,ax=plt.subplots(figsize=(5.2,3.8)); ax.plot(b,g,color=BLUE,label=r'$\Pr(X_2=h)$'); ax.plot(b,r,'--',color=ORANGE,label=r'$\Pr(U_h(2)>U_l(2))$'); ax.set(xlabel=r'Choice sensitivity $b=\beta(1)$',ylabel='Probability',ylim=(.48,.65)); ax.legend(frameon=False);save(fig,'section3_development')
# Network schematics: equal ring sizes/degree, and two K4s rewired by two edges.
fig,axes=plt.subplots(1,3,figsize=(10,3.4)); xy=ring(8); edges=[(i,(i+1)%8) for i in range(8)]
for ax,s,t in zip(axes[:2],[[0,4],[0,7]],['(a) Dispersed targets','(b) Clustered targets']):
    graph(ax,xy,edges,s,radius=.085);ax.set_title(t)
xy=np.array([[0,1],[.75,1],[0,0],[.75,0],[1.55,1],[2.3,1],[1.55,0],[2.3,0]])
edges=[e for e in combinations(range(4),2) if e!=(1,3)]+[e for e in combinations(range(4,8),2) if e!=(4,6)]
assert np.all(np.bincount(np.array(edges+[(1,4),(3,6)]).ravel(),minlength=8)==3)
graph(axes[2],xy,edges,radius=.08)
for i,j in [(1,4),(3,6)]: axes[2].plot(xy[[i,j],0],xy[[i,j],1],'--',color=ORANGE,lw=1.5,zorder=0)
axes[2].set_title('(c) Community bottleneck');fig.tight_layout();save(fig,'section3_networks')
# Dynamical regimes: critical threshold applies ONLY at gamma=1.
fig,ax=plt.subplots(figsize=(5.5,3.8));ax.axvspan(0,1,color='#dce9e5');ax.axvspan(1,1.6,color='#e9e9e9');ax.plot([1,1],[0,1],color='#555555',lw=2);ax.plot([1,1],[1,2],color='#27735e',lw=2);ax.plot(1,1,'o',color='#555555');ax.text(.48,1.15,'Fixation possible\nfor every $\\alpha_i>0$',ha='center');ax.text(1.3,1.12,'Fixation impossible\nRecurrent exploration',ha='center',fontsize=9);ax.annotate(r'$\gamma=1$: possible iff $\alpha_i>1$',xy=(1,1.7),xytext=(.16,1.84),arrowprops=dict(arrowstyle='->'),fontsize=9);ax.set(xlim=(0,1.6),ylim=(0,2),xlabel=r'Memory exponent $\gamma$',ylabel=r'$\alpha_i=C\beta_\infty u_i$');save(fig,'section3_regimes')
# Reversal: M(n) = C sum_{k=1}^n k^{-gamma}.
n=np.arange(1,41); low=1+.35*np.cumsum(n**(-.5)); high=2.2; cross=n[np.flatnonzero(low>high)[0]];assert cross==6
fig,ax=plt.subplots(figsize=(5.2,3.8));ax.plot(n,np.full_like(n,high,dtype=float),color=BLUE,label=r'$U_h=u_h$');ax.plot(n,low,color=ORANGE,label=r'$U_l=u_l[1+M(n)]$');ax.axvline(cross,ls='--',color=GRAY,lw=1);ax.plot(cross,low[cross-1],'o',color=ORANGE);ax.text(cross+.6,1.5,r'$n^*=6$',color=GRAY);ax.set(xlabel=r'Consecutive consumption dates of $l$',ylabel='Utility');ax.legend(frameon=False);save(fig,'section3_reversal')
# Welfare: use original archived results, same ten configurations as caption.
x=pd.concat([pd.read_csv(ROOT/'replication/welfare_original/results.csv'),pd.read_csv(ROOT/'replication/welfare_original/robust.csv')]);tau=[1,10,50,200,1000]
x=x[(x.gamma==1)&(x.C==1)&(x.t==1200)&x.uh.isin([1.1,1.25])&x.tau.isin(tau)].sort_values(['uh','tau']);assert len(x)==10 and not x.duplicated(['uh','tau']).any(); assert np.allclose(x.w1+x.selection+x.reinforcement,x.ideal,atol=1e-8)
fig,axes=plt.subplots(1,2,figsize=(9.2,3.7)); a=x[x.uh==1.25];axes[0].plot(a.tau,a.selection,'o-',color=BLUE,label='Selection loss');axes[0].plot(a.tau,a.reinforcement,'s--',color=ORANGE,label='Reinforcement loss');axes[0].set(title='(a) Sources of welfare loss',ylabel='Loss per consumption date',ylim=(0,.8));
for u,col,style in [(1.1,ORANGE,'o--'),(1.25,BLUE,'o-')]:
    a=x[x.uh==u];axes[1].plot(a.tau,a.w1/a.ideal,style,color=col,label=rf'$u_h={u:.2f}$')
axes[1].set(title='(b) Relative welfare',ylabel=r'$Q_T$',ylim=(.86,1));
for ax in axes: ax.set_xscale('log');ax.set_xticks(tau,labels=list(map(str,tau)));ax.set_xlabel(r'Developmental timescale $\tau$');ax.grid(axis='y',alpha=.2);ax.legend(frameon=False)
fig.tight_layout();save(fig,'section3_welfare')
# Star vs complete: identical predispositions, analytical welfare ratios.
fig,axes=plt.subplots(1,2,figsize=(7.5,4));u=[1,2.4,2.3,2.2,2.1,2.0];graph(axes[0],ring(6),list(combinations(range(6),2)),[1],labels=[f'{v:.1f}' for v in u],radius=.15);axes[0].set_title('(a) Complete graph');xy=np.vstack([ring(5),[0,0]]);u=[2,2.4,2.3,2.2,2.1,1];graph(axes[1],xy,[(i,5) for i in range(5)],[5],labels=[f'{v:.1f}' for v in u],radius=.15);axes[1].set_title('(b) Star')
for ax,v in zip(axes,[2.4,1]): ax.text(.5,-.06,f'Selected predisposition: {v:.1f}\nRelative welfare: {v/2.4:.3f}',transform=ax.transAxes,ha='center',va='top')
fig.subplots_adjust(bottom=.19,wspace=.25);save(fig,'section4_star')
print('Reconstructed seven figures in',OUT)
