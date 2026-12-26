// Four-terminal frames on at most 14 vertices. C++20.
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
constexpr int LIMIT=5;
constexpr int L=LIMIT,W=1+2*L, NQ=2*W;
static_assert(L>=4 && L<=7);
constexpr int N=32;
#include <chrono>
constexpr int AR=4;
#include <sstream>
#include <tuple>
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
R edge;
void init(){
  for(int i=0;i<NQ;i++)for(int j=0;j<NQ;j++){
    int a=decode(i),b=decode(j);
    if(((a^b)&32)==0 && (a>>3)!=(b>>3) && (a&7)+(b&7)<=L)edge.row[i]|=1u<<j;
  }
}

struct Rec{R E;string name;bool ok;int n;};
vector<Rec> db;
int added=0;
int id(int i){
    int q=decode(i),a=q&7,b=q>>5,d=(q>>3)&3;
    if(!a)return b?21:0;
    return b*10+1+(d-1)*5+5-a;
}
void read(string path){
   ifstream in(path);assert(in);
   int b,t;string w;
   while(in>>b>>w>>t){
        R q;unsigned z[22];for(auto& a:z){in>>a;assert(in&&a<(1u<<22));}
        for(int i=0;i<22;i++)for(int j=0;j<22;j++)if(z[id(i)]>>id(j)&1)q.row[i]|=1u<<j;
        assert(q.count()==t);
        db.push_back({q,w,bool(b),t});
   }
}
struct Step{unsigned char i,j,x,y;};
struct Frame{
  vector<Step> trials;
  bool ok;string label;
  Frame(const set<int>&rel,string name,bool b):ok(b),label(name){
    for(int z:rel){
        int t[4],l[4];
        for(int a=0;a<4;a++){t[a]=(z>>(a*6))&63;l[a]=t[a]&7;}
        int bit=24;vector<pair<int,int>> pairs;
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,bit++)if(z>>bit&1)pairs.emplace_back(i,j);
        auto enumc=[&](auto &self,int pos)->void{
            if(pos==int(pairs.size())){
                trials.push_back({(unsigned char)encode(t[2],l[2]),(unsigned char)encode(t[3],l[3]),(unsigned char)encode(t[0],l[0]),(unsigned char)encode(t[1],l[1])});
                return;
            }
            auto [i,j]=pairs[pos];int p=l[i];assert(p==l[j]);
            for(int v=p;v<=5;v++){l[i]=v;l[j]=p+5-v;self(self,pos+1);}
            l[i]=l[j]=p;
        };
        enumc(enumc,0);
    }
  }
  void apply(const Rec&a){
     R q;
     for(auto [i,j,x,y]:trials)if(a.E.row[i]>>j&1){
         q.row[x]|=1u<<y;
         int b=decode(x)^56,c=decode(y)^56;
         q.row[encode(b,b&7)]|=1u<<encode(c,c&7);
     }
     R e=edge.times(q).times(edge);
     bool flag=ok&&a.ok;
     for(auto&w:db)if(flag==w.ok&&w.E.in(e))return;
     cerr<<"Uncovered "<<label<<" "<<a.name<<endl;exit(2);
  }
};
long long total=0;
void note(const set<int>&rel,string name,bool ok){
    Frame f(rel,name,ok);
    for(auto&v:db){f.apply(v);++total;}
}
struct Fragment{
    int n=0, arity=0,nbr[N][3]={},rev[N][3]={},deg[N]={};
    int port[4]={};
    
    Fragment(int nn,const unsigned*a){
        n=nn;arity=AR;for(int i=0;i<AR;i++)port[i]=i;
        for(int v=0;v<n;v++)for(unsigned z=a[v]&((1u<<v)-1);z;z&=z-1){
            int u=countr_zero(z);
            int i=deg[u]++,j=deg[v]++;
            nbr[u][i]=v;nbr[v][j]=u;
            rev[u][i]=j;rev[v][j]=i;
        }
        for(int i=0;i<n;i++)assert(deg[i]==(i<AR?2:3));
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
        int k=24;
        for(int i=0;i<arity;i++)for(int j=i+1;j<arity;j++){
            if(live[i]&&live[j]&&root(port[i])==root(port[j]))code|=1<<k;
            k++;
        }
        return code;
    }

