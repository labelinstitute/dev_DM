#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
// Exact complete-graph dynamics: one uniformly sampled alternative, binary logistic acceptance.
// Node 0 is the unique intrinsic optimum. Reward includes current consumption.
struct Job { int N; double tau; };
int main(){
 const int T=400,R=2000; const double uh=1.25,ul=1,C=1,gamma=1,beta_inf=2;
 vector<Job> jobs; for(int N:{2,4,8,16,32,64}) for(double tau:{1.,10.,50.,200.,800.}) jobs.push_back({N,tau});
 vector<double> phi(T+1),m(T+1);double ideal=0;
 for(int t=0;t<=T;++t){phi[t]=C/pow(t+1.,gamma);m[t]=phi[t]+(t?m[t-1]:0);ideal+=uh*(1+m[t]);}
 ideal/=T+1;
 cout<<"N,tau,T,n,uh,ul,C,gamma,beta0,betainf,discovered_h,consumes_h,prefers_h_strict,share_h,mean_welfare,welfare_se,selection_loss,reinforcement_loss,relative_welfare,relative_welfare_se,identity_error\n";
 #pragma omp parallel for schedule(dynamic)
 for(int z=0;z<(int)jobs.size();++z){
  const auto [N,tau]=jobs[z]; vector<double> beta(T+1); for(int t=0;t<=T;++t)beta[t]=beta_inf*(-expm1(-t/tau));
  mt19937_64 rng(2026120201ULL+100003ULL*z);uniform_real_distribution<double> unif(0,1);uniform_int_distribution<int> init(0,N-1),alt(0,N-2);
  vector<vector<int>> hist(N); for(auto &v:hist)v.reserve(T+1);
  auto S=[&](int i,int t){double a=0; auto &v=hist[i];const int* ptr=v.data();int n=(int)v.size();
  #pragma omp simd reduction(+:a)
  for(int k=0;k<n;k++)a+=phi[t-ptr[k]]; return a;};
  auto u=[&](int i){return i==0?uh:ul;};
  double disc=0,consume=0,pref=0,share=0,w=0,w2=0,sl=0,rl=0,err=0;
  for(int r=0;r<R;++r){for(auto &v:hist)v.clear(); int x=init(rng); bool seen=x==0;double aw=0,as=0,ar=0;int visits=0;
   for(int t=0;t<=T;++t){hist[x].push_back(t); if(x==0){seen=true;++visits;} double sc=S(x,t);double ux=u(x)*(1+sc);aw+=ux;as+=(uh-u(x))*(1+m[t]);ar+=u(x)*(m[t]-sc);
    if(t<T){int j=alt(rng);if(j>=x)++j;double uj=u(j)*(1+S(j,t));double d=beta[t]*(uj-ux);double p=d>=0?1/(1+exp(-d)):exp(d)/(1+exp(d));if(unif(rng)<p)x=j;}
   }
   double best=uh*(1+S(0,T));bool isbest=true;for(int j=1;j<N;++j)if(u(j)*(1+S(j,T))>=best-1e-10){isbest=false;break;}
   disc+=seen;consume+=(x==0);pref+=isbest;share+=double(visits)/(T+1);aw/=T+1;as/=T+1;ar/=T+1;w+=aw;w2+=aw*aw;sl+=as;rl+=ar;err=max(err,abs(ideal-aw-as-ar));
  }
  w/=R; double se=sqrt(max(0.,(w2/R-w*w)/(R-1))); 
  #pragma omp critical
  {cout<<setprecision(12)<<N<<','<<tau<<','<<T<<','<<R<<','<<uh<<','<<ul<<','<<C<<','<<gamma<<",0,"<<beta_inf<<','<<disc/R<<','<<consume/R<<','<<pref/R<<','<<share/R<<','<<w<<','<<se<<','<<sl/R<<','<<rl/R<<','<<w/ideal<<','<<se/ideal<<','<<err<<'\n';cout.flush();}
 }
}
