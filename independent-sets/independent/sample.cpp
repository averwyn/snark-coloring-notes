// C++20. Read simple cubic graphs in short graph6 format, one file per argument.
// For each vertex, one of 8 possible assignments to its three incident edges.
// Propagate arc consistency, then verify each solution from the original edges.
#include <array>
#include <bit>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <fstream>
#include <string>
#include <vector>
using namespace std;
using byte_t=unsigned char;
constexpr int N=62;
byte_t compatible[3][3][256];
struct Puzzle {
    int n, adj[N][3], pos[N][3], solution[N]; uint64_t nodes=0;
    using Domain=array<byte_t,N>;
    bool read(const string& line){
        for(unsigned char ch:line)if(ch<63||ch>126)abort();
        if(line.empty() || (n=line[0]-63)<4 || n>N || int(line.size())!=1+(n*(n-1)/2+5)/6) abort();
        int deg[N]={},p=0;
        for(int v=1;v<n;v++)for(int u=0;u<v;u++,p++)
            if((line[1+p/6]-63) & (32>>(p%6))){
                int i=deg[u]++,j=deg[v]++;
                if(i>=3 || j>=3)abort();
                adj[u][i]=v; adj[v][j]=u; pos[u][i]=j; pos[v][j]=i;
            }
        for(int i=0;i<n;i++) if(deg[i]!=3) abort();
        for(int i=0;i<n;i++)for(int j:adj[i])for(int k:adj[j])for(int l:adj[k])if(l==i)return false;return true;
    }
    bool solve(Domain d,int z,int mode){
        nodes++;
        uint64_t q=1ULL<<z;
        while(q){
            int u=countr_zero(q); q &= q-1;
            for(int i=0;i<3;i++){
                int v=adj[u][i], j=pos[u][i];
                int a=d[v]&compatible[i][j][d[u]];
                if(!a)return false;
                if(a!=d[v]){d[v]=a; q|=1ULL<<v;}
            }
            if(mode){
                for(int h=0;h<4;h++){
                    int v=h==3?u:adj[u][h],count=0,sp=-1;
                    for(int x:adj[v])if(d[x]&129){++count;sp=x;}
                    int need=mode==1?2:1;
                    if(count<need){
                        if(!(d[v]&129))return false;
                        if(d[v]&126){d[v]&=129;q|=1ULL<<v;}
                    }else if(count==need && !(d[v]&129)){
                        for(int x:adj[v])if((d[x]&129)&&(d[x]&126)){d[x]&=129;q|=1ULL<<x;}
                    }
                }
            }
        }
        int k=-1, m=9;
        for(int i=0;i<n;i++){
            int s=popcount(d[i]);
            if(s>1 && s<m){k=i;m=s;if(s==2)break;}
        }
        if(k<0){
            for(int u=0;u<n;u++)solution[u]=countr_zero(d[u]);
            if(mode==3 || mode>=4){
                unsigned long long seen=0;
                for(int u=0;u<n;u++)if(!(seen>>u&1)&&!(d[u]&129)){
                    int deg=0,size=0;
                    unsigned long long q=1ULL<<u;
                    while(q){
                        int v=countr_zero(q);q&=q-1; seen|=1ULL<<v;size++;
                        for(int x:adj[v])if(!(d[x]&129)){
                            deg++;
                            if(!(seen>>x&1))q|=1ULL<<x;
                        }
                    }
                    if(deg!=2*(size-1) || (mode>=4&&size>mode-1))return false;
                }
            }
            return true;
        }
        for(int a=d[k];a;){
            int b=(a&129)? ((a&129)&-(a&129)) : (a&-a);
            d[k]=b; a-=b;
            if(solve(d,k,mode))return true;
        }
        return false;
    }
    bool check(int mode){
        Domain d; d.fill(255); d[0]=15;
        if(!solve(d,0,mode))return false;
        int w[N]={};
        for(int u=0;u<n;u++)for(int i=0;i<3;i++){
            int v=adj[u][i], b=(solution[u]>>i)&1;
            if(b!=((solution[v]>>pos[u][i])&1))abort();
            w[u]+=b;
        }
        for(int u=0;u<n;u++)for(int v:adj[u])if(w[u]==w[v])abort();
        if(mode)for(int u=0;u<n;u++)if(w[u]==1||w[u]==2){
            int r=0;for(int x:adj[u])r+=w[x]%3==0;
            if(r<(mode==1?2:1))abort();
        }
        // Verify the residual component order and edge count using only the sums.
        bool seen[N]={};
        for(int i=0;i<n;i++)if(w[i]%3 && !seen[i]){
            int queue[N]={i},size=1,twice=0; seen[i]=true;
            for(int j=0;j<size;j++)for(int v:adj[queue[j]])if(w[v]%3){
                twice++;
                if(!seen[v]){seen[v]=true;queue[size++]=v;}
            }
            if(mode>=3 && twice!=2*(size-1))abort();
            if(mode>=4 && size>=mode)abort();
        }
        return true;
    }
};
int main(int argc,char** argv){
    if(argc<3 || atoi(argv[1])<3)return 2;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int m=1;m<256;m++)
        for(unsigned a=0;a<8;a++)if(m&(1<<a))for(unsigned b=0;b<8;b++)
            if(((a>>i)&1)==((b>>j)&1) && popcount(a)!=popcount(b))compatible[i][j][m]|=1<<b;
    for(int t=2;t<argc;t++){
        ifstream f(argv[t]);if(!f)return 1;
        int total=0,bad=0,failed[4]={};uint64_t mx=0;
        int mode=atoi(argv[1]);
        while(f){
            vector<string> rows; string s;
            while(rows.size()<16384&&getline(f,s)){
                if(!s.empty()&&s.back()=='\r')s.pop_back();
                if(s.starts_with(">>graph6<<"))s.erase(0,10);
                if(!s.empty())rows.push_back(s);
            }
            vector<int> flags(rows.size());
            #pragma omp parallel for schedule(dynamic,32) reduction(max:mx)
            for(int i=0;i<int(rows.size());i++){
                Puzzle p;if(!p.read(rows[i]))abort();
                if(!p.check(mode)){
                    flags[i]=1;
                    if(!p.check(2))flags[i]=2;
                    if(!p.check(0))flags[i]=3;
                }
                mx=max(mx,p.nodes);
            }
            for(int i=0;i<int(rows.size());i++){
                if(flags[i]>=0){++total; if(flags[i]>0){++bad;printf("%d %s\n",flags[i],rows[i].c_str());}failed[flags[i]]++;}
            }
        }
        printf("%s mode %d graphs %d bad %d still maximal %d unrestricted %d impossible %d nodes %llu\n",argv[t],mode,total,bad,failed[1],failed[2],failed[3],(unsigned long long)mx);fflush(stdout);
    }
}
