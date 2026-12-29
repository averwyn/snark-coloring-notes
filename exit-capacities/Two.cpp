// Rooted triangle-free bridgeless subcubic graphs. No external files.
// Bit search, independently of word or frame tables. Assertions required.
#include <array>
#include <bit>
#include <cassert>
#include <algorithm>
#include <iostream>
#include <vector>
#include <string>
#ifdef NDEBUG
#error Enable assertions.
#endif
using namespace std;
constexpr int MAXN=20;
using U=unsigned;
using D=array<unsigned,MAXN>;
U allowed[3][3][256];
int n;
using Count=unsigned long long;
Count generated,rooted,patterns,negative;
U g[MAXN];
int pos[MAXN][MAXN];
int port[MAXN],deg[MAXN],pcount;
void init(){
 for(int a=0;a<3;a++)for(int b=0;b<3;b++)
  for(int d=1;d<256;d++)
   for(U x=0;x<8;x++)if(d>>x&1)for(U y=0;y<8;y++)
    if(!(((x>>a)^(y>>b))&1)&&popcount(x)!=popcount(y))
     allowed[a][b][d]|=1u<<y;
}

struct Solver {
 int target; // exit sum with its free bit zero
 int need;   // required outward capacity, zero for saturation
 int input;  // -1 means require the more expensive choice at every port
 bool budget(D&d){
    U live=0;
    for(int v=0;v<n;v++)if(!(d[v]&129u))live|=1u<<v;
    while(live){
       U z=live&-live,orig=live;
       int cnt=0,twice=0,cost=0;
       while(z){
          int u=countr_zero(z);live &= ~(1u<<u);
          U adj=g[u]&orig;
          int h=popcount(adj);twice+=h;
          if(h>2||++cnt>5)return false;
          if(!u){
             if(need&&h>=2)return false;
             cost+=need;
          }else if(deg[u]==2){
             if(h>=2)return false;
             int charge=2;
             if(input>=0){
                for(U q=d[u];q;q&=q-1){
                    int w=countr_zero(q);
                    bool minority=(w>>2)==2-popcount((U)w);
                    bool isN=(input>>port[u])&1;
                    if(minority!=isN){charge=1;break;}
                }
             }
             cost+=charge;
          }
          if(cost+cnt>5)return false;
          z=(z|adj)&live;
       }
       if(twice>=2*cnt)return false;
    }
    return true;
 }
 bool search(D d,U todo){
    while(todo){
       int v=countr_zero(todo);todo&=todo-1;
       for(U h=g[v];h;h&=h-1){
          int u=countr_zero(h);
          U z=d[u]&allowed[pos[v][u]][pos[u][v]][d[v]];
          if(!z)return false;
          if(z!=d[u]){d[u]=z;todo|=1u<<u;}
       }
    }
    if(!budget(d))return false;
    int best=-1,cnt=10;
    for(int v=0;v<n;v++){
       int t=popcount(d[v]);
       if(t>1&&t<cnt)cnt=t,best=v;
    }
    if(best==-1)return true;
    U a=d[best];
    for(U t:{a&129u,a&126u})for(;t;t&=t-1){
       d[best]=t&-t;
       if(search(d,1u<<best))return true;
    }
    return false;
 }
 bool run(){
    D d;d.fill(255u);d[0]=0;
    for(U w=0;w<4;w++)if(popcount(w)==target)d[0]|=1u<<w;
    return search(d,1u);
 }
};
struct Result{int n,p;U g[MAXN];int col[MAXN];};
vector<Result> reps;
bool equivalent(const Result &b,int mask){
 if(n!=b.n||pcount!=b.p)return false;
 int image[MAXN]={};
 auto rec=[&](auto&&self,int v,U used)->bool{
    if(v==n)return true;
    int color=v==0?0:deg[v]==3?1:2+(mask>>port[v]&1);
    for(int y=0;y<n;y++)if(!(used>>y&1)&&b.col[y]==color){
       bool good=true;
       for(int j=0;j<v;j++)if(((g[v]>>j)^(b.g[y]>>image[j]))&1){good=false;break;}
       if(good){image[v]=y;if(self(self,v+1,used|(1u<<y)))return true;}
    }
    return false;
 };
 return rec(rec,0,0);
}
void record(int mask){
 negative++;
 for(auto&b:reps)if(equivalent(b,mask))return;
 Result b{};b.n=n;b.p=pcount;
 for(int i=0;i<n;i++){
    b.g[i]=g[i];b.col[i]=i==0?0:deg[i]==3?1:2+(mask>>port[i]&1);
 }
 reps.push_back(b);
 cout<<"Example "<<reps.size()<<" n="<<n<<" colors ";
 for(int i=0;i<n;i++)cout<<"r-PN"[b.col[i]];
 cout<<" edges";
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(g[i]>>j&1)cout<<" "<<i<<"-"<<j;
 cout<<" capacities";
 for(int z=1;z<=2;z++){
   int h=4;
   for(;h>=0;h--)if(Solver{z,h,mask}.run())break;
   cout<<" "<<h;
 }
 cout<<endl;
}
void leaf(){
 generated++;
 pcount=0;
 for(int i=0;i<n;i++){
    deg[i]=popcount(g[i]);assert(deg[i]==2||deg[i]==3);
    if(i&&deg[i]==2)port[i]=pcount++;
    int j=0;
    for(U v=g[i];v;v&=v-1)pos[i][countr_zero(v)]=j++;
 }
 if(!pcount)return;
 for(int i=0;i<n;i++)for(U a=g[i]&((1u<<i)-1);a;a&=a-1){
   int j=countr_zero(a);
   U seen=1u,q=1u;
   while(q){
      int x=countr_zero(q);q&=q-1;U h=g[x];
      if(x==i)h^=1u<<j;if(x==j)h^=1u<<i;
      q|=h&~seen;seen|=h;
   }
   if(popcount(seen)<n)return;
 }
 rooted++;patterns+=1u<<pcount;
 if(Solver{0,0,-1}.run())return;
 for(int x=0;x<(1<<pcount);x++)if(!Solver{0,0,x}.run())record(x);
}
void gen(int v,int seen,int k){
 if(k>2||k+n-v<2)return; if(v==n){leaf();return;}
 int have=popcount(g[v]),nports=k;
 for(int deg0=max(have,2);deg0<=(v?3:2);deg0++){
   auto choose=[&](auto&&self,int at,int k)->void{
     if(seen+k<=n){
       U old=g[v];
       for(int x=seen;x<seen+k;x++){g[v]|=1u<<x;g[x]=1u<<v;}
       bool ok=(seen+k==n||seen+k>v+1);
       if(v>1&&(g[v]&((1u<<(v-1))-1))==(g[v-1]&((1u<<(v-1))-1))){
         U diff=g[v]^g[v-1];
         if(diff&&(g[v]&(diff&-diff)))ok=false;
       }
       if(ok)gen(v+1,seen+k,nports+(deg0==2));
       g[v]=old;
       for(int x=seen;x<seen+k;x++)g[x]=0;
     }
     if(!k)return;
     for(int i=at;i<seen;i++){
        if(popcount(g[i])==3||(g[v]&g[i]))continue;
        if(i>at&&g[i]==g[i-1])continue;
        g[v]|=1u<<i;g[i]|=1u<<v;
        self(self,i+1,k-1);
        g[v]^=1u<<i;g[i]^=1u<<v;
     }
   };
   choose(choose,v+1,deg0-have);
 }
}
int main(int argc,char**argv){
    init();int end=argc>1?stoi(argv[1]):18;
    assert(end>=4&&end<=MAXN);
    for(n=4;n<=end;n+=2){
        generated=rooted=patterns=negative=0;
        gen(0,1,0);
        cout<<"n "<<n<<" leaves "<<generated<<" eligible "<<rooted<<" weighted "<<patterns
         <<" without saturation "<<negative<<" cumulative isomorphism classes "<<reps.size()<<endl;
    }
}

