// Three-terminal junctions around a prescribed exit.
// State enumeration, path budgets and ordered generator adapted from Marked.cpp.
// Build with a GNU-compatible C++20 compiler and assertions enabled.
#include <array>
#include <algorithm>
#include <bit>
#include <cassert>
#include <set>
#include <iostream>
#include <fstream>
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
R dec(const R&a){
 R h;
 for(int i=0;i<22;i++){
  U z=FULL;
  for(U y=M.r[i];y;y&=y-1)z&=a.r[countr_zero(y)];
  for(int k=0;k<22;k++)if(!(M.r[k]&~z))h.r[i]|=1u<<k;
 }
 auto r=M*h*M;
 assert(a.in(r)&&r.in(a));
 return h;
}
R single(U a){
 R c;
 for(auto [i,j,k]:words)if(a>>i&1)c.r[j]|=1u<<k;
 return c;
}

constexpr U Nmask=4122429;
struct Row{
  int g,d;
  R a,middle;
  // g=0 ordinary, g=1 N inputs, g=2 P/N inputs. d is the distance tag.
};
vector<Row> basis;
using LL=long long;
long long frames=0;
using Tuple=array<int,6>;
vector<Tuple> decode_tuples(int arity,const set<LL>&codes){
    vector<Tuple> out;
    for(LL z:codes){
        Tuple q{},h{};
        vector<pair<int,int>> pairs;
        int bit=36;
        for(int i=0;i<arity;i++){
            int s=(z>>(6*i))&63;
            int b=s>>5,d=(s>>3)&3,len=s&7;
            q[i]=(d==3?21:d==0?0:b*10+1+(d-1)*5);
            h[i]=(len?5-len:0);
            assert(st[q[i]].b==b&&st[q[i]].d==d&&st[q[i]].h==0);
            for(int j=i+1;j<arity;j++,bit++)if(z>>bit&1)pairs.emplace_back(i,j);
        }
        auto splits=[&](auto&self,int pos)->void{
            if(pos==int(pairs.size())){
                Tuple v{};
                for(int i=0;i<arity;i++)v[i]=q[i]+h[i];
                out.push_back(v);return;
            }
            auto [i,j]=pairs[pos];
            int h0=h[i];assert(h0==h[j]&&h0>0);
            for(int u=0;u<=h0;u++){
                h[i]=u;h[j]=h0-u;self(self,pos+1);
            }
            h[i]=h[j]=h0;
        };
        splits(splits,0);
    }
    return out;
}
struct T{
    U a[22][22]={};
    void set1(int i,int j,int k){
        a[i][j]|=1u<<k;
    }
    int size()const{int z=0;for(int i=0;i<11;i++)for(auto v:a[i])z+=popcount(v);return z*2;}
    bool in(const T&b)const{
        for(int i=0;i<11;i++)for(int j=0;j<22;++j)if(a[i][j]&~b.a[i][j])return false;
        return true;
    }
    bool hits(const T&b)const{
        for(int i=0;i<11;i++)for(int j=0;j<22;++j)if(a[i][j]&b.a[i][j])return true;
        return false;
    }
    T app(int h,const R&r)const{
        T b;
        if(h==2){
            for(int i=0;i<22;i++)for(int j=0;j<22;j++)b.a[i][j]=r.image(a[i][j]);}
        if(h==1){
            for(int j=0;j<22;j++)for(U v=r.r[j];v;v&=v-1){int z=countr_zero(v);for(int i=0;i<22;i++)b.a[i][z]|=a[i][j];}}
        if(h==0){
            for(int i=0;i<22;i++)for(U v=r.r[i];v;v&=v-1){int z=countr_zero(v);for(int j=0;j<22;j++)b.a[z][j]|=a[i][j];}}
        return b;
    }
};
struct data3{
    T I,E;
    int b;
    string w;
    int tag;
};
using pool=vector<data3>;
pool A;
bool push(pool&p,const data3&x){
    for(int i=0;i<p.size();i++)if(p[i].tag==x.tag&&p[i].b<=x.b&&p[i].E.in(x.E)){
        if(i>1)swap(p[i],p[i/2]);
        return false;
    }
    erase_if(p,[&](auto&y){return y.tag==x.tag&&x.b<=y.b&&x.E.in(y.E);});
    p.push_back(x);return true;
}

