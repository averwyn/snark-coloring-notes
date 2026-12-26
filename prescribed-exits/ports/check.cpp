// P5 offers on connected triangle-free graphs with ordered ports.
// Compile as C++20. Assertions are part of this verification.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <map>
using namespace std;
using U=unsigned;
constexpr U P=3995577,NM=4122429,X=P&NM,T=P|NM,FULL=(1u<<22)-1;
constexpr int N=24,L=5;
U out_mask[64], entry[64];
int id(int code){
    int b=code>>5,d=(code>>3)&3,l=code&7;
    if(d%3==0){assert(l==0&&d==3*b);return b?21:0;}
    assert(1<=l&&l<=5);
    return 10*b+1+(d-1)*5+5-l;
}
void init(){
    int state[22],cnt=0;
    for(int b=0;b<=1;b++)for(int d=b;d<=b+2;d++)
        for(int h=0;h<(d%3?5:1);h++){
            int code=b*32+d*8+(d%3?5-h:0);
            assert(id(code)==cnt);state[cnt++]=code;
        }
    assert(cnt==22&&X==3991353&&T==4126653);
    for(int a:state){
        entry[a]=1u<<id(a);
        for(U m:{P,NM,X})assert(((m>>id(a))^(m>>id(a^56)))%2==0);
        for(int b:state)
            if(!((a^b)&32)&&(a>>3)!=(b>>3)&&(a&7)+(b&7)<=L)
                out_mask[a]|=1u<<id(b);
    }
}
template<int AR>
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
    // Domain singleton indices are the three incidence bits at each vertex.
    int b[N],d[N],parent[N],weight[N],degree[N];
    unsigned adj[N]={};
    using D=array<unsigned char,N>;
    inline static unsigned char good[3][3][256]={};
    static constexpr int COUNT=(1<<(AR-1));
    U masks[COUNT+1]={};
    static U choice(int z,int i){return z==COUNT?X:(z>>(i-1)&1?P:NM);}
    bool intersection=true;
    int pending=COUNT;
    void record(){
        // Recompute the components of the induced graph on mixed vertices.
        for(int i=0;i<n;i++)parent[i]=i,weight[i]=1,degree[i]=0;
        auto root=[&](int x){while(x!=parent[x])x=parent[x];return x;};
        for(int i=0;i<n;i++)if(d[i]%3){
            for(int j=0;j<deg[i];j++){
                int h=nbr[i][j];
                if(h>=i||!(d[h]%3))continue;
                degree[h]++;degree[i]++;
                int x=root(i),y=root(h);
                assert(x!=y);weight[x]+=weight[y];parent[y]=x;
            }
        }
        int code[AR]={},opposite[AR]={};
        for(int i=0;i<AR;i++){
            int l=!(d[i]%3)?0:degree[i]==2?L:weight[root(i)];
            code[i]=32*(b[i]>>2)+8*d[i]+l;
            if(l&&l<L)for(int j=0;j<i;j++)
                if((code[j]&7)&&(code[j]&7)<L&&root(j)==root(i)){
                    assert(!opposite[j]&&!opposite[i]);
                    opposite[j]=i;opposite[i]=-1;
                }
        }
        auto emit=[&](auto&& self,int i)->void{
            if(i==AR){
                U available=out_mask[code[0]]|out_mask[code[0]^56];
                for(int z=intersection?COUNT:0;z<=(intersection?COUNT:COUNT-1);z++)if(masks[z]!=FULL){
                    bool ok=true;
                    for(int h=1;h<AR;h++)
                        if(!(choice(z,h)&entry[code[h]])){ok=false;break;}
                    if(ok){
                        masks[z]|=available;
                        if(z<COUNT&&masks[z]==FULL)--pending;
                    }
                }
                return;
            }
            if(opposite[i]>0){
                int j=opposite[i],p=code[i]&7;
                assert((code[j]&7)==p);
                for(int t=0;t<=L-p;t++){
                    code[i]+=t;code[j]+=L-p-t;
                    self(self,i+1);
                    code[i]-=t;code[j]-=L-p-t;
                }
            }else self(self,i+1);
        };
        emit(emit,0);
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
        // The input sets require h>=1 on every mixed input port.
        // X requires h>=2, so two mixed input ports cannot be adjacent.
        constexpr U inputs=(1u<<AR)-2;
        for(U f=live&inputs;f;f&=f-1){
            U m=adj[countr_zero(f)]&live;
            if(popcount(m)>1||(intersection&&(m&inputs)))return false;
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
            for(int i=0;i<n;i++){b[i]=countr_zero(unsigned(domain[i]));d[i]=popcount(unsigned(b[i]));}
            record();
            return intersection?masks[COUNT]==FULL:pending==0;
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
        // A full intersection offer proves fullness for every P/N choice.
        search(domain,1u);
        if(masks[COUNT]==FULL){
            fill(masks,masks+COUNT,FULL);
        }else{
            intersection=false;
            search(domain,1u);
        }
    }
};

