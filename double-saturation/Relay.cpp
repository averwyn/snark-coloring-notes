// Transfer of two terminal tests. Derived from Both.cpp of ExitCapacity.
// C++20 with GNU unsigned 128-bit integers. Both terminals are labelled.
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
Matrix M[22]={};
B support[3][22]={}, all;
B forwardS[22][3][22]={};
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
int trans[22]={};
vector<int> refinement[5];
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
  if(k<=4){
   int s=8+(1<<(k-1))-2;
   for(int j=0;j<(int)next.size();j++){
    M[s+j]=next[j];refinement[k].push_back(s+j);
    int rev=0;
    for(int z=j,d=1;d<k;d++,z>>=1)rev=rev*2+(z&1);
    trans[s+j]=s+rev;
   }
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
 for(int k=1;k<=7;k++)trans[k]=k;
 for(int k=1;k<22;k++)for(int i=0;i<n;i++){
  for(int j=0;j<n;j++)assert((M[k].r[i]>>j&1)==(M[trans[k]].r[j]>>i&1));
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
    auto f=e[pos[v][j]];
    dom[u]&=forwardS[f.u==v?f.t:trans[f.t]][rev[v][j]][s];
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
 bool invalid(bool marked){
  bool extra=false;
  for(auto [u,v,i,j,t]:e){
    if(t!=1){extra=true;continue;}
    for(int a=0;a<i;a++)if(e[pos[u][a]].t==1)
     for(int b=0;b<j;b++)if(nb[v][b]==nb[u][a]&&e[pos[v][b]].t==1)return true;
  }
  return extra!=marked;
 }

 struct Pair{U a,b;};
 static constexpr U T=2097153;
 static constexpr Pair start={T,2046}, single={Q,3720961};
 static constexpr Pair white[]={{R,0},{Q,57},{0,2047},{0,3991041},{2130945,Q},{Q,2156033}};
 static constexpr Pair black[]={{Full,0},{Q,57},{0,2047},{0,3991041},{Q,3728897},
                               {2130945,2156542},{4126653,2095104}};
 Matrix got{};
 int good[22]{};
 int opposite(int i){
  for(int j=0;j<22;j++)if(S[j].d==3-S[i].d&&S[j].b!=S[i].b&&S[j].a==S[i].a)return j;
  assert(false);return 0;
 }
 bool exact=false;long long leaves=0;
 bool demand(U a,U b){
  for(U todo=b&~image(a,got);todo;todo=b&~image(a,got)){
   if(!a)return false;
   int j=countr_zero(todo);
   tests++;
   fill(dom,dom+n,all);
   dom[0]=mask(2,a);dom[1]=forwardS[1][2][j];
   seen=0;
   if(!fit(popcount(a)<=popcount(M[1].r[j])?0:1,n))return false;
   int l=W[wit[0]].w[2],r=W[wit[1]].w[2];
   assert((a>>l&1)&&(M[1].r[j]>>r&1));
   for(int i=0;i<len;i++){
    if(!exact)good[i]&=permitted(gr[i]);
    assert(good[i]);
   }
   got.r[l]|=M[1].r[r];
   got.r[opposite(l)]|=M[1].r[opposite(r)];
  }
  return true;
 }
 bool step(Pair in,bool marked,bool adjacent=false){
  auto p=marked?black:white;
  int m=marked?(adjacent?7:5):6;
  U a=image(in.a,got),b=image(in.b,got);
  for(int i=0;i<m;i++)if(!(p[i].a&~a)&&!(p[i].b&~b))return true;
  for(int i=0;i<m;i++)if(demand(in.a,p[i].a)&&demand(in.b,p[i].b))return true;

  return false;
 }

 bool alltests(bool marked,bool adjacent){
  got={};
  if(!step(start,marked,adjacent))return false;
  for(auto p:white)if(!step(p,marked))return false;
  for(auto p:black)if(!step(p,true))return false;
  return step(single,true);
 }
 void refine(bool adjacent){
  leaves++;
  for(auto &f:e)if(f.t>1&&f.t<=4){
   int old=f.t;
   for(int z:refinement[old]){
    f.t=z;
    if(!alltests(true,adjacent))refine(adjacent);
   }
   f.t=old;
   return;
  }
  print();assert(false);
 }
 void certify(bool marked){
  count++;
  int chosen[22]={},save[22];
  for(int i=0;i<len;i++){
   auto g=gr[i];U m=g.alt;
   if(marked){
    if(g.dbl?(m&28):(m&6))m&=g.dbl?28:6;
    chosen[i]=countr_zero(m);
   }else if(g.dbl)return;
   setlabel(g,chosen[i]);
  }
  if(invalid(marked))return;
  if(marked)for(int i=0;i<len;i++)if(chosen[i]&&(gr[i].alt&1)){
   setlabel(gr[i],0);
   if(invalid(true))setlabel(gr[i],chosen[i]);else chosen[i]=0;
  }
  got={};
  bool adjacent=false;
  for(int i=0;i<len;i++){
   good[i]=save[i]=gr[i].alt;
   auto f=e[gr[i].edge];
   if(f.u==0&&f.v==1&&f.t==1){
    adjacent=true;
    good[i]&=gr[i].dbl?3:1;
   }
  }
  if(!alltests(marked,adjacent)){
   assert(marked);
   exact=true;
   for(int i=0;i<len;i++)good[i]=1<<chosen[i];
   refine(adjacent);
   exact=false;
  }
  if(!marked)return;
  for(int i=0;i<len;i++)assert(good[i]>>chosen[i]&1);
  for(int i=0;i<len;i++)if(save[i]!=good[i]){
   int keep=good[i],after[22];
   copy(good,good+len,after);
   gr[i].alt=save[i]&~keep;
   certify(true);
   copy(after,after+len,good);
   gr[i].alt=keep;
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
  order[1]=1;list(list,0,2,3);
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
  certify(false);certify(true);
  assignments=count;
 }
 // Row v chooses its future neighbors, reusing or discovering labels.
 void gen(int v,int size){
  if(v==n){test();return;}
  int need=(v>=2?3:2)-deg[v];
  auto sub=[&](auto&& self,int from,int k,int num)->void{
   if(k==0){
    if(num==n||num>v+1)gen(v+1,num);
    return;
   }
   for(int w=from;w<=num&&w<n;w++){
    if(deg[w]==(w<2?2:3)||adj[v][w]==2)continue;
    // Interchanging equal unfinished columns preserves the assigned prefix.
    if(w>2&&w>v+1&&w>from&&w<num){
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
 int limit=argc>=2?stoi(argv[1]):8;
 int workers=argc>=3?stoi(argv[2]):4;
 assert(limit>=0&&limit<=12&&limit%2==0&&workers>0&&workers<=32);
 long long total=0;
 for(int b=argc>=4?stoi(argv[3]):0;b<=limit;b+=2){
  assert(b>=0&&b%2==0);Graph g(b+2);
  set<Graph::Key> codes;vector<Graph> jobs;
  g.codes=&codes;g.jobs=&jobs;g.gen(0,2);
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
  for(auto &r:jobs){g.assignments+=r.assignments;g.tests+=r.tests;g.leaves+=r.leaves;}
  total+=g.assignments;
  cout<<"Certification calls "<<g.assignments<<", individual trials "<<g.tests<<", refinements "<<g.leaves<<endl;
 }
 cout<<"All cases passed in "<<total<<" certification calls."<<endl;
}
#endif