// Use all six orders of each set of terminal labels implicitly by
// leaving labels 0,1,2 ordered and pruning only the subsequent labels.
void verify_frame(int arity,const U*adj,const set<LL>&codes,const string&name){
    assert(arity==3);
    T I;
    for(auto [i,j,k,l,p,q]:decode_tuples(3,codes)){
        I.set1(i,j,k);
        I.set1(flip[i],flip[j],flip[k]);
    }
    auto e=I.app(0,M).app(1,M).app(2,M);
    push(A,{I,e,e.size(),name,0});
}
namespace Frames {
constexpr int N=24, L=5;
int AR;
// Assign bits, propagate the direct rules without capacities, then reconstruct the path budgets.
struct Fragment{
    int n=0, arity=0,nbr[N][3]={},rev[N][3]={},deg[N]={};
    int port[6]={};
    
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
    int b[N],d[N],parent[N],weight[N],degree[N];
    bool setv[N]={};
    set<LL> rel;
    LL components(bool final){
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
        bool live[6]={};
        LL code=0;
        for(int z=0;z<arity;z++){
            int u=port[z],c=b[u]>>2;
            int len=0;
            if(d[u]%3){
                len=degree[u]>=2?L:weight[root(u)];
                live[z]=len<L;
            }
            code|=LL(c*32+d[u]*8+len)<<(6*z);
        }
        int k=36;
        for(int i=0;i<arity;i++)for(int j=i+1;j<arity;j++){
            if(live[i]&&live[j]&&root(port[i])==root(port[j]))code|=LL(1)<<k;
            k++;
        }
        return code;
    }

    unsigned adj[N]={};
    using D=array<unsigned char,N>;
    inline static unsigned char good[3][3][256]={};
    bool classify(LL z){rel.insert(z);return false;}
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
            LL z=components(true);assert(z>=0);
            return classify(z);
        }
        int m=domain[best];
        for(;m;m&=m-1){
           domain[best]=m&-m;
           if(search(domain,1u<<best))return true;
        }
        return false;
    }
    void enumerate_fast(){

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
 long long leaves=0,nodes=0,valid=0;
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
    // Require connectivity before virtual links, then check every internal edge for a bypass.
    unsigned reached=1u,todo=1u;
    while(todo){int u=countr_zero(todo);todo&=todo-1;todo|=a[u]&~reached;reached|=a[u];}
    if(popcount(reached)<n)return;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(a[i]>>j&1){
      unsigned seen=1u,q=1u;
      while(q){int u=countr_zero(q);q&=q-1;unsigned e=a[u]; if(u==i)e^=1u<<j;if(u==j)e^=1u<<i;if(u<AR)e|=(AR==3?7u:1u<<(u^1));q|=e&~seen;seen|=e;}
      if(popcount(seen)<n)return;
    }
    valid++;

    frames++;
    h.enumerate_fast();
    verify_frame(AR,a,h.rel,name());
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


}

