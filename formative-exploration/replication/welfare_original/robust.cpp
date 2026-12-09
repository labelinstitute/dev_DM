#include <cmath>
#include <random>
#include <vector>
#include <iostream>
#include <iomanip>
#include <set>
using namespace std;
struct Job {double g,tau,uh,C; int T,R;};
struct Result {int t; double count[18]={};};
int main(){vector<Job> jobs;
for(double g:{1.,1.5}) for(double uh:{1.03,1.25}) for(double C:{.3,1.}) for(double tau:{1.,10.,50.,200.,1000.}) jobs.push_back({g,tau,uh,C,1200,1000});
cout<<"gamma,tau,uh,C,t,n,beta,p_consume_h,p_prefer_h,p_tie,mean_share_h,mean_gap,p_h_last50,w1,w999,w995,w1sq,w999sq,w995sq,selection,reinforcement,selection_sq,reinforcement_sq,ideal,identity_error\n";
#pragma omp parallel for schedule(dynamic)
for(size_t z=0;z<jobs.size();z++){auto j=jobs[z];int T=j.T,R=j.R;vector<double>w(T+1),M(T+1),b(T+1);for(int t=0;t<=T;t++){w[t]=j.C/pow(1+t,j.g);M[t]=w[t]+(t?M[t-1]:0);b[t]=2*(1-exp(-t/j.tau));}
set<int> hs={100,400,T};for(double f:{1.,3.})if(ceil(f*j.tau)<=T)hs.insert(int(ceil(f*j.tau)));vector<Result> out;for(int t:hs)if(t<=T)out.push_back({t});
mt19937_64 rng(20261203+z*7919);uniform_real_distribution<double> U(0,1);vector<double> y(T+1);
for(int r=0;r<R;r++){y[T]=U(rng)<.5;double sl=0,rl=0,ideal=0;double share=0,W[3]={},den[3]={},weight[3]={1,1,1};int run=0;size_t k=0;for(int t=0;t<=T;t++){double sh=0;const double* p=y.data()+T-t;
#pragma omp simd reduction(+:sh)
for(int s=0;s<=t;s++)sh+=w[s]*p[s];
double d=j.uh*(1+sh)-(1+M[t]-sh);double cur=p[0];share+=cur; double reward=cur?j.uh*(1+sh):1+M[t]-sh; sl+=(j.uh-(cur?j.uh:1))*(1+M[t]);rl+=(cur?j.uh:1)*(cur?M[t]-sh:sh);ideal+=j.uh*(1+M[t]); for(int v=0;v<3;v++){W[v]+=weight[v]*reward;den[v]+=weight[v];weight[v]*=(v==0?1:v==1?.999:.995); }run=(t&&cur==p[1])?run+1:1;
if(k<out.size()&&t==out[k].t){auto &a=out[k++].count;double ss=sl/(t+1),rr=rl/(t+1),ii=ideal/(t+1);a[12]+=ss;a[13]+=rr;a[14]+=ss*ss;a[15]+=rr*rr;a[16]+=ii;a[17]+=abs(ii-ss-rr-W[0]/den[0]);a[0]+=cur;a[1]+=d>1e-10;a[2]+=abs(d)<=1e-10;a[3]+=share/(t+1);a[4]+=d;a[5]+=(run>=50&&cur);for(int v=0;v<3;v++){double av=W[v]/den[v];a[6+v]+=av;a[9+v]+=av*av;}}
if(t<T)y[T-t-1]=U(rng)<1/(1+exp(-b[t]*d));}}
#pragma omp critical
{for(auto &a:out){cout<<setprecision(10)<<j.g<<','<<j.tau<<','<<j.uh<<','<<j.C<<','<<a.t<<','<<R<<','<<b[a.t];for(auto v:a.count)cout<<','<<v/R;cout<<'\n';}cout.flush();}}}
