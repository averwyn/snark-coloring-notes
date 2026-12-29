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

constexpr U Nmask=4122429;
struct Row{
  int g,d;
  R a,middle;
  // g=0 ordinary, g=1 N inputs, g=2 P/N inputs. d is the distance tag.
};
vector<Row> basis;
long long inclusions=0, caps=0;
void require_cover(int g,int d,const R&a,const string&name){
    inclusions++;
    if(g==0)d=3;
    for(auto&x:basis)if(x.g==g&&x.d>=d&&x.a.in(a))return;
    cerr<<"Missing coverage for "<<name<<" "<<g<<" "<<d<<" "<<a.count()<<endl;
    for(auto i:a.r)cerr<<" "<<i;
    cerr<<endl;
    exit(1);
}
void check_cap(int g,U offer,const string&name){
    caps++;
    U need=(g==1?P|Nmask:Nmask);
    assert(g==1||g==2);
    if((offer&need)==need)return;
    cerr<<"Bad exit at "<<name<<" offer "<<offer<<endl;exit(2);
}
void read_basis(){
    ifstream f("basis.txt");assert(f);
    int t,c;
    while(f>>t>>c){
        R a;
        for(auto&x:a.r){f>>x;assert(f&&x<=FULL);}
        assert(c==a.count());
        assert(t==13||(21<=t&&t<=23)||(31<=t&&t<=33));
        for(int i=0;i<22;i++)for(int j=0;j<22;j++)
            assert(!(((a.r[i]>>j)^(a.r[flip[i]]>>flip[j]))&1));
        basis.push_back({t/10-1,t%10,a,dec(a)*M});
    }
    assert(f.eof()&&basis.size()==346);
    for(auto&x:basis)for(auto&y:basis)if(&x!=&y&&x.g==y.g&&x.d<=y.d)
        assert(!y.a.in(x.a));
    int by[34]={};
    for(auto&x:basis)by[10*(x.g+1)+x.d]++;
    for(int t:{13,21,22,23,31,32,33})cout<<"Class "<<t<<" count "<<by[t]<<"\n";
}
void standard_operations(){
    for(U x:{P,Nmask})require_cover(2,1,M*single(x)*M,"input");
    require_cover(1,1,M*single(Nmask)*M,"N input");
    for(auto&x:basis)if(x.g==1)require_cover(2,x.d,x.a,"N to PN");
    for(auto&x:basis){
        require_cover(x.g,x.d,x.a.tr(),"reverse");
        if(x.d>=2)require_cover(x.g,2,parallel(x.a,M),"direct branch");
        if(x.g&&x.d==3){
            U z=0;
            for(auto [i,j,k]:words)if(x.a.r[i]>>j&1)z|=M.r[k];
            check_cap(x.g,z,"ordinary root");
        }
        for(auto&y:basis){
            int g=max(x.g,y.g);
            require_cover(g,min(3,x.d+y.d),x.a*y.middle,"series");
            require_cover(g,3,parallel(x.a,y.a),"parallel");
        }
    }
}
using LL=long long;
long long frames=0;
set<LL> seen;
// Minimize repetitions by testing equality under a group of pair-preserving permutations.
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
void verify_frame(int arity,const U*adj,const set<LL>&codes,const string&name){
    auto tuples=decode_tuples(arity,codes);
    if(arity==2){
        R a;
        for(auto [i,j,k,l,p,q]:tuples)emit(a,i,j);
        require_cover(0,3,M*a*M,name);
    }else if(arity==3){
        bool near=adj[1]&4u;
        for(U mask:{P,Nmask}){
            R a;
            for(auto [i,j,k,l,p,q]:tuples)if(mask>>i&1)emit(a,j,k);
            require_cover(2,near?2:3,M*a*M,name);
            if(mask==Nmask)require_cover(1,near?2:3,M*a*M,name);
        }
        for(auto&x:basis)if(x.g&&(x.d>1||!near)){
            U z=0;
            for(auto [i,j,k,l,p,q]:tuples)if(x.a.r[j]>>k&1)z|=M.r[i]|M.r[flip[i]];
            check_cap(x.g,z,name);
        }
    }else if(arity==4){
        bool ni=adj[2]&8u,no=adj[0]&2u;
        for(auto&x:basis)if(x.d>1||!ni){
            R a;
            for(auto [i,j,k,l,p,q]:tuples)if(x.a.r[k]>>l&1)emit(a,i,j);
            require_cover(x.g,no?2:3,M*a*M,name);
        }
    }
    else{
        // Children may carry marks independently. A single marked vertex
        // cannot be attached across an adjacent pair.
        assert(arity==6);
        bool no=adj[0]&2u,na=adj[2]&8u,nb=adj[4]&32u;
        vector<Tuple> first;
        for(auto&x:basis)if(x.d>1||!na){
            first.clear();
            for(auto&v:tuples)if(x.a.r[v[2]]>>v[3]&1)first.push_back(v);
            for(auto&y:basis)if(y.d>1||!nb){
                int g=max(x.g,y.g);
                R a;
                for(auto&v:first)if(y.a.r[v[4]]>>v[5]&1)emit(a,v[0],v[1]);
                require_cover(g,no?2:3,M*a*M,name);
            }
        }
    }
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
    if(AR==6&&!canonical(n,a))return;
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
int main(int argc,char**argv){
    bool full=(argc==2&&string(argv[1])=="--full");
    assert(argc==1||full);
    init();
    read_basis();
    standard_operations();
    // Check all rows of the earlier marked certificate and exhibit a new atomic offer.
    R neg;
    const U SN=1048542,Y=P|Nmask;
    assert(M.image(SN)==Nmask);
    for(int i=0;i<22;i++)neg.r[i]=(i==0||i==10||i==15||i==21)?FULL:Nmask;
    assert(neg.count()==376&&neg.image(S)==Nmask&&neg.image(SN)==FULL);
    assert(neg.tr().image(S)==FULL&&neg.tr().image(SN)==FULL);
    require_cover(0,3,neg,"exit family");
    require_cover(0,3,neg.tr(),"reversed exit family");
    ifstream earlier("previous.txt");assert(earlier);
    int t,c,count=0,ordinary=0;
    while(earlier>>t>>c){
        R a;
        for(auto&x:a.r){earlier>>x;assert(earlier&&x<=FULL);}
        assert(c==a.count());
        assert(t==13||(21<=t&&t<=23)||(31<=t&&t<=33));
        require_cover(t/10-1,t%10,a,"previous");
        count++;
        if(t==13){
            ordinary++;
            assert((a.image(S)&Y)==Y&&(a.image(SN)&Y)==Y);
            assert(!a.in(neg)&&!a.in(neg.tr()));
        }
    }
    assert(earlier.eof()&&count==311&&ordinary==89);
    cout<<"All 311 previous rows covered. Neither orientation of the"
        <<" 376-pair family contains any of the 89 earlier ordinary rows."<<endl;
    cout<<"Checked algebra, "<<inclusions<<" coverage tests and "<<caps<<" exit tests"<<endl;
    for(int arity:{6,4,3,2}){
        Frames::AR=arity;
        int limit=arity==2?(full?18:16):arity==3?15:arity==6?8:12;
        for(int n=(arity==3?5:max(4,arity));n<=limit;n+=2){
            Frames::Generator g;g.n=n;seen.clear();frames=0;g.rec(0,arity);
            cout<<arity<<" ports, order "<<n<<", "<<g.leaves<<" leaves, "<<g.valid
                <<" eligible, "<<frames<<" representatives, cumulative coverage "<<inclusions<<", exits "<<caps<<endl;
        }
    }
    cout<<"All checks passed."<<endl;
}