// Change one more leg from its direct-edge relation to the
// desired relation. Store I with unprocessed internal legs untouched,
// E with a direct edge applied to every unprocessed leg.
pool extend_legs(const pool&p,int h,const vector<R>&options,bool allow_direct){
    pool newp;
    for(int z=allow_direct?-1:0;z<int(options.size());z++){
       const R&m=z<0?M:options[z];
       for(auto&x:p){
         auto y=x.I.app(h,m),q=y;
         for(int k=h+1;k<3;k++)q=q.app(k,M);
         int tag=x.tag;
         if(h==2&&z<0&&tag==1)tag=2;
         push(newp,{y,q,q.size(),{},tag});
       }
    }
    return newp;
}
void generate(){
  using namespace Frames;
  AR=3;
  for(int n=5;n<=15;n+=2){
    Generator g;g.n=n;g.rec(0,3);
    cout<<"Order "<<n<<", ordered leaves "<<g.leaves
        <<", eligible "<<g.valid<<", retained so far "<<A.size()<<endl;
  }
  T I;
  for(auto [i,j,k]:words)I.set1(i,j,k);
  auto e=I.app(0,M).app(1,M).app(2,M);
  A.push_back({I,e,e.size(),"singleton",1});
  cout<<"Base ternary relations including singleton "<<A.size()<<endl;
}
U complementary[1<<22];
U atom(int q){
    U z=M.r[q]|M.r[flip[q]];
    if(q==2)z|=M.r[7]|M.r[flip[7]];
    return z;
}
// Equality tests of the exceptional patterns.
bool equalto(const R&a,const R&b){return a.in(b)&&b.in(a);}
R lift(const R&F){
    R g;
    for(auto [u,v,i]:words)for(auto [a,b,j]:words)
      if((M.r[v]>>b)&(F.r[i]>>j)&1)g.r[u]|=1u<<a;
    return M*g*M;
}
bool unary_one_way(const R&f){
    for(U s:{P,Nmask}){
        U m=FULL;
        for(U z=s;z&&m;z&=z-1)m&=f.r[countr_zero(z)];
        if(m)for(int q:{3,8,2,0})if(!(atom(q)&~m))return true;
    }
    return false;
}
bool unary(const R&f){return unary_one_way(f)||unary_one_way(f.tr());}
void markers(const R&f){
   for(U s:{P,Nmask}){
      assert(single(s).hits(f));
      for(U t:{P,Nmask})assert((single(s)*M*single(t)).hits(f));
   }
}
R frame7(){
   const string w="FK"+string(1,char(96))+"Xo";
   for(auto&x:A)if(x.w==w){
      R h;
      for(int i=0;i<22;i++)if(atom(0)>>i&1)
          for(int j=0;j<22;j++)h.r[j]|=x.I.a[i][j];
      return M*h*M;
   }
   cerr<<"Missing seven-vertex seed.\n";exit(2);
}
void check_residual(const R&f,int q){
   markers(f);
   assert((M*single(atom(3))*M).in(f));
   R g=lift(f);
   if(unary(g))return;
   assert(q==3||q==2);
   markers(g);
   R h;
   U a=0,b=0;
   for(int i=1;i<=20;i++){
      bool major=st[i].b==st[i].d-1;
      if(major||st[i].h==0)a|=1u<<i;
      if(major||st[i].h<=(q==2?1:0))b|=1u<<i;
   }
   for(int i=0;i<22;i++){
      h.r[i]=FULL;
      if(i==0||i==21)h.r[i]^=1u<<i;
      else if(a>>i&1)h.r[i]^=b;
   }
   assert(equalto(h,g)||equalto(h,g.tr()));
   R u=lift(g),v=frame7();
   assert(v.in(u)||v.tr().in(u));
}
struct Small{
   struct Column{int i,j;U mask;};
   vector<Column> v;
   int tag;
   Small(const data3& y):tag(y.tag){
      for(int i=0;i<11;i++)for(int j=0;j<22;j++){
         U z=M.image(y.I.a[i][j]);
         if(z)v.push_back({i,j,z});
      }
      sort(v.begin(),v.end(),[](const auto& a,const auto& b){
         return popcount(a.mask)>popcount(b.mask);
      });
   }
};
int main(){
    init();
    for(U z=1;z<=FULL;z++)complementary[z]=complementary[z&(z-1)]|(1u<<flip[countr_zero(z)]);
    generate();
    vector<Small> B;
    for(auto&y:A)B.emplace_back(y);
    for(int q:{0,3,8,2}){
        const R tested=M*single(atom(q))*M;
        pool p=extend_legs(A,0,{tested},false);
        long long calls=0,miss=0,second=0;
        for(auto&x:p)for(auto&y:B){
            if(x.tag&&y.tag)continue;
            calls++;
            R f;
            bool done=false;
            int step=0;
            for(auto [i,j,b]:y.v){
                U a=x.E.a[i][j];
                if(!a)continue;
                if(a==FULL&&b==FULL){done=true;break;}
                U c=complementary[b];
                for(;a;a&=a-1){
                    int k=countr_zero(a);
                    f.r[k]|=b;
                    f.r[flip[k]]|=c;
                }
                if((++step==5||step==18)&&unary_one_way(f)){done=true;break;}
            }
            if(done||unary(f))continue;
            assert(x.tag||y.tag);
            miss++;
            check_residual(f,q);
            if(!unary(lift(f)))second++;
        }
        cout<<"Trial "<<(q==2?"2 or 7":to_string(q))<<", retained "<<p.size()
            <<", checks "<<calls<<", exceptions "<<miss<<", second stage "<<second<<endl;
    }
    cout<<"All descent checks passed."<<endl;
}
