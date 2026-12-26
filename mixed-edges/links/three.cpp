// Three-terminal fragments. C++20.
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
constexpr int AR=3;
#include <sstream>
#include <tuple>
struct R{unsigned row[NQ]={};};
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


struct T{
 unsigned e[22][22]{};
 bool in(const T&b)const{
   for(int i=0;i<22;i++) for(int j=0;j<22;j++) if(e[i][j]&~b.e[i][j]) return false;
   return true;
 }
 bool hits(const T&b)const{
   for(int i=0;i<22;i++) for(int j=0;j<22;j++) if(e[i][j]&b.e[i][j]) return true;
   return false;
 }
 int size()const{int r=0;for(auto &a:e)for(auto q:a)r+=popcount(q);return r;}
};
struct Data{
 T I,E;
 string word;
 int m;
 bool tait;
 void add(int x,int y,int z){
   if(I.e[x][y]>>z&1)return;
   I.e[x][y]|=1u<<z;
   for(auto a=edge.row[x];a;a&=a-1)for(auto b=edge.row[y];b;b&=b-1)
     E.e[countr_zero(a)][countr_zero(b)]|=edge.row[z];
 }
 void offer(int z){
   int t[3],l[3];
   for(int i=0;i<3;i++){t[i]=(z>>(6*i))&63;l[i]=t[i]&7;}
   auto emit=[&](){ for(int flip:{0,56})add(encode(t[0]^flip,l[0]),encode(t[1]^flip,l[1]),encode(t[2]^flip,l[2])); };
   int bit=24;
   for(int i=0;i<3;i++)for(int j=i+1;j<3;j++,bit++)if(z>>bit&1){
     int p=l[i];assert(p==l[j]&&p&&p<5);
     for(int h=p;h<=5;h++){l[i]=h;l[j]=5+p-h;emit();}
     return;
   }
   emit();
 }
};
vector<Data> pool;
T single;
long long single_tests=0, single_one=0;
struct Flags{
 unsigned long long z[3]{};
 Flags& operator|=(const Flags&other){
   for(int i=0;i<3;i++)z[i]|=other.z[i];
   return *this;
 }
 void mark(int at){z[at/64]|=1ull<<(at%64);}
 bool covers(const Flags&other)const{
   for(int i=0;i<3;i++)if(other.z[i]&~z[i])return false;
   return true;
 }
 int size()const{return popcount(z[0])+popcount(z[1])+popcount(z[2]);}
};
Flags one[22][22][22],need[2];
// Piece incidence i,j connect to an ordinary vertex by two direct
// links. Its third incidence k meets a specified two-terminal relation.
void readout(const char*file){
   ifstream in(file);assert(in);
   int flag,sz,count=0;string label;
   auto id=[](int i){
      int b=i/11,a=i%11,d=a?1+(a-1)/5:3*b,h=a?1+(a-1)%5:0;
      return a?b*10+1+(d-1)*5+5-h:b*21;
   };
   while(in>>flag>>label>>sz){
      assert(count<131&&unsigned(flag)<=1);
      unsigned t[22];int n=0;
      for(auto &x:t){in>>x;assert(in&&x<(1u<<22));n+=popcount(x);}
      assert(n==sz);
      need[0].mark(count);
      if(!flag)need[1].mark(count);
      for(int a=0;a<22;a++)for(int b=0;b<22;b++)for(unsigned c=single.e[a][b];c;c&=c-1){
         int w=countr_zero(c);
         for(int k=0;k<22;k++)if(t[id(k)]>>id(w)&1){
           for(unsigned x=edge.row[a];x;x&=x-1)for(unsigned y=edge.row[b];y;y&=y-1)
             one[countr_zero(x)][countr_zero(y)][k].mark(count);
         }
      }
      count++;
   }
   assert(count==131&&need[1].size()==58);
}
void note(const set<int>&rel,const string&name,bool flag,bool plain,bool open){
 Data d;d.word=name;d.tait=flag;
 for(int r:rel)d.offer(r);
 d.m=d.E.size();
 if(!flag&&plain){assert(d.E.hits(single));single_tests++;}
 if(open){
   Flags met;
   for(int i=0;i<22;i++)for(int j=0;j<22;j++)for(unsigned z=d.I.e[i][j];z;z&=z-1)
      met|=one[i][j][countr_zero(z)];
   assert(met.covers(need[flag]));
   single_one+=need[flag].size();
 }
 for(auto&z:pool)if(z.tait==flag&&z.m<=d.m&&z.E.in(d.E))return;
 erase_if(pool,[&](auto&z){return flag==z.tait&&d.m<=z.m&&d.E.in(z.E);});
 pool.push_back(move(d));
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
    // A triple is eligible if connected, with no bridge separating a terminal-free shore.
    unsigned reached=1u,todo=1u;
    while(todo){int u=countr_zero(todo);todo&=todo-1;todo|=a[u]&~reached;reached|=a[u];}
    if(popcount(reached)<n)return;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(a[i]>>j&1){
      unsigned seen=1u,q=1u;
      while(q){int u=countr_zero(q);q&=q-1;unsigned e=a[u]; if(u==i)e^=1u<<j;if(u==j)e^=1u<<i;if(u<3)e|=7u;q|=e&~seen;seen|=e;}
      if(popcount(seen)<n)return;
    }
    valid++;
    bool ok=h.tait();if(!ok)hard++;h.enumerate_fast(ok);
    note(h.rel,name(),ok,((a[0]|a[1]|a[2])&7)==0,!(a[0]&2));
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
 init();assert(argc==2);int limit=15;
 auto d=[](int i){return i%11?(i%11-1)/5+1:3*(i/11);};
 auto h=[](int i){return i%11?4-(i%11-1)%5:0;};
 for(int i=0;i<22;i++)for(int j=0;j<22;j++)for(int l=0;l<22;l++){
    if(d(i)!=d(j)||d(i)!=d(l)||d(i)!=i/11+j/11+l/11)continue;
    if(d(i)%3&&(h(i)+h(j)+h(l)!=4||min({h(i),h(j),h(l)})))continue;
    single.e[i][j]|=1u<<l;
 }
 assert(single.size()==74);readout(argv[1]);
 for(int n=5;n<=limit;n+=2){
     Generator g;g.n=n;g.rec(0,3);
     int ht=0;
     for(auto&x:pool)ht+=!x.tait;
     cerr<<n<<" leaves "<<g.leaves<<" valid "<<g.valid<<" hard "<<g.hard<<" kept "<<pool.size()<<" non "<<ht<<endl;
 }
 assert(pool.size()==6110);
 long long tests=0;
 for(const auto&x:pool)for(const auto&y:pool)if(!x.tait||!y.tait){
   assert(x.I.hits(y.E));tests++;
 }
 cerr<<"Direct checks passed on "<<tests<<" ordered pairs and "<<single_tests<<" single-vertex closures."<<endl;
 cerr<<"One replacement on a star passed "<<single_one<<" tests."<<endl;
 for(auto&x:pool){
  cout<<x.tait<<" "<<x.word<<" "<<x.m;
  for(auto&a:x.I.e)for(auto t:a) cout<<" "<<t;
  cout<<"\n";
 }
}
