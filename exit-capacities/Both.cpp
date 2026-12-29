// Trial 0 and joint trials 2,7 for Y. Derived from cover.cpp and order18.cpp
// of Prescribed Exits. The target bounds on subdivided positions are 6,4.
// Each trial is verified at the root and on every represented chain.
// C++20, GNU 128-bit unsigned integers, assertions enabled.
#ifdef NDEBUG
#error This checker needs assertions
#endif
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
#include <array>
#include <set>
#include <thread>
#include <atomic>
#include <numeric>

using namespace std;
using U=unsigned;
using B=__uint128_t;
constexpr U Full=(1u<<22)-1,P=3995577, Q=2097150,R=4122429;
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
 // Common chain lower bounds for P and R in arbitrary order.
 vector<Matrix> prev{M[1]};
 for(int k=2;k<=7;k++){
  for(auto &x:M[k].r)x=Full;
  vector<Matrix> next;
  for(auto &h:prev)for(U a:{P,R}){
   Matrix z{};
   for(int i=0;i<n;i++){
    z.r[i]=image(out(h.r[i],a),M[1]);
    M[k].r[i]&=z.r[i];
   }
   next.push_back(z);
  }
  prev.swap(next);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)
   assert((M[k].r[i]>>j&1)==(M[k].r[j]>>i&1));
 }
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
constexpr int N=15;
struct Edge{int u,v,i,j,t;};
struct Graph{
 int n;
 int deg[N]={},adj[N][N]={};
 vector<Edge> e;
 int nb[N][3]={},rev[N][3]={},pos[N][3]={};
 B dom[N]{};
 U seen=0;
 long long kernels=0,assignments=0,tests=0;
 explicit Graph(int nv):n(nv){}
 int wit[N]={};
 bool fit(int v,int left){
  // dom[v] is the set of legal words compatible with all chosen neighbors.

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
   wit[v]=z;if(left==1){rollback();return true;}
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
 // One group is one single or one parallel pair.
 struct Group{int edge,alt;bool dbl;};
 Group gr[22];int len=0; long long count=0;
 static constexpr int pairs[5][2]={{1,3},{1,4},{2,2},{2,3},{3,3}};
 void setlabel(Group g,int k){
  if(g.dbl){
   e[g.edge].t=pairs[k][0];e[g.edge+1].t=pairs[k][1];
  }else e[g.edge].t=k+1;
 }
 bool accepts(int i,int t){
  auto [u,v,a,b,h]=e[i];
  return (M[t].r[W[wit[u]].w[a]]>>W[wit[v]].w[b])&1;
 }
 int permitted(Group g){
  int yes=0;
  for(U z=g.alt;z;z&=z-1){
   int k=countr_zero(z);
   if(g.dbl?(accepts(g.edge,pairs[k][0])&&accepts(g.edge+1,pairs[k][1])):accepts(g.edge,k+1))yes|=1<<k;
  }
  return yes;
 }
 bool invalid(){
  bool extra=false;
  for(auto [u,v,i,j,t]:e){
    if(t!=1){extra=true;continue;}
    for(int a=0;a<i;a++)if(e[pos[u][a]].t==1)
     for(int b=0;b<j;b++)if(nb[v][b]==nb[u][a]&&e[pos[v][b]].t==1)return true;
  }
  return !extra;
 }
struct Finder{
 Graph& g;
 int budget,round=0;
 U rnd=90128531;
 U random_word(){rnd^=rnd<<13;rnd^=rnd>>17;rnd^=rnd<<5;return rnd;}
 bool fit(int v,int left){
  if(--budget<=0)return false;
  // g.dom[v] is the set of legal words compatible with all chosen neighbors.

  g.seen|=1u<<v;
  auto rollback=[&](){g.seen&=~(1u<<v);};
  int ixs[3],m=0;
  B save[3];
  for(int t=0;t<g.deg[v];t++){
   int j=g.nb[v][t];if(g.seen>>j&1)continue;
   ixs[m]=t;save[m++]=g.dom[j];
  }
  B w=g.dom[v];
  while(w&&budget>0){
   B cand=w;
   if(round&&w>>2){
    cand=w&(~B(0)<<(random_word()%74));
    if(!cand)cand=w;
    if((w&3)&&(random_word()&3))cand=w;
   }
   auto lo=(unsigned long long)cand;
   int z=lo?countr_zero(lo):64+countr_zero((unsigned long long)(cand>>64));
   w&=~(B(1)<<z);
   g.wit[v]=z;if(left==1){rollback();return true;}
   int best=-1, cnt=100;
   bool valid=true;
   for(int t=0;t<m;t++){
    int j=ixs[t],u=g.nb[v][j];
    int s=W[z].w[j];
    g.dom[u]&=forwardS[g.e[g.pos[v][j]].t][g.rev[v][j]][s];
    if(!g.dom[u]){valid=false;break;}
   }
   if(valid){
    for(int u=0;u<g.n;u++)if(!(g.seen>>u&1)){
     int c=popcount((unsigned long long)g.dom[u])+popcount((unsigned long long)(g.dom[u]>>64));
     if(c<cnt)cnt=c,best=u;
    }
    if(fit(best,left-1)){rollback();return true;}
   }
   for(int t=0;t<m;t++)g.dom[g.nb[v][ixs[t]]]=save[t];
  }
  rollback();return false;
 }
 bool solve(int i){
  g.tests++;
  for(round=0;round<40;round++){
   fill(g.dom,g.dom+g.n,all);
   g.dom[0]=forwardS[1][2][i];
   g.seen=0;budget=(round<5?75:350);
   if(fit(0,g.n))return true;
  }
  g.tests--;return g.solve(i);
 }
};
 void cert(int trial){
  count++;
  if(n>=13){
   int bound=19-n, lo=0;
   for(int i=0;i<len;i++){
    auto [a,r,t]=gr[i];
    lo+=t?(r&3?1:2):(r&1?0:1);
   }
   if(lo>bound)return;
   if(lo==bound){
    int prev[22];
    for(int i=0;i<len;i++){
      auto &g=gr[i];prev[i]=g.alt;
      int light=g.dbl?3:1;
      if(g.alt&light)g.alt&=light;
    }
    solve_group(trial);
    for(int i=0;i<len;i++)gr[i].alt=prev[i];
    return;
   }
  }
  solve_group(trial);
 }
 void solve_group(int trial){
  // If possible, choose an alternative avoiding all direct edges.
  // If even this creates a triangle, every alternative is excluded.
  int chosen[22]={};
  for(int i=0;i<len;i++){
   auto &g=gr[i];U m=g.alt;
   if(g.dbl?(m&28):(m&6))m&=g.dbl?28:6;
   chosen[i]=countr_zero(m);setlabel(g,chosen[i]);
  }
  if(invalid())return;
  // Prefer a legal instance close to all-direct.
  for(int i=0;i<len;i++)if(chosen[i]&&(gr[i].alt&1)){
   setlabel(gr[i],0);
   if(invalid())setlabel(gr[i],chosen[i]);
   else chosen[i]=0;
  }
  Finder f{*this};
  if(!f.solve(trial)){print();assert(false);}
  assert((M[1].r[trial]>>W[wit[0]].w[2])&1);
  int ok[22],save[22];
  for(int i=0;i<len;i++){
   save[i]=gr[i].alt;
   ok[i]=permitted(gr[i]);
   assert(ok[i]>>chosen[i]&1);
  }
  if(trial==2){
   if(!(M[1].r[7]>>W[wit[0]].w[2]&1)){
    if(!f.solve(7)){print();assert(false);}
    for(int i=0;i<len;i++){
      ok[i]&=permitted(gr[i]);
      assert(ok[i]>>chosen[i]&1);
    }
   }
   assert(M[1].r[7]>>W[wit[0]].w[2]&1);
  }
  for(int i=0;i<len;i++)if(save[i]!=ok[i]){
   gr[i].alt=save[i]&~ok[i];
   cert(trial);
   gr[i].alt=ok[i];
  }
  for(int i=0;i<len;i++)gr[i].alt=save[i];
 }
 // Canonical adjacency code among discovery orders starting at the root.
 // Only a fully realised relabelling can identify two kernels.
 using Key=array<unsigned long long,4>;
 Key canon(){
  Key best; best.fill(~0ull);
  int order[N]={0};
  auto list=[&](auto&& self,int i,int sz,U used)->void{
    if(sz==n){
      Key h{};int off=0;
      for(int j=0;j<n;j++)for(int t=0;t<j;t++){
        h[off/32]|=(unsigned long long)(adj[order[j]][order[t]])<<(2*(off%32));
        off++;
      }
      best=min(h,best);return;
    }
    assert(i<sz);
    int u=order[i];
    int old=sz;
    for(int k=0;k<deg[u];k++){
      int z=nb[u][k];
      if(!(used>>z&1)){order[sz++]=z;used|=1u<<z;}
    }
    self(self,i+1,sz,used);
    assert(sz-old<=2);
    if(sz-old==2){swap(order[old],order[old+1]);self(self,i+1,sz,used);}
  };
  list(list,0,1,1);
  assert(best[0]!=~0ull);return best;
 }
 set<Key> *codes=nullptr;
 vector<Graph> *jobs=nullptr;
 void test(){
  if(!valid())return;
  kernels++;
  if(codes->insert(canon()).second)jobs->push_back(*this);
 }
 void process(){
  for(int i=0;i<int(e.size());i++){
    auto &f=e[i];bool twice=adj[f.u][f.v]==2;
    assert(!twice||(i+1<int(e.size())&&e[i+1].u==f.u&&e[i+1].v==f.v));
    gr[len++]={i,twice?31:7,twice};
    if(twice)i++;
  }
  assert(M[1].r[2]==((1u<<0)|(1u<<10)));
  assert(M[1].r[7]==((1u<<0)|(1u<<5)));
  cert(2);cert(0);
  assignments=count;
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
#ifndef KERNEL_LIBRARY
int main(int argc,char**argv){
 init();
 int limit=argc>=2?stoi(argv[1]):14;
 int workers=argc>=3?stoi(argv[2]):4;
 assert(limit>=2&&limit<=14&&limit%2==0&&workers>0&&workers<=32);
 long long total=0;
 for(int b=argc>=4?stoi(argv[3]):2;b<=limit;b+=2){
  assert(b>=2&&b%2==0);Graph g(b+1);
  set<Graph::Key> codes;vector<Graph> jobs;
  g.codes=&codes;g.jobs=&jobs;g.gen(0,1);
  cout<<"b="<<b<<", discovery kernels "<<g.kernels<<", representatives "<<jobs.size()<<endl;
  atomic<int> index=0;
  auto work=[&](){
   while(true){
    int i=index++;
    if(i>=int(jobs.size()))return;
    jobs[i].process();
   }
  };
  vector<thread> pool;
  for(int i=1;i<workers;i++)pool.emplace_back(work);
  work();
  for(auto &t:pool)t.join();
  for(auto &r:jobs){g.assignments+=r.assignments;g.tests+=r.tests;}
  total+=g.assignments;
  cout<<"Certification calls "<<g.assignments<<", individual trials "<<g.tests<<endl;
 }
 cout<<"All cases passed in "<<total<<" certification calls."<<endl;
}
#endif
