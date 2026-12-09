import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(8.6,4.1)); ax.set(xlim=(0,10),ylim=(0,5)); ax.axis('off')
def box(x,y,w,h,title,sub,fill='#f2f5f5',edge='#637b7b',dash=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=0.08',facecolor=fill,edgecolor=edge,linewidth=1.1,linestyle='--' if dash else '-'))
    ax.text(x+w/2,y+h*.65,title,ha='center',va='center',fontsize=10.2,weight='bold',color='#172b2b')
    ax.text(x+w/2,y+h*.29,sub,ha='center',va='center',fontsize=9,color='#334747')
def arrow(a,b,dash=False):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=11,linewidth=1.2,color='#526b6b',linestyle='--' if dash else '-',shrinkA=0,shrinkB=0))
box(.2,3.85,2.75,.88,'Predispositions','Initial enjoyment')
box(3.6,3.85,2.75,.88,'Opportunity graph','Encounters with alternatives')
box(7.05,3.85,2.75,.88,'Development','Choice sensitivity')
box(.2,2.2,2.75,.95,'Acquired valuations','Current enjoyment', '#e2efeb')
box(3.6,2.2,2.75,.95,'Choice','Stay or switch', '#e2efeb')
box(7.05,2.2,2.75,.95,'Consumption','Experience at next date', '#e2efeb')
box(.2,.52,2.75,.95,'Reinforcement stock','Accumulation and decay', '#e2efeb')
box(7.05,.52,2.75,.95,'Downstream outcomes','Skills and opportunities','white','#909090',True)
arrow((1.575,3.85),(1.575,3.15)); arrow((4.975,3.85),(4.975,3.15)); arrow((8.425,3.85),(6.22,3.15)); arrow((2.95,2.675),(3.6,2.675)); arrow((6.35,2.675),(7.05,2.675)); ax.plot([7.05,6.65],[2.35,1.0],color='#526b6b',linewidth=1.2); arrow((6.65,1.0),(2.95,1.0)); arrow((1.575,1.47),(1.575,2.2)); arrow((8.425,2.2),(8.425,1.47),True)
ax.text(4.85,1.15,'Consumption updates the stock',ha='center',fontsize=9,color='#334747')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(Path(__file__).parent/'figures/formation_mechanism.pdf',bbox_inches='tight',pad_inches=.04)
