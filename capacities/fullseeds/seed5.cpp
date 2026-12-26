// Exhaustive two-pole enumeration for the order-18 seed lemma, C++20.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
using u32=unsigned;
#ifndef LIMIT
#define LIMIT 5
#endif
constexpr int L=LIMIT,W=1+2*L, NQ=2*W;
static_assert(L>=4 && L<=7);
constexpr int N=32;
#include <chrono>
struct R{
  unsigned row[NQ]={};
  bool operator<(const R&o)const{return lexicographical_compare(row,row+NQ,o.row,o.row+NQ);}
  bool in(const R&o)const{
    for(int i=0;i<NQ;i++)if(row[i]&~o.row[i])return false;
    return true;
  }
  bool closes()const{for(int i=0;i<NQ;i++)if(row[i]>>i&1)return true;return false;}
  R times(const R&o)const{
    R x;
    for(int i=0;i<NQ;i++)for(unsigned b=row[i];b;b&=b-1)x.row[i]|=o.row[countr_zero(b)];
    return x;
  }
  int count()const{
    int m=0;for(int i=0;i<NQ;i++)m+=popcount(row[i]);return m;
  }
};
int encode(int x,int len){
    return (x>>5)*W+((x&7)?1+(((x>>3)&3)-1)*L+len-1:0);
}
int decode(int i){
    if(i%W==0)return i?56:0;
    int l=(i%W-1)%L+1, d=(i%W-1)/L+1;
    return (i/W)*32 + d*8 + l;
}
void apply(R&r,int x,int y,bool tied){
    for(int i=0;i<NQ;i++){
       int z=decode(i);
       if((x^z)&32 || (x>>3)==(z>>3))continue;
       int a=z&7,b=x&7,c=y&7;
       if(a+b>L)continue;
       if(tied)c+=a;
       assert(c<=L);
       if(!c)r.row[i]|=1u<<encode(y,0);
       else for(;c<=L;c++)r.row[i]|=1u<<encode(y,c);
    }
}
struct Item{bool ok;R r;string name;};
bool operator<(const Item&a,const Item&b){
  return pair(a.ok,a.r)<pair(b.ok,b.r);
}
vector<Item> small;
bool offer(Item v){
   for(auto& t:small)if(t.ok==v.ok && t.r.in(v.r))return false;
   for(int j=0;j<small.size();j++)if(small[j].ok==v.ok&&v.r.in(small[j].r))small[j--]=small.back(),small.pop_back();
   small.push_back(move(v));return true;
}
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
    int col[N]={}, used[N]={};
    bool tait(int k=0){
        if(k==n)return true;
        int v=-1,m=-1;
        for(int i=0;i<n;i++)if(!used[i]){
            int w=0;
            for(int j=0;j<deg[i];j++)w+=used[nbr[i][j]];
            if(w>m)m=w,v=i;
        }
        int p[]={1,2,3};
        used[v]=1;
        do{
            bool ok=true;
            for(int j=0;j<deg[v];j++){
                int u=nbr[v][j];
                if(used[u]&&((col[u]>>(rev[v][j]*2)&3)!=p[j]))ok=false;
            }
            if(ok){col[v]=p[0]+p[1]*4+p[2]*16;if(tait(k+1))return true;}
            if(!k)break;
        }while(next_permutation(p,p+3));
        used[v]=0;
        return false;
    }
    int b[N],d[N],parent[N],weight[N],degree[N];
    bool setv[N]={};
    set<int> rel;
    int components(bool final){
        for(int i=0;i<n;i++)if(setv[i]&&d[i]%3)parent[i]=i,weight[i]=1,degree[i]=0;
        auto root=[&](int x){while(x!=parent[x])x=parent[x];return x;};
        for(int i=0;i<n;i++)if(setv[i]&&d[i]%3){
            for(int j=0;j<deg[i];j++){
                int h=nbr[i][j];
                if(h>=i||!setv[h]||!(d[h]%3))continue;
                if(++degree[h]>2||++degree[i]>2)return -1;
                int x=root(i),y=root(h);
                if(x==y||(weight[x]+=weight[y])>L)return -1;
                parent[y]=x;
            }
        }
        if(!final)return 0;
        bool live[4]={};
        int code=0;
        for(int z=0;z<arity;z++){
            int u=port[z],c=b[u]>>2;
            int len=0;
            if(d[u]%3){
                len=degree[u]>=2?L:weight[root(u)];
                live[z]=len<L;
            }
            code|=(c*32+d[u]*8+len)<<(6*z);
        }
        int k=18;
        for(int i=0;i<arity;i++)for(int j=i+1;j<arity;j++){
            if(live[i]&&live[j]&&root(port[i])==root(port[j]))code|=1<<k;
            k++;
        }
        return code;
    }

    unsigned adj[N]={};
    using D=array<unsigned char,N>;
    inline static unsigned char good[3][3][256]={};
    R profile[2];
    bool ready[2]={};
    bool ok;
    int hits=0;
    bool update(const R&x){
        for(auto&t:small)if(t.ok==ok&&t.r.in(x))return true;
        return false;
    }
    bool classify(int z){
        ++hits;rel.insert(z);
        for(int t:{0,56}){
           int i=(z&63)^t,j=((z>>6)&63)^t;
           apply(profile[0],i,j,z>>18);
           apply(profile[1],j,i,z>>18);
        }
        if(hits%8==2){
           for(int i=0;i<2;i++)if(!ready[i])ready[i]=update(profile[i]);
        }
        return ready[0]&&ready[1];
    }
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
               if(popcount(m)>2||++len>L)return false;
               twice+=popcount(m);
               live&=~(1u<<u);
               z=(z|m)&live;
            }
            if(twice>=2*len)return false;
        }
        if(best<0){
            for(int i=0;i<n;i++){b[i]=countr_zero(unsigned(domain[i]));d[i]=popcount(unsigned(b[i]));setv[i]=1;}
            int z=components(true);assert(z>=0);
            return classify(z);
        }
        int m=domain[best];
        for(;m;m&=m-1){
           domain[best]=m&-m;
           if(search(domain,1u<<best))return true;
        }
        return false;
    }
    void enumerate_fast(bool proper){
        ok=proper;

        static bool done=false;
        if(!done){
            for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int m=1;m<256;m++)
                for(unsigned a=0;a<8;a++)if(m&(1<<a))for(unsigned z=0;z<8;z++)
                    if(((a>>i)&1)==((z>>j)&1)&&popcount(a)!=popcount(z))good[i][j][m]|=1<<z;
            done=true;
        }
        for(int i=0;i<n;i++)for(int j=0;j<deg[i];j++)adj[i]|=1u<<nbr[i][j];
        D domain;
        domain.fill(255);domain[0]=15;
        search(domain,1u);
    }
};

struct Generator{
 int n;
 unsigned a[N]={};
 int deg[N]={};
 long long leaves=0,nodes=0,valid=0,hard=0;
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
    valid++;bool ok=h.tait();hard+=!ok;
    h.enumerate_fast(ok);
    string g=name();
    for(int j=0;j<2;j++)offer({ok,h.profile[j],g+":"+to_string(j)});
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

int main(int argc,char **argv){
  if(argc!=2 || atoi(argv[1])<4 || atoi(argv[1])>18)return 1;
  for(int i=0;i<NQ;i++)assert(encode(decode(i),decode(i)&7)==i);
  for(int n=4;n<=atoi(argv[1]);n+=2){
    Generator g;g.n=n;auto start=chrono::steady_clock::now();
    g.rec(0,2);cerr<<n<<" leaves "<<g.leaves<<" valid "<<g.valid<<" hard "<<g.hard<<" kept "<<small.size()<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
  }
  for(auto &x:small)cout<<x.ok<<" "<<x.name<<" "<<x.r.count()<<endl;
}
