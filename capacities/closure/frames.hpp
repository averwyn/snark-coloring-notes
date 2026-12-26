#include <map>
namespace frames {
constexpr int L=5;
constexpr int W=11;
constexpr int AR=4;
constexpr int N=24;
int encode(int x,int len){
    return (x>>5)*W+((x&7)?1+(((x>>3)&3)-1)*L+len-1:0);
}
int decode(int i){
    if(i%W==0)return i?56:0;
    int l=(i%W-1)%L+1, d=(i%W-1)/L+1;
    return (i/W)*32 + d*8 + l;
}
int id(int i){
    int q=decode(i),a=q&7,b=q>>5,d=(q>>3)&3;
    if(!a)return b?21:0;
    return b*10+1+(d-1)*5+5-a;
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
};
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
            if(v<4){
               int u=v^1;
               if(!ord[u]){if(!self(self,u,v))return false;low[v]=min(low[v],low[u]);}
               else low[v]=min(low[v],ord[u]);
            }
            return v==0||low[v]<ord[v];
        };
        return visit(visit,0,-1)&&steps==n;
    }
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

}
