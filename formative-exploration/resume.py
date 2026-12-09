from network_sim import *
p=Path(__file__).parent/'network_sim.csv'; rows=list(csv.DictReader(open(p))); done={(float(r['gamma']),float(r['tau']),r['graph']) for r in rows if int(r['T'])==999}; u=np.array([1.,2.,2.1,2.2,2.3,2.4]); R=1000
with open(p,'a') as f:
 wr=csv.writer(f)
 for tau in [1.,10.,50.,200.,1000.,5000.]:
  for star in [False,True]:
   graph='star' if star else 'complete'
   if (1.,tau,graph) in done: continue
   a=sim(u,1.,tau,star,R,1000,20261203+100000+int(tau)*2+int(star))
   for k,T in enumerate([249,999]):
    x=a[:,k,:]; wr.writerow([1.,tau,graph,T,R]+np.column_stack([x.mean(0),x.std(0,ddof=1)/np.sqrt(R)]).ravel().tolist())
   f.flush(); print(tau,graph,flush=True)