    unsigned adj[N]={};
    using D=array<unsigned char,N>;
    inline static unsigned char good[3][3][256]={};
  bool ok;
    bool done=false;
    bool classify(int z){rel.insert(z);return false;}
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
    // Graph of the frame may be required connected before either virtual link.
    unsigned reached=1u,todo=1u;
    while(todo){int u=countr_zero(todo);todo&=todo-1;todo|=a[u]&~reached;reached|=a[u];}
    if(popcount(reached)<n)return;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(a[i]>>j&1){
      unsigned seen=1u,q=1u;
      while(q){int u=countr_zero(q);q&=q-1;unsigned e=a[u]; if(u==i)e^=1u<<j;if(u==j)e^=1u<<i;if(u<4)e|=1u<<(u^1);q|=e&~seen;seen|=e;}
      if(popcount(seen)<n)return;
    }
    valid++;
    // Tait-compatibility requires equal colors at vertices 2,3 (and 0,1).
    int i=h.deg[2]++,j=h.deg[3]++; h.nbr[2][i]=3;h.nbr[3][j]=2;
    h.rev[2][i]=j;h.rev[3][j]=i;
    bool ok=h.tait(); h.deg[2]--;h.deg[3]--;
    h.enumerate_fast(ok);
    note(h.rel,name(),ok);
 }
 void rec(int v,int size){
    ++nodes;
    if(v==n){leaves++;leaf();return;}
    int need=(v<AR?2:3)-deg[v];
    if(need<0 || need>2)return;

    auto choose=[&](auto&&self,int lo,int t)->void{
       if(size+t<=n){
          auto old=a[v];int d=deg[v];
          for(int i=size;i<size+t;i++){
             a[v]|=1u<<i;deg[v]++;a[i]=1u<<v;deg[i]=1;
          }
          bool ok=true;
          if(v>AR && (a[v]&((1u<<(v-1))-1))==(a[v-1]&((1u<<(v-1))-1))){
             auto diff=a[v]^a[v-1];
             if(diff && (a[v]&(diff&-diff)))ok=false;
          }
          if(ok&& (size+t==n||v+1<size+t))rec(v+1,size+t);
          a[v]=old;deg[v]=d;
       }
       if(!t)return;
       for(int i=lo;i<size;i++){
          if(deg[i]==(i<AR?2:3) || (a[v]&a[i]))continue;
          if(i>AR&&a[i]==a[i-1]&&i>lo)continue;
          a[i]|=1u<<v;a[v]|=1u<<i;deg[v]++;deg[i]++;
          self(self,i+1,t-1);
          a[i]^=1u<<v;a[v]^=1u<<i;deg[v]--;deg[i]--;
       }
    };
    choose(choose,v+1,need);
 }
};




int main(int argc,char**argv){
  init();read(argc>1?argv[1]:"profiles.txt");
  assert(db.size()==131);
  for(auto& x:db){
     for(int i=0;i<22;i++)for(int j=0;j<22;j++){
        int a=decode(i)^56,b=decode(j)^56;
        int s=encode(a,a&7),t=encode(b,b&7);
        assert(((x.E.row[i]>>j)^(x.E.row[s]>>t))%2==0);
     }
  }
  long long count=0;
  for(int n=4;n<=14;n+=2){
     Generator g;g.n=n;g.rec(0,4);
     cout<<n<<" leaves "<<g.leaves<<" valid "<<g.valid<<endl;
     count+=g.valid;
  }
  cout<<"Verified "<<count<<" frames and "<<total<<" substitutions."<<endl;
}
