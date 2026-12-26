// Independent incidence test using the same generator as seed5.cpp.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
using namespace std;
constexpr int N=24;
struct Fragment{
    int n=0, arity=0,nbr[N][3]={},rev[N][3]={},deg[N]={};
    int port[4]={};
    
    bool valid(const unsigned*a){
        int steps=0,low[N]={},ord[N]={};
        auto visit=[&](auto&&self,int v,int p)->bool{
            low[v]=ord[v]=++steps;
            for(unsigned z=a[v];z;z&=z-1){
                int u=countr_zero(z);if(u==p)continue;
                if(!ord[u]){
                    if(!self(self,u,v))return false;
                    low[v]=min(low[v],low[u]);
                }else low[v]=min(low[v],ord[u]);
            }
            // A virtual edge between the two terminals is used only for the
            // low-link computation, so every real bridge must separate them.
            if(v==1)low[v]=1;
            return v==0||low[v]<ord[v];
        };
        return visit(visit,0,-1)&&steps==n;
    }
    Fragment(int nn,const unsigned*a){
        n=nn;arity=2;port[0]=0;port[1]=1;
        for(int v=0;v<n;v++)for(unsigned z=a[v]&((1u<<v)-1);z;z&=z-1){
            int u=countr_zero(z);
            int i=deg[u]++,j=deg[v]++;
            nbr[u][i]=v;nbr[v][j]=u;
            rev[u][i]=j;rev[v][j]=i;
        }
        for(int i=0;i<n;i++)assert(deg[i]==(i<2?2:3));
    }
    unsigned adj[N]={};
    using D=array<unsigned char,N>;
    inline static unsigned char good[3][3][256]={};
    int NEED,ends;
    bool search(D domain,unsigned q){
        while(q){
            int v=countr_zero(q);q&=q-1;
            for(int j=0;j<deg[v];j++){
               int u=nbr[v][j], i=rev[v][j];
               int z=domain[u]&good[j][i][domain[v]];
               if(!z)return false;
               if(z!=domain[u])domain[u]=z,q|=1u<<u;
            }
        }
        int best=-1,mm=99;unsigned live=0;
        for(int v=0;v<n;v++){
            int k=popcount(unsigned(domain[v]));
            if(k>1&&k<mm)mm=k,best=v;
            if(!(domain[v]&129))live|=1u<<v;
        }
        while(live){
            int x=countr_zero(live);
            unsigned z=1u<<x,c=live;
            int len=0,twice=0;
            while(z){
               int u=countr_zero(z);
               unsigned m=adj[u]&c;
               if(popcount(m)>2||++len>5||(((1u<<u)&ends)&&popcount(m)>1))return false;
               twice+=popcount(m);
               live&=~(1u<<u);
               z=(z|m)&live;
            }
            unsigned boundary=(c&~live)&ends;
            if(twice>=2*len || (boundary && len>NEED) || boundary==3)return false;
        }
        if(best<0)return true;
        int m=domain[best];
        for(;m;m&=m-1){
           domain[best]=m&-m;
           if(search(domain,1u<<best))return true;
        }
        return false;
    }
    bool solve(int a,int b,int bound,int both=2){
        NEED=bound;ends=both;
        static bool done=false;
        if(!done){
            for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int m=1;m<256;m++)
                for(unsigned a=0;a<8;a++)if(m&(1<<a))for(unsigned z=0;z<8;z++)
                    if(((a>>i)&1)==((z>>j)&1)&&popcount(a)!=popcount(z))good[i][j][m]|=1<<z;
            done=true;
        }
        for(int i=0;i<n;i++)for(int j=0;j<deg[i];j++)adj[i]|=1u<<nbr[i][j];
        D domain;
        domain.fill(255);domain[0]=a;domain[1]=b;
        return search(domain,3u);
    }
};

struct Generator{
 int n;
 unsigned a[N]={};
 int deg[N]={};
 long long leaves=0,nodes=0,valid=0,special=0,missing=0;
 string name(){
    string s(1,char(n+63));
    int v=0,c=0;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
       v=v*2+((a[i]>>j)&1);if(++c==6){s.push_back(char(63+v));v=c=0;}
    }
    if(c)s.push_back(char(63+(v<<(6-c))));
    return s;
 }
 void leaf(){
    
    Fragment h(n,a);
    if(!h.valid(a))return;
    ++valid;
    // A = (0,9), B = (9,0), D = (18,18), F = (6,6).
    // A requires a mixed bit-0 socket on the left and either a
    // saturated or sum-one bit-0 socket on the right. The latter,
    // if mixed, must be a path end with residual capacity >= 2.
    if(!h.solve(14,7,3)){
       ++special;
       cout<<name()<<" missing (0,9)"<<endl;
       if(!h.solve(7,14,3,1)||!h.solve(144,144,2,3)||!h.solve(1,1,5,0)){
          cout<<name()<<" fails four-pair condition"<<endl;exit(2);
       }
    }
    // Probe the additional (0,15) condition separately.
    if(!h.solve(14,224,4)){
       ++missing;
       cout<<name()<<" missing (0,15)"<<endl;
    }
 }
 void rec(int v,int size){
    ++nodes;
    if(v==n){leaves++;leaf();return;}
    int need=(v<2?2:3)-deg[v];
    if(need<0 || need>2&&v!=1)return;
    unsigned used=(1u<<(v+1))-1;
    auto choose=[&](auto&&self,int lo,int t)->void{
       if(size+t<=n){
          auto old=a[v];int d=deg[v];
          for(int i=size;i<size+t;i++){
             a[v]|=1u<<i;deg[v]++;a[i]=1u<<v;deg[i]=1;
          }
          bool ok=true;
          if(v>2 && (a[v]&((1u<<(v-1))-1))==(a[v-1]&((1u<<(v-1))-1))){
             auto diff=a[v]^a[v-1];
             if(diff && (a[v]&(diff&-diff)))ok=false;
          }
          if(ok&& (size+t==n||v+1<size+t))rec(v+1,size+t);
          a[v]=old;deg[v]=d;
       }
       if(!t)return;
       for(int i=lo;i<size;i++){
          if(deg[i]==(i<2?2:3) || (a[v]&a[i]))continue;
          if(i>2&&a[i]==a[i-1]&&i>lo)continue;
          a[i]|=1u<<v;a[v]|=1u<<i;deg[v]++;deg[i]++;
          self(self,i+1,t-1);
          a[i]^=1u<<v;a[v]^=1u<<i;deg[v]--;deg[i]--;
       }
    };
    choose(choose,v+1,need);
 }
};

int main(){
 for(int n=4;n<=20;n+=2){
    Generator g;g.n=n;
    g.rec(0,2);
    cout<<n<<" leaves "<<g.leaves<<" valid "<<g.valid<<" A_missing "<<g.special<<" extra_missing "<<g.missing<<endl;
 }
 cout<<"All ordered eligible seed rows through order twenty satisfy the four-pair test."<<endl;
}
