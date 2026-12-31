// SPDX-License-Identifier: MIT
// Starting layouts for index 6. Terminals are numbered 0123456789ab.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
constexpr int L=12, N=531441;
constexpr int T[L+1]={1,3,9,27,81,243,729,2187,6561,19683,59049,177147,N};
constexpr char letter[]="0123456789ab";
using Perm=array<unsigned char,L>;
using Edges=vector<pair<int,int>>;
using V=vector<int>;
Perm digit[N];
int weight[N],stock[N],side,capAll;
vector<int> bySize[25];
int value[N];
bool forbidden[N],okword[N];
struct Transform{
    // Four 3-position chunks for faster relabeling.
    int a[4][27] = {};
    Transform(Perm p){
        for(int j=0;j<4;j++)for(int w=0;w<27;w++)
            for(int i=0;i<3;i++)a[j][w]+=digit[w][i]*T[p[3*j+i]];
    }
    int operator()(int z) const{
        return a[0][z%27]+a[1][z/27%27]+a[2][z/729%27]+a[3][z/19683];
    }
};
vector<Perm> group;
vector<Transform> rel;
Edges remap(Edges const &e,Perm const &p){
    Edges s;
    for(auto [a,b]:e)s.emplace_back(min<int>(p[a],p[b]),max<int>(p[a],p[b]));
    sort(s.begin(),s.end());
    return s;
}
void prepare(){
    for(int i=0;i<N;i++)for(int j=0;j<L;j++){
        int b=digit[i][j]=i/T[j]%3;
        stock[i]|=((1<<b)-1)<<(2*j);
        weight[i]+=b;
    }
    Perm order{};
    iota(order.begin(),order.end(),0);
    int pairs[6]={0,1,2,3,4,5};
    do{
        if(side==6 && (any_of(pairs,pairs+3,[&](int x){return (x<3)!=(pairs[0]<3);})))continue;
        for(int s=0;s<64;s++){
            for(int i=0;i<12;i++)order[i]=2*pairs[i/2]+((i&1)^(s>>(i/2)&1));
            group.push_back(order);
            rel.emplace_back(order);
        }
    }while(next_permutation(pairs,pairs+6));
    assert(group.size()==(side==6?4608:46080));
}
set<Edges> reps;
void crossings(int a,Edges &v,int used){
    if(a==side){
        for(auto &g:group)if(remap(v,g)<v)return;
        reps.insert(v);return;
    }
    crossings(a+1,v,used);
    for(int j=side;j<12;j++)if(!(used>>j&1)){
        v.emplace_back(a,j);
        crossings(a+1,v,used|(1<<j));
        v.pop_back();
    }
}
bool precompute(Edges const &e){
    int deg[L]={};
    capAll=N-1;
    for(auto [u,v]:e){
        deg[u]=deg[v]=1;
        capAll-=T[u]+T[v];
    }
    int c[L];
    for(int i=0;i<L;i++)c[i]=2-deg[i];
    fill_n(forbidden,N,false);
    // For each sign evaluate all terminal assignments (binary input),
    // then transform each position from a side to a ternary exit count.
    for(int sign:{-1,1}){
        int target=sign==-1?0:2;
        for(int m=0;m<4096;m++){
            int z=0,t=0,empty=0;
            for(int i=0;i<L;i++)if(m>>i&1){
                z+=T[i];empty+=c[i];
            }
            for(int j=0;j<L;j+=2)t+=sign*((m>>j^m>>(j+1))&1);
            for(auto [u,v]:e)t+=((m>>u^m>>v)&1);
            if(m && t+empty<target)return false;
            value[z]=t;
        }
        for(int i=0;i<L;i++){
            // Higher digits not yet transformed are restricted to 0,1.
            for(int k=0;k<(1<<(L-i-1));k++){
                int top=0;
                for(int j=i+1;j<L;j++)if(k>>(j-i-1)&1)top+=T[j];
                for(int x=top;x<top+T[i];x++){
                    int a=value[x],b=value[x+T[i]];
                    for(int y=0;y<3;y++)value[x+y*T[i]]=min(a+y,b+c[i]-y);
                }
            }
        }
        for(int z=1;z<capAll;z++)if(value[z]<target)forbidden[z]=true;
    }
    for(auto &v:bySize)v.clear();
    fill_n(okword,N,false);
    for(int z=1;z<=capAll;z++){
        if(forbidden[z] || stock[z]&~stock[capAll])continue;
        int t=weight[z],l=0,r=0,ma=0,largest=0;
        if(t<2)continue;
        for(int j=0;j<L;j++){
            int h=digit[z][j];
            if(h)(j<side?l:r)=j;
            if(j<side)ma+=h;
            largest=max(largest,h);
        }
        if((2*ma-t)%3 || (t==3 && largest==2))continue;
        if(t==2){
            bool valid=false;
            for(auto [a,b]:e)if((a==l && (b==r || b==(r^1))) || (a==(l^1) && b==r))valid=true;
            if(!valid)continue;
        }
        bySize[t].push_back(z);okword[z]=true;
    }
    return true;
}
long long layouts=0,roots=0,nodes=0;
int subset[4096]={}, seqword[12];
string code;
void emit(int n){
    int free=0;
    cout<<code;
    for(int i=0;i<n;i++){
        int z=seqword[i];
        cout<<' ';
        bool pairPresent=false;
        for(int k=0;k<L;k++){
            for(int j=0;j<digit[z][k];j++)cout<<letter[k];
            if(k%2 && digit[z][k] && digit[z][k-1])pairPresent=true;
        }
        free+=weight[z]>=4 || (weight[z]==3 && pairPresent);
    }
    cout<<'\n';
    layouts++;
    roots+=1LL<<free;
}
int seen[12][N];
int epoch=0;
bool completeBlock(int start,int end,V const &old,V& next){
    // Only call for tied lengths. Compare the sorted image of that block.
    int temp[12];
    for(int g:old){
        int minimum=1000000;
        for(int i=start;i<end;i++){
            temp[i]=rel[g](seqword[i]);
            minimum=min(minimum,temp[i]);
        }
        if(minimum<seqword[start])return false;
        if(minimum>seqword[start])continue;
        sort(temp+start,temp+end);
        int i=start;
        while(i<end && temp[i]==seqword[i])i++;
        if(i==end)next.push_back(g);
        else if(temp[i]<seqword[i])return false;
    }
    return true;
}
void grow(int n,int rem,V const &stab,int start,V const &old){
    nodes++;
    int total=weight[rem];
    int low=n?weight[seqword[n-1]]:2;
    if(total<low)return;
    assert(n<12 && stab.size());
    int token=++epoch;
    auto choose=[&](int z){
        int t=weight[z];
        if(n && t==low && z<seqword[n-1])return;
        if(stock[z]&~stock[rem])return;
        bool tied=n && t==low;
        if(z==rem){
            seqword[n]=z;
            V out;
            if(!tied || completeBlock(start,n+1,old,out))emit(n+1);
            return;
        }
        if(seen[n][z]==token)return;
        V next;
        for(int j:stab){
            int a=rel[j](z);
            if(a<z)return;
            seen[n][a]=token;
            if(a==z)next.push_back(j);
        }
        for(int i=0;i<1<<n;i++){
            int s=z+subset[i];
            if(forbidden[s])return;
            subset[i+(1<<n)]=s;
        }
        seqword[n]=z;
        if(tied){
            next.clear();
            if(!completeBlock(start,n+1,old,next))return;
            grow(n+1,rem-z,next,start,old);
        }else grow(n+1,rem-z,next,n,stab);
    };
    for(int t=low;t*2<=total;t++){
        if(bySize[t].size() < 1400 || total>15){
            for(int z:bySize[t])choose(z);
        }else{
            // For small residual stock, list subwords directly.
            auto traverse=[&](auto&&self,int i,int r,int h,int z)->void{
                if(!h){if(okword[z])choose(z);return;}
                if(r<h || i<0)return;
                int k=digit[rem][i];
                for(int j=0;j<=min(k,h);j++)self(self,i-1,r-k,h-j,z+j*T[i]);
            };
            traverse(traverse,11,total,t,0);
        }
    }
    if(okword[rem])choose(rem);
}
int main(int argc,char **argv){
    ios::sync_with_stdio(false);
    assert(argc>=2);
    side=stoi(argv[1]);assert(side==6 || side==12);
    prepare();
    Edges e;
    crossings(0,e,0);
    cerr<<"patterns "<<reps.size()<<" group "<<group.size()<<endl;
    int id=0;
    auto start=chrono::steady_clock::now();
    for(auto &E:reps){
        if(argc>=3 && id++!=stoi(argv[2]))continue;
        V st;
        for(int j=0;j<group.size();j++)if(remap(E,group[j])==E)st.push_back(j);
        code.clear();
        for(auto [a,b]:E){code+=letter[a];code+=letter[b];}
        if(code.empty())code="-";
        long long l=layouts,r=roots;
        if(precompute(E))grow(0,capAll,st,0,st);
        cerr<<code<<" stab "<<st.size()<<" layouts "<<layouts-l<<" roots "<<roots-r
            <<" time "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
    }
    cerr<<"TOTAL layouts "<<layouts<<" roots "<<roots<<" nodes "<<nodes<<endl;
}

