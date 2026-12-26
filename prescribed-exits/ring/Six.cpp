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
R parallel(const R&a,const R&b){
 R c;
 for(auto [i,j,k]:words)for(auto [p,q,t]:words)
  if((a.r[i]>>p)&(b.r[j]>>q)&1)c.r[k]|=1u<<t;
 return M*c*M;
}
R single(U a){
 R c;
 for(auto [i,j,k]:words)if(a>>i&1)c.r[j]|=1u<<k;
 return c;
}

using LL=long long;
struct Row{
    bool t;
    R a,mid;
};
vector<Row> basis;
long long inclusions=0,closures=0,frames=0,non=0;
bool covered(bool t,const R&a){
    inclusions++;
    for(auto&x:basis)if(x.t==t&&x.a.in(a))return true;
    return false;
}
vector<Row> read_rows(string file,int count){
    vector<Row> rows;
    ifstream f(file);assert(f);
    int t,c;
    string name;
    while(f>>t>>name>>c){
        R a;
        for(auto&x:a.r){f>>x;assert(f&&x<=FULL);}
        assert(c==a.count()&&(t==0||t==1));
        for(int i=0;i<22;i++)for(int j=0;j<22;j++)
            assert(!(((a.r[i]>>j)^(a.r[flip[i]]>>flip[j]))&1));
        rows.push_back({bool(t),a,dec(a)*M});
    }
    assert(f.eof()&&int(rows.size())==count);
    return rows;
}
void ordinary(){
    for(auto&x:basis){
        assert(covered(x.t,x.a.tr()));
        assert(covered(x.t,parallel(x.a,M)));
        for(auto&y:basis){
            bool t=x.t&&y.t;
            assert(covered(t,x.a*y.mid));
            assert(covered(t,parallel(x.a,y.a)));
            if(!t){
                assert(x.a.hits(dec(y.a)));
                closures++;
            }
        }
    }
}
set<LL> seen;
bool canonical(int n,const U*a){
    assert(n<=10);
    int v[10];for(int i=0;i<n;i++)v[i]=i;
    LL best=-1;
    for(int mask=0;mask<16;mask++){
        for(int i=0;i<6;i++)
            v[i]=(i^((mask>>(i/2))&1))^((mask&8)&&i>=2?6:0);
        do{
            LL z=0;
            for(int i=1;i<n;i++)for(int j=0;j<i;j++)z=z*2+((a[v[i]]>>v[j])&1);
            best=max(best,z);
        }while(next_permutation(v+6,v+n));
    }
    return seen.insert(best).second;
}
// A tuple retains one of the two complementary orientations.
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
inline void emit(R&a,int i,int j){
    a.r[i]|=1u<<j;
    a.r[flip[i]]|=1u<<flip[j];
}
void verify_frame(int arity,bool tait,const set<LL>&codes,const string&name){
    if(!tait)non++;
    auto tuples=decode_tuples(arity,codes);
    if(arity==2){
        R a;
        for(auto&v:tuples)emit(a,v[0],v[1]);
        assert(covered(tait,M*a*M));
        return;
    }
    if(arity==4){
        for(auto&x:basis){
            R a;
            for(auto&v:tuples)if(x.a.r[v[2]]>>v[3]&1)emit(a,v[0],v[1]);
            assert(covered(tait&&x.t,M*a*M));
        }
        return;
    }
    assert(arity==6);
    vector<Tuple> first;
    for(auto&x:basis){
        first.clear();
        for(auto&v:tuples)if(x.a.r[v[2]]>>v[3]&1)first.push_back(v);
        for(auto&y:basis){
            bool t=tait&&x.t&&y.t;
            R a;
            for(auto&v:first)if(y.a.r[v[4]]>>v[5]&1)emit(a,v[0],v[1]);
            R z=M*a*M;
            if(!covered(t,z)){
                cerr<<"Missing "<<name<<" frame Tait "<<tait<<" children "
                    <<(&x-&basis[0])+1<<" "<<(&y-&basis[0])+1<<" size "<<z.count()<<endl;
                for(auto k:z.r)cerr<<" "<<k;
                cerr<<endl;
                exit(3);
            }
        }
    }
}
namespace Frames {
constexpr int N=24, L=5;
int AR;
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
      while(q){int u=countr_zero(q);q&=q-1;unsigned e=a[u]; if(u==i)e^=1u<<j;if(u==j)e^=1u<<i;if(u<AR)e|=1u<<(u^1);q|=e&~seen;seen|=e;}
      if(popcount(seen)<n)return;
    }
    valid++;
    if(AR==6&&!canonical(n,a))return;
    frames++;
    h.enumerate_fast();
    for(int u=2;u<AR;u+=2){
       int i=h.deg[u]++,j=h.deg[u+1]++;
       assert(i==2&&j==2);
       h.nbr[u][i]=u+1;h.nbr[u+1][j]=u;
       h.rev[u][i]=j; h.rev[u+1][j]=i;
    }
    verify_frame(AR,h.tait(),h.rel,name());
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
// Compare a named example against the previous basis.
pair<bool,vector<Tuple>> piece(int arity,const string&label){
    int n=label[0]-63;assert(n>0&&n<Frames::N);
    assert(int(label.size())==1+(n*(n-1)/2+5)/6);
    U a[Frames::N]={};
    int bit=0;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++,bit++){
        int e=(label[1+bit/6]-63)>>(5-bit%6)&1;
        if(e)a[i]|=1u<<j,a[j]|=1u<<i;
    }
    for(int i=0;i<n;i++)for(U s=a[i];s;s&=s-1)assert(!(a[i]&a[countr_zero(s)]));
    auto connected=[&](int u,int v){
        U seen=1,q=1;
        while(q){
            int w=countr_zero(q);q&=q-1;
            U z=a[w];
            if(w==u)z^=1u<<v;
            if(w==v)z^=1u<<u;
            if(u>=0&&w<arity)z|=1u<<(w^1);
            q|=z&~seen;seen|=z;
        }
        return popcount(seen)==n;
    };
    assert(connected(-1,-1));
    for(int i=0;i<n;i++)for(U s=a[i];s;s&=s-1)assert(connected(i,countr_zero(s)));
    Frames::AR=arity;
    Frames::Fragment h(n,a);
    h.enumerate_fast();
    for(int u=2;u<arity;u+=2){
        int i=h.deg[u]++,j=h.deg[u+1]++;
        assert(i==2&&j==2);
        h.nbr[u][i]=u+1;h.nbr[u+1][j]=u;
        h.rev[u][i]=j;h.rev[u+1][j]=i;
    }
    return {h.tait(),decode_tuples(arity,h.rel)};
}
R atomic(bool expected,const string&label){
    auto [t,V]=piece(2,label);assert(t==expected);
    R a;
    for(auto&v:V)emit(a,v[0],v[1]);
    a=M*a*M;
    assert(covered(t,a));
    return a;
}
void example(const vector<Row>&previous){
    auto [t,V]=piece(6,"GQ`@_[");assert(t);
    R o=atomic(true,"OqG___GA?H?a?g?a?IOAI");
    R b=atomic(false,"O]GWOGA?_A?G?I?H?BG?k");
    R a;
    for(auto&v:V)if((o.r[v[2]]>>v[3])&(o.r[v[4]]>>v[5])&1)emit(a,v[0],v[1]);
    a=M*a*M;
    assert(a.count()==204&&covered(true,a));
    for(auto&p:previous)assert(!p.a.in(a));
    assert(a.hits(dec(b)));
    cout<<"The 40-vertex piece has "<<a.count()<<" exterior pairs and contains no previous row."<<endl;
}
int main(int argc,char**argv){
    bool full=argc==2&&string(argv[1])=="--full";
    assert(argc==1||full);
    init();
    basis=read_rows("basis.txt",175);
    auto old=read_rows("profiles.txt",131);
    auto seeds=read_rows("seed218.txt",218);
    assert(count_if(basis.begin(),basis.end(),[](auto&x){return x.t;})==89);
    for(auto&x:old)assert(covered(x.t,x.a));
    for(auto&x:seeds)assert(covered(x.t,x.a));
    ordinary();
    example(old);
    cout<<"Initial inclusions "<<inclusions<<", non-Tait pairs "<<closures<<endl;
    for(int arity:{6,4,2}){
        Frames::AR=arity;
        int limit=arity==6?8:arity==4?12:(full?18:16);
        for(int n=max(4,arity);n<=limit;n+=2){
            Frames::Generator g;g.n=n;
            seen.clear();frames=non=0;
            g.rec(0,arity);
            cout<<"Ports "<<arity<<" order "<<n<<" leaves "<<g.leaves<<" valid "<<g.valid
                <<" checked "<<frames<<" non-Tait "<<non<<" cumulative inclusions "<<inclusions<<endl;
        }
    }
    cout<<"All checks passed."<<endl;
}
