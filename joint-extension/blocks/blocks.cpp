// Rooted bridge-free blocks with at most eight cubic vertices.
// C++20, GNU 128-bit unsigned integers, assertions enabled.
#ifdef NDEBUG
#error This checker needs assertions
#endif
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
#include "audit.hpp"
using namespace std;
using U=unsigned;
using B=__uint128_t;
constexpr U Full=(1u<<22)-1,P=3995577, Q=2097150;
struct State{int b,d,a;};
struct Word{int w[3];};
struct Matrix{U r[22];};
State S[22];
vector<Word> W;
Matrix M[8]={};
B support[3][22]={}, all;
B forwardS[8][3][22]={};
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
  if(b==c&&d!=e&&(!(d*e%3)||h+k>=5))M[1].r[i]|=1<<j;
  for(int l=0;l<n;l++){
   auto [a,f,t]=S[l];
   if(d==e&&e==f&&f==a+b+c&&(!(d%3)||(h+k+t==4&&min({h,k,t})==0)))W.push_back({i,j,l});
  }
 }
 assert(W.size()==74);
 stable_sort(W.begin(), W.end(), [](auto x,auto y){return (S[x.w[0]].d%3!=0)<(S[y.w[0]].d%3!=0);});
 for(int i=0;i<74;i++)for(int j=0;j<3;j++)support[j][W[i].w[j]]|=B(1)<<i;
 all=(B(1)<<74)-1;
 for(int k=2;k<=7;k++)for(int i=0;i<n;i++)M[k].r[i]=image(out(M[k-1].r[i],P),M[1]);
 for(int i=0;i<n;i++){
  assert(M[6].r[i]==Full && M[7].r[i]==Full);
  assert(!(M[2].r[i]&~M[4].r[i]) && !(M[3].r[i]&~M[5].r[i]));
 }
 for(int k=4;k<=7;k++){
  U offer=0;
  for(auto& x:W)if(M[k].r[x.w[0]]>>x.w[1]&1)offer|=M[1].r[x.w[2]];
  assert(offer==Full);
 }
 assert(image(out(P,P),M[1])==Full);
 assert((image(out(Q,Q),M[1])&P)==P);
 for(U x:{P,Q})for(U y:{P,Q})for(U z:{P,Q})assert(out(x,y)&z);
 // C-neighborhoods of 0, 3, 7, and their complements suffice.
 assert((M[1].r[3]&~P)==0);
 for(int i=0;i<22;i++)if(P>>i&1){
  bool covered=false;
  for(int j:{0,3,7,21,18,12})covered|=!(M[1].r[j]&~M[1].r[i]);
  assert(covered);
 }
 for(int k=1;k<=7;k++)for(int i=0;i<n;i++){
  for(int j=0;j<n;j++)assert((M[k].r[i]>>j&1)==(M[k].r[j]>>i&1));
  for(int t=0;t<3;t++)forwardS[k][t][i]=mask(t,M[k].r[i]);
 }
}
constexpr int N=9;
struct Edge{int u,v,i,j,t;};
struct Graph{
 int n;
 int deg[N]={},adj[N][N]={};
 vector<Edge> e;
 int nb[N][3]={},rev[N][3]={},pos[N][3]={};
 B dom[N];
 U seen=0;
 long long kernels=0,assignments=0,tests=0;
 explicit Graph(int nv):n(nv){}
 bool fit(int v,int left){
  // dom[v] is the set of legal words compatible with all chosen neighbors.
  if(left==1)return !!dom[v];
  seen|=1u<<v;
  auto rollback=[&](){seen&=~(1u<<v);};
  int ixs[3],m=0;
  B save[3];
  for(int t=0;t<deg[v];t++){
   int j=nb[v][t];if(seen>>j&1)continue;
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
    dom[u]&=forwardS[e[pos[v][j]].t][rev[v][j]][s];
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
 bool solve(int i){
  tests++;
  fill(dom,dom+n,all);
  dom[0]=forwardS[1][2][i];
  seen=0;
  return fit(0,n);
 }
 void print(){
  for(auto [a,b,i,j,t]:e)cerr<<a<<'-'<<b<<':'<<t<<' ';
  cerr<<'\n';
 }
 bool check(){
  if(!solve(0))return false;
  if(!solve(3))return false;
  if(!solve(7))return false;
  return true;
 }
 // Test bridges by edge ID to allow parallel edges.
 bool valid(){
  int u0[N]={},v0[N]={},clock=0;
  auto dfs=[&](auto&& self,int v,int ex)->bool{
   u0[v]=v0[v]=++clock;
   for(int i=0;i<deg[v];i++){
    int w=nb[v][i],ed=pos[v][i];
    if(ed==ex)continue;
    if(!u0[w]){
     if(!self(self,w,ed))return false;
     if(v0[w]>u0[v])return false;
     v0[v]=min(v0[v],v0[w]);
    }else v0[v]=min(v0[v],u0[w]);
   }
   return true;
  };
  return dfs(dfs,0,-1)&&clock==n;
 }
 bool nogood(int idx,int type){
  auto [u,v,i,j,k]=e[idx];
  if(type!=1)return false;
  for(int a=0;a<i;a++)if(e[pos[u][a]].t==1){
   int w=nb[u][a];
   if(w==v)return true;
   for(int b=0;b<j;b++)if(nb[v][b]==w&&e[pos[v][b]].t==1)return true;
  }
  return false;
 }
 void decorate(int idx,bool extra){
  if(idx==int(e.size())){
   if(!extra)return;  // At least two ports including the root.
   assignments++;
   if(!check()){print();assert(false);}
   return;
  }
  auto &r=e[idx];
  // Parallel lengths are sorted. When the first is 1, retain 3 and 4.
  bool twice=idx&&e[idx-1].u==r.u&&e[idx-1].v==r.v;
  if(!twice&&!nogood(idx,1)){r.t=1;decorate(idx+1,extra);}
  for(int q=2;q<=3;q++){
   if(twice&&e[idx-1].t>q)continue;
   if(twice&&e[idx-1].t==1&&q==2){r.t=4;decorate(idx+1,true);continue;}
   r.t=q;decorate(idx+1,true);
  }
 }
 void test(){
  if(!valid())return;
  kernels++;
  long long before=assignments;
  decorate(0,false);
  audit::record(n,adj,assignments-before);
 }
 // Row v chooses its future neighbors, reusing or discovering labels.
 void gen(int v,int size){
  if(v==n){test();return;}
  int need=(v?3:2)-deg[v];
  auto sub=[&](auto&& self,int from,int k,int num)->void{
   if(k==0){
    if(num==n||num>v+1)gen(v+1,num);
    return;
   }
   for(int w=from;w<=num&&w<n;w++){
    if(deg[w]==3||adj[v][w]==2)continue;
    // Interchanging equal unfinished columns preserves the assigned prefix.
    if(w>v+1&&w>from&&w<num){
      bool equal=true;
      for(int t=0;t<=v;t++)if(adj[t][w]!=adj[t][w-1])equal=false;
      if(equal)continue;
    }
    int i=deg[v]++,j=deg[w]++;
    nb[v][i]=w;nb[w][j]=v;rev[v][i]=j;rev[w][j]=i;
    pos[v][i]=pos[w][j]=int(e.size());e.push_back({v,w,i,j,0});
    adj[v][w]++;adj[w][v]++;
    self(self,w,k-1,max(num,w+1));
    adj[v][w]--;adj[w][v]--;deg[v]--;deg[w]--;e.pop_back();
   }
  };
  sub(sub,v+1,need,size);
 }
};
int main(){
 init();
 long long total=0;
 for(int b=2;b<=8;b+=2){
  Graph g(b+1);
  g.gen(0,1);
  assert(g.tests==3*g.assignments);
  audit::compare(b+1);
  total+=g.assignments;
  cout<<"cubic vertices "<<b<<", rooted kernels "<<g.kernels
      <<", length assignments "<<g.assignments<<", tests "<<g.tests<<endl;
 }
 cout<<"All "<<total<<" assignments passed."<<endl;
}
