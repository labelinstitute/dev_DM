import numpy as np
from numba import njit
import csv
from pathlib import Path
@njit
def sim(u, gamma, tau, star, R, H, seed):
    np.random.seed(seed)
    n=len(u); w=(1+np.arange(H))**(-gamma); M=np.cumsum(w); beta=.4*(-np.expm1(-np.arange(H)/tau)); out=np.zeros((R,2,8))
    for r in range(R):
        hist=np.empty(H,np.int64); counts=np.zeros(n); S=np.zeros(n); hist[0]=np.random.randint(n); W=0.; L=0.; B=0.
        for t in range(H):
            i=hist[t]; counts[i]+=1
            if gamma==0: S[i]+=1
            else:
                S[:]=0
                for s in range(t+1): S[hist[s]]+=w[t-s]
            W+=u[i]*(1+S[i]); L+=(u[-1]-u[i])*(1+M[t]); B+=u[-1]*(1+M[t])
            if t==249 or t==H-1:
                k=0 if t==249 else 1
                out[r,k,0]=counts[-1]/(t+1); out[r,k,1]=counts[0]/(t+1)
                out[r,k,2]=np.argmax(u*(1+S))==n-1; out[r,k,3]=np.argmax(u*(1+S))==0
                out[r,k,4]=W/B; out[r,k,5]=L/B; out[r,k,6]=1-W/B-L/B
                out[r,k,7]=S[0 if star else n-1]/M[t]
            if t+1<H:
                if star: j=np.random.randint(1,n) if i==0 else 0
                else:
                    j=np.random.randint(n-1); j+=j>=i
                z=beta[t]*(u[j]*(1+S[j])-u[i]*(1+S[i])); p=1/(1+np.exp(-z))
                hist[t+1]=j if np.random.random()<p else i
    return out
if __name__=='__main__':
    root=Path(__file__).parent; u=np.array([1.,2.,2.1,2.2,2.3,2.4]); R=1000; H=1000
    fields=['share_h','share_c','rank_h','rank_c','Q','selection','reinforcement','selected_stock']
    with open(root/'network_sim.csv','w') as f:
        wr=csv.writer(f); wr.writerow(['gamma','tau','graph','T','R']+[a+b for a in fields for b in ['','_se']]);
        for g in [0.,.5,1.]:
            for tau in [1.,10.,50.,200.,1000.,5000.]:
                for star in [False,True]:
                    a=sim(u,g,tau,star,R,H,20261203+int(g*100)*1000+int(tau)*2+int(star));
                    for k,T in enumerate([249,999]):
                        x=a[:,k,:]; wr.writerow([g,tau,'star' if star else 'complete',T,R]+np.column_stack([x.mean(0),x.std(0,ddof=1)/np.sqrt(R)]).ravel().tolist())
                    f.flush()
                print(g,tau,flush=True)
