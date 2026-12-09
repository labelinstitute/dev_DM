// Independent Monte Carlo check: draw directly from the transition matrix.
#include <array>
#include <cmath>
#include <random>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <stdexcept>
using namespace std;
int main(){
 const int N=6,H=1000,R=1000; const array<double,N> u={1,2,2.1,2.2,2.3,2.4};
 mt19937_64 gen(76391842); uniform_real_distribution<double> U(0,1); uniform_int_distribution<int> init(0,N-1);
 cout<<setprecision(12)<<"gamma,tau,graph,T,R,share_h,share_h_se,share_c,share_c_se,rank_h,rank_h_se,rank_c,rank_c_se,Q,Q_se,selection,selection_se,reinforcement,reinforcement_se,selected_stock,selected_stock_se\n";
 for(double g:{0.,.5,1.}){
 // The critical-memory block was independently restarted from the original seed.
 if(g==1.) gen.seed(76391842);
 array<double,H> w{},M{},bench{}; for(int t=0;t<H;t++){w[t]=pow(t+1.,-g); M[t]=w[t]+(t?M[t-1]:0); bench[t]=u[5]*(1+M[t])+(t?bench[t-1]:0);}
 for(int tau:{1,10,50,200,1000,5000})for(int star=0;star<2;star++){
 double sums[2][8]{},sq[2][8]{}; array<double,H> beta{}; for(int t=0;t<H;t++)beta[t]=-.4*expm1(-double(t)/tau);
 for(int r=0;r<R;r++){
 int x=init(gen); array<int,H> hist{}; array<int,N> cnt{}; double W=0,L=0,RR=0;
 for(int t=0;t<H;t++){
 hist[t]=x; cnt[x]++; array<double,N> S{},V{};
 if(g==0){for(int j=0;j<N;j++)S[j]=cnt[j];}else{for(int a=0;a<=t;a++)S[hist[t-a]]+=w[a];}
 double total=0;for(int j=0;j<N;j++){V[j]=u[j]*(1+S[j]);total+=S[j];}if(abs(total-M[t])>1e-7)throw runtime_error("stock invariant");
 W+=V[x]; L+=(u[5]-u[x])*(1+M[t]); RR+=u[x]*(M[t]-S[x]);
 if(t==249||t==999){int k=t==249?0:1; if(abs(W+L+RR-bench[t])>1e-6*bench[t])throw runtime_error("welfare decomposition"); if(g==0){double exact=0;for(int j=0;j<N;j++)exact+=u[j]*(cnt[j]+.5*cnt[j]*(cnt[j]+1.));if(abs(exact-W)>1e-6*bench[t])throw runtime_error("no-decay identity");}
 double a[8]={double(cnt[5])/(t+1),double(cnt[0])/(t+1),double(V[5]>*max_element(V.begin(),V.begin()+5)),double(V[0]>*max_element(V.begin()+1,V.end())),W/bench[t],L/bench[t],RR/bench[t],S[star?0:5]/M[t]};for(int j=0;j<8;j++){sums[k][j]+=a[j];sq[k][j]+=a[j]*a[j];}}
 if(t+1<H){double z=U(gen),cum=0;int next=x,degree=star?(x==0?5:1):5;for(int j=0;j<N;j++){if(j==x||(star&&x!=0&&j!=0))continue; double p=1./(1.+exp(beta[t]*(V[x]-V[j])))/degree;cum+=p;if(z<cum){next=j;break;}}x=next;}
 }
 }
 for(int k=0;k<2;k++){cout<<g<<','<<tau<<','<<(star?"star":"complete")<<','<<(k?999:249)<<','<<R;for(int j=0;j<8;j++){double mean=sums[k][j]/R;double se=sqrt(max(0.,(sq[k][j]-R*mean*mean)/(R-1)/R));cout<<','<<mean<<','<<se;}cout<<'\n';}cout.flush();
 }
 }
}
