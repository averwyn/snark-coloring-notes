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
    profiles[h.profile]++;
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
   long long frames=0;
   for(int n=5;n<=15;n+=2){
       const auto before3=stcounts[3],before4=stcounts[4];
       Generator g;g.n=n;g.rec(0,3);
       cout<<"order "<<n<<", tested "<<g.leaves<<", eligible "<<g.valid
           <<", three classes "<<stcounts[3]-before3<<", four classes "<<stcounts[4]-before4<<endl;
       frames+=g.valid;
   }
   assert(frames==52619);
   profiles[singleton()]++;
   cout<<"Distinct profiles including singleton "<<profiles.size()<<endl;
   assert(profiles.size()==179);
   long long proj[4]={};
   constexpr U lambda_mask=3733425u;
   U common=(1u<<22)-1;
   for(auto [a,na]:profiles){
      U combined=0;
      for(U f:a){
         combined|=f;
         for(U requested:{P,Nmask,lambda_mask,U(P&Nmask&lambda_mask)}){
            bool ok=false;
            for(U z=f;z;z&=z-1)if(!(M[countr_zero(z)]&~requested))ok=true;
            assert(ok);
         }
      }
      common&=combined;
      assert(!(lambda_mask&~combined));
      int cls=(combined==(1u<<22)-1)?0:((P|Nmask)&~combined)==0?1:
               ((P&~combined)==0||(Nmask&~combined)==0)?2:3;
      proj[cls]+=na;
      if(cls==2) assert(combined==P);
      if(cls==3)assert((a==Profile{3719168,3733425,3733425,1585}));
   }
   assert(common==lambda_mask);
   cout<<"Common output "<<common<<", common input "<<(P&Nmask&lambda_mask)<<endl;
   cout<<"Free-position offers with multiplicity, all / Y / one / neither: "
       <<proj[0]<<" "<<proj[1]<<" "<<proj[2]<<" "<<proj[3]<<endl;
   assert(proj[0]==52597&&proj[1]==20&&proj[2]==2&&proj[3]==1);
   long long stats[4]={},large[4]={},fans[2]={};
   for(auto [a,na]:profiles){
      for(auto [b,nb]:profiles){
         U bad=0,p=0,q=0;
         for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(!accepts(a[i],b[j])){
            bad|=1u<<(4*i+j);
            p|=1u<<(popcount(U(i))%2);
            q|=1u<<(popcount(U(j))%2);
         }
         int c=bad==0?0:popcount(bad)==2?1:2;
         if(c==1)assert(bad==(bad&-bad)+((1u<<15)>>countr_zero(bad)));
         if(c==2&&popcount(p)!=1&&popcount(q)!=1){
            assert(a==singleton() && b==singleton() && na==1 && nb==1);
            for(int i=0;i<16;i++)if((popcount(U(i))%2)||i==0||i==15)
               assert(!(bad>>i&1));
            c=3;
         }
         stats[c]++;large[c]+=na*nb;
      }
      for(U x:{P,Nmask}){
         auto b=marked(x);
         U bad=0,p=0;
         for(int i=0;i<4;i++)for(int j=0;j<2;j++)if(!accepts(a[i],b[j])){
            bad|=1u<<(2*i+j);
            p|=1u<<(popcount(U(i))%2);
         }
         if(bad)assert(popcount(p)==1);
         fans[bool(bad)]+=na;
      }
   }
   cout<<"Cubic pairs by test (full, NAE, pair parity, two singletons):"<<endl;
   for(int i=0;i<4;i++)cout<<"case "<<i<<" profiles "<<stats[i]<<", with multiplicities "<<large[i]<<endl;
   assert(large[0]+large[1]+large[2]+large[3]==(frames+1)*(frames+1));
   cout<<"Cubic with degree-two input, full "<<fans[0]<<", pair parity "<<fans[1]<<endl;
   cout<<"All signature checks passed."<<endl;
}
