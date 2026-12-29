// Cubic multigraphs with a distinguished subdivided edge.
// Enumerate path relations and use intersections to certify whole families.
// Requires GNU C++20, 128-bit integer support and assertions.
#include <cstdint>
#include <array>
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
#include <tuple>
using namespace std;
#ifdef NDEBUG
#error Assertions must remain enabled.
#endif
using U=unsigned;
constexpr U P=3995577, S=2063358, FULL=(1u<<22)-1;
struct R{
 U r[22]={};
 int count()const{int n=0;for(auto q:r)n+=popcount(q);return n;}
 U image(U x)const{U z=0;for(;x;x&=x-1)z|=r[countr_zero(x)];return z;}
 R tr()const{
  R b;for(int i=0;i<22;i++)for(U q=r[i];q;q&=q-1)b.r[countr_zero(q)]|=1u<<i;
  return b;
 }
 bool in(const R&b)const{
  for(int i=0;i<22;i++)if(r[i]&~b.r[i])return false;
  return true;
 }
 bool hits(const R&b)const{
  for(int i=0;i<22;i++)if(r[i]&b.r[i])return true;
  return false;
 }
 R operator*(const R&b)const{
  R c;for(int i=0;i<22;i++)c.r[i]=b.image(r[i]);return c;
 }
};
R M;
struct St{int b,d,h;};
St st[22];
int flip[22];
vector<array<int,3>> words;
void init(){
 int z=0;
 for(int b=0;b<=1;b++)for(int d=b;d<=b+2;d++)for(int h=0;h<(d%3?5:1);h++)st[z++]={b,d,h};
 assert(z==22);
 for(int i=0;i<22;i++){
  auto [a,d,h]=st[i];flip[i]=-1;
  for(int j=0;j<22;j++){
   auto [b,e,k]=st[j];
   if(a+b==1&&d+e==3&&h==k)flip[i]=j;
   if(a==b&&d!=e&&(!(d*e%3)||h+k>=5))M.r[i]|=1u<<j;
   for(int l=0;l<22;l++){
    auto [c,f,t]=st[l];
    if(d==e&&e==f&&d==a+b+c&&(!(d%3)||(h+k+t==4&&!min({h,k,t}))))words.push_back({i,j,l});
   }
  }
  assert(flip[i]>=0);
 }
 assert(words.size()==74&&M.image(S)==P);
}
constexpr U N=4122429, T=2097153, Q=FULL^T;
R B(U x){
 R y;for(auto [i,j,k]:words)if(x>>k&1)y.r[i]|=1u<<j;
 return y;
}
R path(string s){
 R z=M;
 for(char a:s)z=z*B(a=='P'?P:N)*M;
 return z;
}
R root(string s,U x){
 auto a=s.find('r');return path(s.substr(0,a))*B(x)*path(s.substr(a+1));
}
vector<string> seq(int length){
 vector<string> v={""};
 for(int i=0;i<length;i++){
    vector<string> w;
    for(string x:v)for(char c:string("PN"))w.push_back(x+c);
    v=w;
 }
 return v;
}
vector<string> marked(int k){
 vector<string> v;
 for(string x:seq(k))for(int i=0;i<=k;i++)v.push_back(x.substr(0,i)+"r"+x.substr(i));
 return v;
}
vector<U> events;
vector<R> trials[2];
// Q tests a mixed exit. Each other event also allows a saturated exit.
void paths(){
 events.push_back(Q);
 for(auto v:vector<vector<int>>{{5,10},{4,5},{9,10}}){
    U e=T;
    for(int i:v)e|=(1u<<i)|(1u<<flip[i]);
    events.push_back(e);
 }
 for(string s:seq(3))assert(path("PPP").in(path(s)));
 for(string s:seq(4))assert(path("PP").in(path(s)));
 for(string s:marked(3))for(int i=0;i<4;i++){
    bool ok=false;
    for(string w:marked(1))for(int j=0;j<4;j++)
        if((i==0)==(j==0)&&root(w,events[j]).in(root(s,events[i])))ok=true;
    if(!ok)for(string w:marked(2))for(int j=0;j<4;j++)
        if((i==0)==(j==0)&&root(w,events[j]).in(root(s,events[i])))ok=true;
    assert(ok);
 }
 for(int k=0;k<=2;k++)for(string s:marked(k))for(U e:events){
    R z=root(s,e);
    auto &L=trials[k>0];
    if(any_of(L.begin(),L.end(),[&](const R&t){return t.in(z);}))continue;
    erase_if(L,[&](const R&t){return z.in(t);}); L.push_back(z);
 }
 for(int k=3;k<=5;k++)for(string s:seq(k))for(U e:{T,Q}){
    R z=B(e)*path(s);
    bool ok=false;
    for(int i=0;i<22;i++)if(z.r[i]>>i&1)ok=true;
    assert(ok);
 }
 cout<<"Path and cycle reductions checked. Root trials "<<trials[0].size()<<" + "<<trials[1].size()<<endl;
}
using V=unsigned __int128;
int first(V x){return (uint64_t)x?countr_zero((uint64_t)x):64+countr_zero((uint64_t)(x>>64));}
constexpr int K=12,L=3*K/2;
struct Table{V span[3][22]={};};
Table maskFor(const R&r){
 Table z;
 for(int p=0;p<3;p++)for(int i=0;i<22;i++)for(int j=0;j<74;j++)
    if(r.r[i]>>words[j][p]&1)z.span[p][i]|=V(1)<<j;
 return z;
}
R assoc[512];
constexpr int all=255;
const string names[8]={"","P","N","PP","PN","NP","NN","PPP"};
struct Edge {int u,v,p,q;};
Edge edge[L];
int n,m,deg[K];
int group[L];
using Bounds=array<V,K>;
long long calls,nodes,solved,graphs,expanded;
struct Arc {int b,p,q,k;};
Arc arcs[K][3];
// Precompute relational images by eight-word chunks, in each orientation.
struct Filter{
 V mask[3][3][10][256];
 void fillfrom(const R&r){
   Table t=maskFor(r);
   for(int p=0;p<3;p++)for(int q=0;q<3;q++)for(int b=0;b<10;b++){
      auto h=mask[p][q][b];h[0]=0;
      for(int i=1;i<256;i++){
         int j=8*b+countr_zero((U)i);h[i]=h[i&(i-1)];
         if(j<74)h[i]|=t.span[q][words[j][p]];
      }
   }
 }
 V image(int p,int q,V s)const{
    auto h=mask[p][q];
    if(!(s&(s-1))){
       int i=first(s);return h[i/8][1u<<(i%8)];
    }
    uint64_t a=s, b=s>>64;
    return h[0][a&255]|h[1][(a>>8)&255]|h[2][(a>>16)&255]|h[3][(a>>24)&255]|
       h[4][(a>>32)&255]|h[5][(a>>40)&255]|h[6][(a>>48)&255]|h[7][a>>56]|
       h[8][b&255]|h[9][b>>8];
 }
};
Filter *cache[1024]={};
Filter* filt(int i){
 if(!cache[i]){
    auto r=assoc[i>>1];
    auto z=new Filter;
    z->fillfrom(i%2?r.tr():r);
    cache[i]=z;
 }
 return cache[i];
}
Filter *live[2*L];
int weight(V v){return popcount((uint64_t)v)+popcount((uint64_t)(v>>64));}
bool possible(Bounds &d,U todo){
 while(todo){
   int i=countr_zero(todo);todo&=todo-1;
   for(auto [b,p,q,k]:arcs[i]){
      V t=d[b]&live[k]->image(p,q,d[i]);
      if(!t)return false;
      if(t!=d[b]){todo|=1u<<b;d[b]=t;}
   }
 }
 int at=-1,lim=75;
 for(int v=0;v<n;v++){
    int h=weight(d[v]);
    if(h>1&&h<lim)at=v,lim=h;
 }
 if(at<0)return true;
 for(V z=d[at];z;z&=z-1){
    auto nd=d;nd[at]=z&-z;
    if(possible(nd,1u<<at))return true;
 }
 return false;
}
bool check(int j){
 calls++;
 live[0]=filt(2*j);live[1]=filt(2*j+1);
 Bounds d;d.fill((V(1)<<74)-1);d[0]=(V(1)<<37)-1;
 return possible(d,(1u<<n)-1);
}
// Reject only when all parameter choices at a search node violate a graph condition.
bool impossible(bool extra){
 int forced[K][K]={};
 bool input=extra;
 for(int k=1;k<m;k++){
   auto [a,b,p,q]=edge[k];
   if(group[k]&~1)input=true;
   if(group[k]==1)forced[a][b]++;
 }
 if(!input)return true;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(forced[i][j]){
    if(forced[i][j]>1||(!extra&&i==0&&j==1))return true;
    for(int t=j+1;t<n;t++)if(forced[i][t]&&forced[j][t])return true;
 }
 for(int k=1;k<m;k++){
    auto [a,b,p,q]=edge[k];
    if(!(group[k]&~6)&&forced[a][b])return true;
 }
 return false;
}
// Split the family only for trials unresolved by its common lower bound.
void certify(int extra,uint64_t left){
 nodes++;
 if(impossible(extra))return;
 for(int k=1;k<m;k++){live[2*k]=filt(2*group[k]);live[2*k+1]=filt(2*group[k]+1);}
 uint64_t keep=0;
 for(uint64_t f=left;f;f&=f-1){
    int j=countr_zero(f);if(!check(256+64*extra+j))keep|=1ULL<<j;
 }
 if(!keep){solved++;return;}
 int at=0,score=1;
 for(int k=1;k<m;k++){
    int t=popcount((U)group[k]);
    if(t>score)at=k,score=t;
 }
 if(!at){
    cout<<"Uncertified "<<n<<" extra "<<extra<<" pending "<<keep<<" edges";
    for(int i=0;i<m;i++)cout<<" "<<edge[i].u<<"-"<<edge[i].v<<"."<<group[i];
    cout<<endl;exit(2);
 }
 int init=group[at];
 int part=init==255? (1+8+16+32+64):
          init==121?1:init==134?6:init==120?24:init&-init;
 assert(part&&(part&init)==part&&part!=init);
 group[at]=part;certify(extra,keep);
 group[at]=init^part;certify(extra,keep);
 group[at]=init;
}
void visit(){
 expanded++;
 for(int a=0;a<m;a++){
    int reached=1,prev=0;
    while(reached!=prev){
        prev=reached;
        for(int i=0;i<m;i++)if(i!=a){
           int x=(1<<edge[i].u)|(1<<edge[i].v);
           if(x&reached)reached|=x;
        }
    }
    if(popcount((U)reached)<n)return;
 }
 graphs++;
 for(int k=0;k<m;k++){
    auto [a,b,p,q]=edge[k];arcs[a][p]={b,p,q,2*k};arcs[b][q]={a,q,p,2*k+1};
 }
 for(int i=1;i<m;i++)group[i]=all;
 for(int extra=0;extra<2;extra++)certify(extra,(1ULL<<trials[extra].size())-1);
}
// Process neighbors in increasing order, reusing labels or introducing the next one.
void build(int v,int start,int seen){
 if(v==n){visit();return;}
 if(deg[v]==3){build(v+1,v+2,seen);return;}
 if(v==seen)return;
 for(int w=start;w<=min(seen,n-1);w++){
   if(deg[w]==3)continue;
   edge[m++]={v,w,deg[v]++,deg[w]++};
   build(v,w,max(seen,w+1));
   m--;deg[v]--;deg[w]--;
 }
}
int main(int argc,char**argv){
 init();paths();
 stable_sort(words.begin(),words.end(),[](auto a,auto b){return st[a[0]].b<st[b[0]].b;});
 for(int i=0;i<74;i++)assert(st[words[i][0]].b==int(i>=37));
 for(int i=1;i<=255;i++){
    R a;fill(a.r,a.r+22,FULL);
    for(int j=0;j<8;j++)if(i>>j&1){
       auto v=path(names[j]);
       for(int q=0;q<22;q++)a.r[q]&=v.r[q];
    }
    assoc[i]=a;
 }
 assert(trials[1].size()<64);for(int h=0;h<2;h++)for(int j=0;j<int(trials[h].size());j++)assoc[256+h*64+j]=trials[h][j];
 int top=argc>1?stoi(argv[1]):8;
 assert(top<=K);
 for(n=2;n<=top;n+=2){
   graphs=nodes=calls=solved=expanded=0;
   edge[0]={0,1,0,0};m=1;deg[0]=deg[1]=1;
   build(0,1,2);
   cout<<"Cubic vertices "<<n<<" leaves "<<expanded<<" bridgeless "<<graphs<<" tree nodes "<<nodes<<" searches "<<calls<<" positive groups "<<solved<<endl;
 }
}
