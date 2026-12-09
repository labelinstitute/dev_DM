#include <cmath>
#include <random>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <array>
using namespace std;
struct Job{int N,T,R;double uh,tau;};
double F(double x){return x>=0?1/(1+exp(-x)):exp(x)/(1+exp(x));}
int main(){vector<Job> jobs;for(int N:{2,4,8,16,32,64})for(double tau:{1.,10.,50.,200.,800.})jobs.push_back({N,400,2000,1.25,tau});for(double u:{1.1,1.25})for(double tau:{1.,10.,50.,200.,1000.})jobs.push_back({2,1200,1000,u,tau});
cout<<"N,T,n,uh,tau,ideal";for(auto s:{"discovered_h","consumes_h","prefers_h_strict","share_h","mean_welfare","selection_loss","reinforcement_loss","relative_welfare"})cout<<','<<s<<','<<s<<"_se";cout<<",max_identity_error\n";
#pragma omp parallel for schedule(dynamic)
for(int z=0;z<(int)jobs.size();z++){auto j=jobs[z];int N=j.N,T=j.T,R=j.R;vector<double> phi(T+1),M(T+1),beta(T+1),u(N,1),S(N),U(N),p(N);u[0]=j.uh;double ideal=0;for(int t=0;t<=T;t++){phi[t]=1./(t+1);M[t]=phi[t]+(t?M[t-1]:0);beta[t]=2*(-expm1(-t/j.tau));ideal+=j.uh*(1+M[t]);}ideal/=T+1;
mt19937_64 rng(906712341ULL+104729ULL*z);uniform_real_distribution<double> rand(0,1);uniform_int_distribution<int> init(0,N-1);vector<vector<int>> hist(N);for(auto &h:hist)h.reserve(T+1);array<double,8> sum{},sq{};double err=0;
for(int r=0;r<R;r++){for(auto &h:hist)h.clear();int x=init(rng),visits=0;double W=0,L=0,Q=0;for(int t=0;t<=T;t++){hist[x].push_back(t);visits+=(x==0);for(int i=0;i<N;i++){double s=0;auto &h=hist[i];
#pragma omp simd reduction(+:s)
for(int k=0;k<(int)h.size();k++)s+=phi[t-h[k]];S[i]=s;U[i]=u[i]*(1+s);}W+=U[x];L+=(j.uh-u[x])*(1+M[t]);Q+=u[x]*(M[t]-S[x]);if(t==T)break;double total=0;for(int i=0;i<N;i++)if(i!=x){p[i]=F(beta[t]*(U[i]-U[x]))/(N-1);total+=p[i];}p[x]=1-total;double a=rand(rng);int next=N-1;for(int i=0;i<N;i++){a-=p[i];if(a<0){next=i;break;}}x=next;}
bool best=true;for(int i=1;i<N;i++)if(U[i]>=U[0]-1e-10)best=false;W/=T+1;L/=T+1;Q/=T+1;err=max(err,abs(ideal-W-L-Q));array<double,8> a{double(visits>0),double(x==0),double(best),double(visits)/(T+1),W,L,Q,W/ideal};for(int k=0;k<8;k++){sum[k]+=a[k];sq[k]+=a[k]*a[k];}}
#pragma omp critical
{cout<<setprecision(14)<<N<<','<<T<<','<<R<<','<<j.uh<<','<<j.tau<<','<<ideal;for(int k=0;k<8;k++){double a=sum[k]/R;cout<<','<<a<<','<<sqrt(max(0.,(sq[k]/R-a*a)/(R-1)));}cout<<','<<err<<'\n';cout.flush();}}
}
