// Arbitrary sets of P x P substitutions inside the two ring pieces.
// C++20, GNU 128-bit unsigned integers, assertions enabled.
#ifdef NDEBUG
#error This checker needs assertions
#endif
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using U=unsigned;
using B=__uint128_t;
constexpr U Full=(1u<<22)-1,P=3995577, Q=2097150;
struct State{int b,d,a;};
struct Word{int w[3];};
struct Matrix{U r[22];};
State S[22];
vector<Word> W;
Matrix M={};
B support[3][22]={}, all;
B forwardS[3][22]={};
B mask(int t,U r){
 B b=0;
 for(;r;r&=r-1)b|=support[t][countr_zero(r)];
 return b;
}
U out(U a,U b){
 U c=0;
 for(auto& x:W)if((a>>x.w[0])&(b>>x.w[1])&1)c|=1<<x.w[2];
 return c;
}
U image(U x,const Matrix&m){
 U y=0;for(;x;x&=x-1)y|=m.r[countr_zero(x)];return y;
}
void init(){
 int n=0;
 for(int b=0;b<2;b++)for(int d=b;d<=b+2;d++)for(int a=0;a<(d%3?5:1);a++)S[n++]={b,d,a};
 assert(n==22);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  auto [b,d,h]=S[i];auto [c,e,k]=S[j];
  if(b==c&&d!=e&&(!(d*e%3)||h+k>=5))M.r[i]|=1<<j;
  for(int l=0;l<n;l++){
   auto [a,f,t]=S[l];
   if(d==e&&e==f&&f==a+b+c&&(!(d%3)||(h+k+t==4&&min({h,k,t})==0)))W.push_back({i,j,l});
  }
 }
 assert(W.size()==74);
 stable_sort(W.begin(), W.end(), [](auto x,auto y){return (S[x.w[0]].d%3!=0)<(S[y.w[0]].d%3!=0);});
 for(int i=0;i<74;i++)for(int j=0;j<3;j++)support[j][W[i].w[j]]|=B(1)<<i;
 all=(B(1)<<74)-1;
 assert(image(out(P,P),M)==Full);
 for(int i=0;i<n;i++)
  for(int t=0;t<3;t++)forwardS[t][i]=mask(t,M.r[i]);
}
constexpr int N=16;
struct Edge{int u,v,i,j,t;};
struct Graph{
 int n;
 int deg[N]={};
 vector<Edge> e;
 int nb[N][3]={},rev[N][3]={},pos[N][3]={};
 B dom[N];
 U seen=0;
 long long tests=0;
 explicit Graph(int nv):n(nv){}
 bool fit(int v,int left){
  // dom[v] is the set of legal words compatible with all chosen neighbors.
  if(left==1)return !!dom[v];
  seen|=1u<<v;
  auto rollback=[&](){seen&=~(1u<<v);};
  int ixs[3],m=0;
  B save[3];
  for(int t=0;t<deg[v];t++){
   int j=nb[v][t];if(e[pos[v][t]].t==8 || (seen>>j&1))continue;
   ixs[m]=t;save[m++]=dom[j];
  }
  for(B w=dom[v];w;w&=w-1){
   auto lo=(unsigned long long)w;
   int z=lo?countr_zero(lo):64+countr_zero((unsigned long long)(w>>64));
   int best=-1, cnt=100;
   bool valid=true;
   for(int t=0;t<m;t++){
    int j=ixs[t],u=nb[v][j];
    int s=W[z].w[j];
    dom[u]&=forwardS[rev[v][j]][s];
    if(!dom[u]){valid=false;break;}
   }
   if(valid){
    for(int u=0;u<n;u++)if(!(seen>>u&1)){
     int c=popcount((unsigned long long)dom[u])+popcount((unsigned long long)(dom[u]>>64));
     if(c<cnt)cnt=c,best=u;
    }
    if(fit(best,left-1)){rollback();return true;}
   }
   for(int t=0;t<m;t++)dom[nb[v][ixs[t]]]=save[t];
  }
  rollback();return false;
 }

 void add(int u,int v){
    assert(deg[u]<3 && deg[v]<3);
    int i=deg[u]++,j=deg[v]++;
    nb[u][i]=v;nb[v][j]=u;rev[u][i]=j;rev[v][j]=i;
    pos[u][i]=pos[v][j]=int(e.size());e.push_back({u,v,i,j,0});
 }
 B base[N];
 bool solve(U a,U b){
  tests++;
  copy(base,base+n,dom);
  dom[0]&=mask(2,a);
  dom[1]&=mask(2,b);
  seen=0;
  return fit(0,n);
 }
};
int main(){
 init();
 for(string w:{"KSP@P?UCOQ?b","MSP@@?QCOS@C@Q@D?"}){
  int n=int(w[0])-63;
  assert(n<=N && int(w.size())==1+(n*(n-1)/2+5)/6);
  Graph f(n);
  for(int i=0,z=0;i<n;i++)for(int j=0;j<i;j++,z++)
   if((int(w[1+z/6])-63)>>(5-z%6)&1)f.add(j,i);
  for(int i=0;i<n;i++)assert(f.deg[i]==3-(i<2));
  U s=1,u=1<<21,b=2046,c=2095104;

  U s0[]={s,b},s1[]={u,c};
  int m=f.e.size();
  long long count[16]={};
  B sp[3];for(int j=0;j<3;j++)sp[j]=mask(j,P);
  U adj[16]={};
  for(int j=0;j<m;j++){
   adj[f.e[j].u]|=1u<<j;
   adj[f.e[j].v]|=1u<<j;
  }
  // A nonterminal with exactly two deleted edges can have its last
  // edge deleted as well. Restoration uses the full P,P offer.
  for(int i=0;i<(1<<m);i++){
    bool normal=true;
    for(int z=2;z<n;z++)if(popcount(U(i)&adj[z])==2){normal=false;break;}
    if(!normal)continue;
    fill(f.base,f.base+n,all);
    for(int j=0;j<m;j++){
     Edge &e=f.e[j];e.t=i>>j&1?8:1;
     if(e.t==8){f.base[e.u]&=sp[e.i];f.base[e.v]&=sp[e.j];}
    }
    int r=0;
    for(int a=0;a<2;a++)for(int l=0;l<2;l++)
      if(f.solve(s0[a],s0[l])&&f.solve(s0[a],s1[l]))r|=1<<(2*a+l);
    count[r]++;
    if(i)assert(popcount((U)r)>=3);
    else assert(f.solve(s,s)&&f.solve(b,b));
    assert(f.solve(P,P)&&f.solve(P,s)&&f.solve(P,b)&&f.solve(s,P)&&f.solve(b,P));
  }
  long long sum=0;
  for(int z=0;z<16;z++)if(count[z]){
   sum+=count[z];
   cout<<(n==12?"K":"C")<<" signature "<<z<<", normalized sets "<<count[z]<<endl;
  }
  cout<<(n==12?"K":"C")<<" total "<<(1<<m)<<", normalized "<<sum<<", solver calls "<<f.tests<<endl;
 }
 cout<<"All checks passed."<<endl;
}