template<int AR>
struct Generator{
 int n;
 unsigned a[N]={};
 int deg[N]={};
 long long valid=0;
 map<U,long long> all[2];
 void leaf(){
    // The graph is connected. No bridge cuts off a shore with no terminal.
    unsigned reached=1u,todo=1u;
    while(todo){int u=countr_zero(todo);todo&=todo-1;todo|=a[u]&~reached;reached|=a[u];}
    if(popcount(reached)<n)return;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(a[i]>>j&1){
      unsigned seen=1u,q=1u;
      while(q){int u=countr_zero(q);q&=q-1;unsigned e=a[u]; if(u==i)e^=1u<<j;if(u==j)e^=1u<<i;if(u<AR)e|=(1u<<AR)-1;q|=e&~seen;seen|=e;}
      if(popcount(seen)<n)return;
    }
    valid++;
    Fragment<AR> h(n,a);
    h.enumerate_fast();
    for(int i=0;i<=h.COUNT;i++){
        ++all[i==h.COUNT][h.masks[i]];
        if(i!=h.COUNT){
            assert(!(T&~h.masks[i]));
            if(h.masks[i]!=FULL){
                assert(h.masks[i]==T);
                assert((AR==3&&n==13)||(AR==5&&n==11));
            }
        }
        assert(!(h.masks[h.COUNT]&~h.masks[i]));
    }
 }
 void rec(int v,int size){

    if(v==n){leaf();return;}
    int need=(v<AR?2:3)-deg[v];
    if(need<0 || need>2)return;

    auto choose=[&](auto&&self,int lo,int t)->void{
       if(size+t<=n){
          auto old=a[v];int d=deg[v];
          for(int i=size;i<size+t;i++){
             a[v]|=1u<<i;deg[v]++;a[i]=1u<<v;deg[i]=1;
          }
          bool ok=true;
          // Order successive interior vertices with the same earlier neighbors.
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
          // Among equal earlier columns select an initial segment.
          if(i>AR&&a[i]==a[i-1]&&i>lo)continue;
          a[i]|=1u<<v;a[v]|=1u<<i;deg[v]++;deg[i]++;
          self(self,i+1,t-1);
          a[i]^=1u<<v;a[v]^=1u<<i;deg[v]--;deg[i]--;
       }
    };
    choose(choose,v+1,need);
 }
};

template<int AR>
void verify(int max_n){
    constexpr long long expected[10]={0,0,70748,94778,142964,210472,270249,265590,153720,20160};
    long long cases=0,exceptional=0;
    for(int n=AR;n<=max_n;n+=2){
        Generator<AR> g;g.n=n;g.rec(0,AR);
        cout<<AR<<" ports  n="<<n<<"  generated "<<g.valid;
        for(int i=0;i<2;i++){
            cout<<(i?"   intersection":"   P/N");
            for(auto [m,freq]:g.all[i])cout<<"  "<<m<<" x "<<freq;
        }
        cout<<endl;
        cases+=g.valid;exceptional+=g.all[0][T];
    }
    assert(cases==expected[AR]&&exceptional==(AR==3?1:AR==5?12:0));
}
int main(){
    init();
    verify<2>(16);
    verify<3>(15);
    verify<4>(14);
    verify<5>(13);
    verify<6>(12);
    verify<7>(11);
    verify<8>(10);
    verify<9>(9);
    cout<<"All P/N outputs contain the union."<<endl;
}

