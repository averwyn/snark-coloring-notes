#include <set>
// Verification for substitutions at the degree-three vertices on one side.
// Derived from the ordered-port generator and bit search in Exit/alternate.
// Compile with g++ -O3 -std=c++20 GuardTriples.cpp -o guard and run ./guard.
#include <array>
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error Keep assertions enabled.
#endif
using namespace std;
using U=unsigned;
constexpr U P=3995577,Nmask=4122429;
constexpr int AR=3,N=18,L=5;
struct State{int b,d,h;};
State st[22];
int flip[22];
U M[22];
vector<array<int,3>> words;
using Profile=array<U,4>;
map<Profile,long long> profiles;
long long stcounts[5]={};
int id(int b,int d,int h){
   for(int i=0;i<22;i++)if(st[i].b==b && st[i].d==d && st[i].h==h)return i;
   abort();
}
void init(){
   int z=0;
   for(int b=0;b<=1;b++)for(int d=b;d<=b+2;d++)for(int h=0;h<(d%3?5:1);h++)st[z++]={b,d,h};
   assert(z==22);
   for(int i=0;i<22;i++){
      auto [a,d,h]=st[i];
      flip[i]=id(1-a,3-d,h);
      for(int j=0;j<22;j++){
         auto [b,e,k]=st[j];
         if(a==b&&d!=e&&(!(d*e%3)||h+k>=5))M[i]|=1u<<j;
         for(int l=0;l<22;l++){
            auto [c,f,t]=st[l];
            if(d==e&&e==f&&d==a+b+c&&(!(d%3)||(h+k+t==4&&!min({h,k,t}))))words.push_back({i,j,l});
         }
      }
   }
   assert(words.size()==74);
}
int sat_classes(const Profile&a){
   int s=0;
   for(int k=0;k<4;k++)s+=a[k]&1;
   for(int k=0;k<4;k++)for(int i=0;i<22;i++)
      assert(((a[k]>>i)^(a[k^3]>>flip[i]))%2==0);
   return s;
}
// P[2*x+y] records the feasible exterior states at port 0 if saturated
// exterior vertices at positions 1,2 have bits x,y, respectively.
Profile singleton(){
   Profile a{};
   for(auto [i,j,k]:words)
      if(st[j].d%3 && st[k].d%3)a[st[j].b*2+st[k].b]|=M[i];
   assert(sat_classes(a)==3);
   return a;
}
array<U,2> marked(U x){
   array<U,2> a{};
   for(auto [i,j,k]:words)
      if(st[j].d%3 && (x>>k&1))a[st[j].b]|=M[i];
   for(auto v:a)assert((v&1)&&(v>>21));
   return a;
}
bool accepts(U x,U y){
   for(auto [i,j,k]:words)if((x>>i)&(y>>j)&1 && st[k].d%3)return true;
   return false;
}
bool has_square(const U *a,int n){
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)
     if(popcount(a[i]&a[j])>=2)return true;
   return false;
}
// Adjoin one vertex to the three terminals. Enumerate all shores
// not containing the added vertex by a boundary recurrence.
bool eligible(const U *a,int n){
   U x[N];
   copy(a,a+n,x);
   x[n]=7;
   for(int j=0;j<3;j++)x[j]|=1<<n;
   if(!has_square(x,n+1))return false;
   unsigned char cut[1<<15];cut[0]=0;
   for(U w=1;w+1<(1u<<n);w++){
       auto y=w&(w-1);
       cut[w]=cut[y]+3-2*popcount(x[countr_zero(w)]&y);
       if(y&&cut[w]<=3)return false;
   }
   return true;
}
struct Fragment{
    int n=0,nbr[N][3]={},rev[N][3]={},deg[N]={};

    
    Fragment(int nn,const unsigned*a){
        n=nn;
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
    Profile profile{};
    array<array<U,22>,2> tab{};
    bool reverse_ok=false;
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
if(!(d[0]%3) && !(d[1]%3) && !(d[2]%3))reverse_ok=true;
        if(d[2]%3){
            // At slot 2 only saturated exterior vertices are used.
            int cap[2]={};
            for(int j=0;j<2;j++)if(d[j]%3 && degree[j]<2)cap[j]=L-weight[root(j)];
            bool together=cap[0] && cap[1] && root(0)==root(1);
            auto emit=[&](int h0,int h1){
                int s=id(b[0]>>2,d[0],h0),t=id(b[1]>>2,d[1],h1),z=b[2]>>2;
                for(U w=M[s];w;w&=w-1)tab[z][countr_zero(w)]|=M[t];
                for(U w=M[flip[s]];w;w&=w-1)tab[z^1][countr_zero(w)]|=M[flip[t]];
            };
            if(together){
                assert(cap[0]==cap[1]);
                for(int h=0;h<=cap[0];h++)emit(h,cap[0]-h);
            }else emit(cap[0],cap[1]);
        }

        if(d[1]%3 && d[2]%3){
           int q=(b[1]>>2)*2+(b[2]>>2);
           int budget=(d[0]%3 && degree[0]<2)?L-weight[root(0)]:0;
           int state=id(b[0]>>2,d[0],budget);
           profile[q]|=M[state];
           profile[q^3]|=M[flip[state]];
        }
        return 0;
    }
    unsigned adj[N]={};
    using D=array<unsigned char,N>;
    inline static unsigned char good[3][3][256]={};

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
            return false;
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

// Normalize each slot so 00 is the other pair for which saturation 0 fails.
// The bit flips on these two arguments are independent of each other.
Profile normalize(const Profile&a){
    assert(sat_classes(a)==3);
    int k=0;
    while(a[k]&1)k++;
    Profile b{};
    for(int i=0;i<4;i++)b[i]=a[i^k];
    assert(!(b[0]&1) && (b[0]>>21) && (b[3]&1) && !(b[3]>>21));
    for(int i:{1,2})assert((b[i]&1)&&(b[i]>>21));
    return b;
}
int value(const Profile&a){
    if(a[3]==1585)return -2;
    if(a[0]==4194302 && a[1]==4194303 && a[2]==4194303)return 4;
    if(a[0]==4194302 && min(a[1],a[2])==4126719 && max(a[1],a[2])==4194237)return 3;
    return 0;
}
bool mixed(U x,U y,U z){
    for(auto [i,j,k]:words)
        if(st[i].d%3 && (x>>i)&(y>>j)&(z>>k)&1)return true;
    return false;
}
bool repairs(const Profile&a,const Profile&b,const Profile&c){
    for(int i=1;i<=3;i++)for(int j=1;j<=3;j++)
        if((i==3||j==3)&&!mixed(a[0],b[i],c[j]))return false;
    return true;
}
using Pair=array<array<U,22>,2>;
bool strong(const Profile&p){return p[0]==4194302;}
set<Pair> primary,secondary;
set<U> peripheral;
int weak=0;
void groups(int n,const U*a){
    int p[]={0,1,2};
    do{
        U b[N]={};
        auto perm=[&](int i){return i>=3?i:p[i];};
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)
            if(a[perm(i)]>>perm(j)&1)b[i]|=1u<<j;
        Fragment h(n,b);h.enumerate_fast();
        Profile slots[3];
        slots[0]=normalize(h.profile);
        profiles[slots[0]]++;
        for(int t=1;t<=2;t++){
            U c[N]={};
            auto rot=[&](int i){return i>=3?i:(i+t)%3;};
            for(int i=0;i<n;i++)for(int j=0;j<n;j++)
                if(b[rot(i)]>>rot(j)&1)c[i]|=1u<<j;
            Fragment k(n,c);k.enumerate_fast();
            slots[t]=normalize(k.profile);
        }
        int v=strong(slots[0])+strong(slots[1])+strong(slots[2]);
        assert(v>0);
        if(v==1){
            assert(h.reverse_ok);
            weak++;
            if(strong(slots[0]))for(auto x:h.profile)peripheral.insert(x);
        }
        if(!strong(slots[2])){
           secondary.insert(h.tab);
           if(v==2)primary.insert(h.tab);
        }
    }while(next_permutation(p,p+3));
}
// The two side positions at the tips are independent.
bool disjoint(const Pair&a,int z,U p,U q){
    for(int b:{0,21})for(auto [i,j,k]:words)
      if((p>>j)&(M[k]>>b)&1)
        for(auto [s,t,u]:words)
          if((q>>t)&(M[u]>>b)&(a[z][i]>>s)&1)return true;
    return false;
}
// The two side positions at the tips belong to a common piece.
bool shared(const Pair&a,int z,const Pair&d,int w){
    for(int b:{0,21})for(auto [i,j,k]:words)
      if((M[k]>>b)&1)
        for(auto [s,t,u]:words)
          if((M[u]>>b)&(a[z][i]>>s)&(d[w][j]>>t)&1)return true;
    return false;
}
Pair single_pair(){
    Pair p{};
    for(auto [i,j,k]:words)for(int z=0;z<=1;z++)if((M[k]>>(21*z))&1)
       for(U w=M[i];w;w&=w-1)p[z][countr_zero(w)]|=M[j];
    return p;
}
struct Generator{
 int n;
 unsigned a[N]={};
 int deg[N]={};
 long long leaves=0,nodes=0,valid=0;
 void leaf(){
    if(!eligible(a,n))return;
    valid++;
    Fragment h(n,a);
    h.enumerate_fast();
    int s=sat_classes(h.profile);
    assert(s>=3);
    stcounts[s]++;
    if(s==3)groups(n,a);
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
int main(){
    init();
    for(int n=5;n<=15;n+=2){
        Generator g;g.n=n;g.rec(0,3);
        cout<<"order "<<n<<", eligible "<<g.valid<<endl;
    }
    assert(stcounts[3]==72);
    auto star=normalize(singleton());
    profiles[star]++;
    assert(profiles.size()==13);
    int checked=0;
    for(auto [a,k]:profiles)if(strong(a))for(auto [b,l]:profiles){
        assert(repairs(a,b,star)||repairs(b,star,a)||repairs(star,a,b));
        for(U x:{P,Nmask,3733425u}){
            assert(mixed(a[0],b[3],x)||mixed(b[0],a[3],x));
            marked(x);
        }
        checked++;
    }
    cout<<"Strong slot pair checks "<<checked<<", weak frame permutations with reverse witnesses "<<weak<<endl;
    set<U> input={P,Nmask,3733425u};
    for(U y:star)input.insert(y);
    secondary.insert(single_pair());
    cout<<"Primary tables "<<primary.size()<<", shared side tables "<<secondary.size()
        <<", independent masks "<<input.size()<<", extra masks "<<peripheral.size()<<endl;
    auto masks=input;
    masks.insert(peripheral.begin(),peripheral.end());
    int same=0,apart=0,switched=0;
    for(auto&a:primary)for(int z=0;z<=1;z++)for(int x:{0,21})for(int y:{0,21}){
        if(a[z][x]>>y&1)continue;
        assert((a[z][21-x]>>(21-y))&1);
        for(auto&d:secondary)for(int w=0;w<=1;w++)if(d[w][x]>>y&1){
            assert(shared(a,z,d,w));
            same++;
        }
        for(U p:masks)for(U q:masks)if((input.count(p)||input.count(q))&&((p>>x)&(q>>y)&1)){
            apart++;
            if((p>>(21-x))&(q>>(21-y))&1){switched++;continue;}
            assert(disjoint(a,z,p,q));
        }
    }
    cout<<"Shared cases "<<same<<", independent cases "<<apart<<", including "<<switched<<" simultaneous flips"<<endl;
    cout<<"All checks passed."<<endl;
}
