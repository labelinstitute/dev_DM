"""Rebuild comparison tables from source CSVs (v38 reconstruction)."""
from pathlib import Path
import numpy as np
import pandas as pd
root=Path(__file__).resolve().parent
out=root/'regenerated_comparisons';out.mkdir(exist_ok=True)
keys=['gamma','tau','graph','T','R'];a=pd.read_csv(root/'network_sim.csv');b=pd.read_csv(root/'network_replication.csv');c=a.merge(b,on=keys,suffixes=('_original','_replication'),validate='one_to_one');assert len(c)==72
for k in ['share_h','share_c','rank_h','rank_c','Q','selection','reinforcement','selected_stock']:
    c[k+'_z']=(c[k+'_replication']-c[k+'_original'])/np.hypot(c[k+'_se_original'],c[k+'_se_replication'])
c.to_csv(out/'network_replication_comparison.csv',index=False)
p=root/'replication';a=pd.read_csv(p/'choice_set_original/results.csv');b=pd.read_csv(p/'independent_supplementary/replication.csv');w=pd.concat([pd.read_csv(p/'welfare_original/results.csv'),pd.read_csv(p/'welfare_original/robust.csv')]);w=w[(w.gamma==1)&(w.C==1)&(w.t==1200)&w.uh.isin([1.1,1.25])&w.tau.isin([1,10,50,200,1000])];assert len(w)==10
rows=[]
def add(ex,N,T,uh,tau,k,o,r,os,rs):
    den=np.hypot(os,rs); rows.append([ex,N,T,uh,tau,k,o,r,os,rs,(r-o)/den if den else np.nan])
for _,s in a.iterrows():
    t=b[(b.N==s.N)&(b["T"]==s["T"])&(b.uh==s.uh)&(b.tau==s.tau)].iloc[0]
    for k in ['discovered_h','consumes_h','prefers_h_strict','mean_welfare','relative_welfare']:
        se=np.sqrt(s[k]*(1-s[k])/(s.n-1)) if k in ['discovered_h','consumes_h','prefers_h_strict'] else s['welfare_se' if k=='mean_welfare' else 'relative_welfare_se'];add('size',s.N,s["T"],s.uh,s.tau,k,s[k],t[k],se,t[k+'_se'])
for _,s in w.iterrows():
    t=b[(b.N==2)&(b["T"]==1200)&(b.uh==s.uh)&(b.tau==s.tau)].iloc[0]
    for k,m,q in [('mean_welfare','w1','w1sq'),('selection_loss','selection','selection_sq'),('reinforcement_loss','reinforcement','reinforcement_sq')]:
        se=np.sqrt(max(0,s[q]-s[m]**2)/(s.n-1));add('timing',2,1200,s.uh,s.tau,k,s[m],t[k],se,t[k+'_se'])
c=pd.DataFrame(rows,columns=['exercise','N','T','uh','tau','metric','original','replication','original_se','replication_se','z']);assert len(c)==180;c.to_csv(out/'supplementary_comparison.csv',index=False)
# Check keyed agreement with archived comparisons, allowing published input rounding.
for new,old,keys in [('network_replication_comparison.csv',root/'network_replication_comparison.csv',['gamma','tau','graph','T','R']),('supplementary_comparison.csv',p/'independent_supplementary/comparison.csv',['exercise','N','T','uh','tau','metric'])]:
    a=pd.read_csv(out/new).set_index(keys).sort_index(); b=pd.read_csv(old).set_index(keys).sort_index();assert a.index.equals(b.index); cols=[k for k in a if k=='z' or k.endswith('_z')]; print(new, 'maximum standardized discrepancy from archived comparison:',np.nanmax(abs(a[cols]-b[cols]).to_numpy())); print('maximum |z|',np.nanmax(abs(a[cols]).to_numpy()))
