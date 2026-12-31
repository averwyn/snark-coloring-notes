// SPDX-License-Identifier: MIT
// A second enumeration using ordered rows, terminal-column comparisons and
// independent isomorphism codes for alternating paths and cycles.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Keep assertions enabled
#endif

using U=unsigned;
using LL=uint64_t;
using Adj=array<int,12>;
using Key=array<unsigned short,18>;
using Path=vector<int>;
struct HKey{
    size_t operator()(const Key&k)const{
        LL a=0;
        for(auto x:k)a=(a^x)*1000003;
        return a;
    }
};
int side;
int shore(int i){return i>=side;}
int number(char c){int d=string("0123456789ab").find(c);assert(d>=0&&d<12);return d;}
U slot(int i){return 1u<<(2*(11-i));}
int countAt(U w,int i){return w/slot(i)%4;}
int sizeOf(U w){return popcount(w&0x555555u)+2*popcount(w&0xaaaaaau);}
U mark(U w){return w|((w>>1)&0x555555u);}
Adj parseEdge(string text){
    Adj a; a.fill(-1);
    if(text!="-"){
        assert(text.size()%2==0);
        for(int k=0;k<text.size();k+=2){
            int i=number(text[k]),j=number(text[k+1]);
            assert(!shore(i)&&shore(j)&&a[i]<0&&a[j]<0);
            a[i]=j;a[j]=i;
        }
    }
    return a;
}
struct Geometry{
    Adj cross;
    vector<vector<Path>> parts;
    int k=0;
    // For each component of the two matchings, store all traversals that
    // start with an uncut edge. Include both directions on a path.
    explicit Geometry(Adj q):cross(q){
        map<int,vector<Path>> paths;
        for(int i=0;i<12;i++){
            Path v;
            int j=i;
            do{
                v.push_back(j);v.push_back(j^1);j=q[j^1];
                assert(v.size()<=12);
            }while(j>=0&&j!=i);
            if(j<0 && q[i]>=0)continue;
            paths[*min_element(v.begin(),v.end())].push_back(v);
        }
        int check=0;
        for(auto &e:paths){
            parts.push_back(e.second);check+=e.second.front().size();
        }
        assert(check==12);k=parts.size();
    }
    Key canonical(const Adj&slots)const{
        // A terminal is colored by its side and one or two incident row names.
        // The delimiter also records path versus cycle and the number of terms.
        Key best;best.fill(65535);
        for(int sw=0;sw<=(side==6);sw++){
            array<array<unsigned short,13>,6> temp{};
            for(int i=0;i<k;i++){
                auto &opts=parts[i];
                auto &line=temp[i];
                auto &first=opts.front();
                line[0]=1024+2*first.size()+int(cross[first[0]]>=0);
                for(int j=1;j<=first.size();j++)line[j]=65535;
                for(auto &v:opts){
                    bool better=false;
                    for(int j=0;j<v.size();j++){
                        int u=v[j],x=((shore(u)^sw)<<8)+slots[u];
                        if(!better && x>line[j+1])break;
                        if(x<line[j+1])better=true;
                        if(better)line[j+1]=x;
                    }
                }
            }
            for(int i=1;i<k;i++)for(int j=i;j>0&&temp[j]<temp[j-1];j--)swap(temp[j],temp[j-1]);
            Key q{};int j=0;
            for(int i=0;i<k;i++)for(int r=0;r<=((temp[i][0]-1024)>>1);r++)q[j++]=temp[i][r];
            assert(j==12+k);best=min(best,q);
        }
        return best;
    }
};
set<Key> signatures;
void matchings(int i,Adj &a){
    if(i==side){signatures.insert(Geometry(a).canonical({}));return;}
    matchings(i+1,a);
    for(int j=side;j<12;j++)if(a[j]<0){
        a[i]=j;a[j]=i;matchings(i+1,a);a[i]=a[j]=-1;
    }
}

struct Audit{
    Geometry geometry;
    U stock=0;
    int freePairs=0;
    vector<int> same;
    U row[12];
    unordered_map<Key,bool,HKey> entries;
    long long listed=0, candidates=0,complete=0,names=0,visits=0;
    // Independent support function for the two cut inequalities.
    // On each path or cycle the cost consists of unary exit penalties
    // and a cost on each edge where the chosen bits differ.
    int least(U selected,int sgn)const{
        int total=0;
        for(auto &options:geometry.parts){
            auto &p=options[0];
            bool cycle=geometry.cross[p.front()]>=0;
            int val=99;
            for(int b=0;b<2;b++){
                int cost[2]={99,99};cost[b]=0;
                for(int j=0;j<p.size();j++){
                    int v=p[j];
                    if(j){
                        int old=cost[0],f=j%2?sgn:1;
                        cost[0]=min(cost[0],cost[1]+f);
                        cost[1]=min(cost[1],old+f);
                    }
                    int x=countAt(selected,v);
                    cost[0]+=x;cost[1]+=countAt(stock,v)-x;
                }
                val=min({val,cost[b],cost[b^1]+int(cycle)});
            }
            total+=val;
        }
        return total;
    }
    unordered_map<U,bool> allowed;
    bool good(U z){
        z=min(z,stock-z);
        if(!z)return true;
        auto pos=allowed.find(z);
        if(pos!=allowed.end())return pos->second;
        bool b=least(z,-1)>=0 && least(z,1)>=2;
        allowed.emplace(z,b);return b;
    }
    bool base_ok()const{
        for(int s=1;s<4096;s++){
            int e=0,m=0;
            for(int i=0;i<12;i++)if(s>>i&1){
                int j=geometry.cross[i];
                e+=countAt(stock,i)+(j>=0&&!((s>>j)&1));
                m+=!((s>>(i^1))&1);
            }
            if(e<m || e+m<2)return false;
        }
        return true;
    }
    explicit Audit(string text):geometry(parseEdge(text)){
        int last[2]={-1,-1};
        for(int i=0;i<12;i++){
            stock+=slot(i)*(geometry.cross[i]<0?2:1);
            if(i%2==0 && geometry.cross[i]<0 && geometry.cross[i+1]<0){
                freePairs|=1<<i;
                if(last[shore(i)]>=0)same.push_back(last[shore(i)]*16+i);
                last[shore(i)]=i;
            }
        }
    }
    // A row ordering invariant restricts the row permutations to be tried.
    // Hash collisions merely allow more permutations. Final keys are exact.
    Key code(int n){
        LL colors[12]={},vtx[12]={};
        for(int i=0;i<12;i++)vtx[i]=geometry.cross[i]<0?13:29;
        for(int j=0;j<n;j++)colors[j]=sizeOf(row[j]);
        auto mix=[](LL x)->LL{
            x= (x^(x>>30))*0xbf58476d1ce4e5b9ULL;
            x= (x^(x>>27))*0x94d049bb133111ebULL;
            return x^(x>>31);
        };
        int vx[24],rx[24],arcs=0;
        for(int j=0;j<n;j++)for(int i=0;i<12;i++)for(int h=0;h<countAt(row[j],i);h++){
            vx[arcs]=i;rx[arcs++]=j;
        }
        for(int r=0;r<4;r++){
            LL v[12],w[12]={};
            for(int i=0;i<12;i++){
                int x=geometry.cross[i];
                v[i]=mix(vtx[i])+17*mix(vtx[i^1])+(x<0?0:23*mix(vtx[x]));
            }
            for(int i=0;i<arcs;i++){
                v[vx[i]]+=31*mix(colors[rx[i]]);
                w[rx[i]]+=37*mix(vtx[vx[i]]);
            }
            for(int i=0;i<12;i++)vtx[i]=v[i];
            for(int j=0;j<n;j++)colors[j]=w[j]+41*mix(colors[j]);
        }
        int order[12];
        for(int j=0;j<n;j++){
            order[j]=j;
            for(int h=j;h>0 && colors[order[h-1]]>colors[order[h]];h--)swap(order[h],order[h-1]);
        }
        int first[12],last[12],ties=0;
        for(int j=0;j<n;){
            int h=j+1;
            while(h<n && colors[order[j]]==colors[order[h]])h++;
            if(h>j){first[ties]=j;last[ties++]=h;}
            j=h;
        }
        Key best;best.fill(65535);
        do{
            Adj slots{};
            for(int j=0;j<n;j++){
                U w=row[order[j]];
                while(w){
                    int i=11-countr_zero(w)/2;
                    slots[i]=slots[i]*16+j+1;
                    w-=slot(i);
                }
            }
            best=min(best,geometry.canonical(slots));names++;
            int i=0;
            while(i<ties&&!next_permutation(order+first[i],order+last[i]))i++;
            if(i==ties)break;
        }while(true);
        return best;
    }
    void read(string str){
        istringstream input(str);string part;input>>part;
        assert(parseEdge(part)==geometry.cross);
        int n=0;
        Adj left{};
        for(int i=0;i<12;i++)left[i]=countAt(stock,i);
        while(input>>part){
            assert(n<12);
            U z=0;
            for(char c:part){
                int i=number(c);assert(--left[i]>=0);z+=slot(i);
            }
            row[n++]=z;
        }
        assert(left==Adj{} && n);
        bool fresh=entries.emplace(code(n),false).second;
        assert(fresh);listed++;
    }
    bool feasible(U w,int size)const{
        int a=0;
        for(int j=0;j<side;j++)a+=countAt(w,j);
        if((size-2*a)%3)return false;
        if(size==2){
            int i=0,j=side;
            while(countAt(w,i)==0)i++;
            while(countAt(w,j)==0)j++;
            auto &m=geometry.cross;
            return m[i]==j||m[i]==(j^1)||m[i^1]==j;
        }
        return size!=3 || !(w&0xaaaaaau);
    }
    // For each untouched matching pair, compare the columns of its
    // ends. Compare the two-column words for successive untouched pairs
    // on a shore. Ties are passed to the next row. This is a subgroup
    // only. Crossings are kept pointwise fixed.
    U sets[4096]={};
    void visit(int step,U left,int prior,int ties,int groups){
        visits++;
        int total=sizeOf(left),low=step?sizeOf(row[step-1]):2;
        int upper=total/2;
        if(total<low)return;
        auto test=[&](U w,int t){
            if(t<low || (step && t==low && w>row[step-1]) || !feasible(w,t))return;
            int keep=ties,keep2=groups;
            for(int c=ties;c;c&=c-1){
                int x=countr_zero(unsigned(c));
                int u=countAt(w,x),v=countAt(w,x+1);
                if(u<v)return;
                if(u!=v)keep^=1<<x;
            }
            for(int c=groups;c;c&=c-1){
                int x=countr_zero(unsigned(c));
                int u=same[x]/16,v=same[x]%16;
                int a=w/slot(u+1)%16, b=w/slot(v+1)%16;
                if(a<b)return;
                if(a!=b)keep2^=1<<x;
            }
            assert(step<12);
            row[step]=w;
            if(w==left){
                complete++;
                auto p=entries.find(code(step+1));
                if(p==entries.end()){
                    cerr<<"missing";
                    for(int j=0;j<=step;j++){
                        cerr<<" ";for(int i=0;i<12;i++)cerr<<string(countAt(row[j],i),"0123456789ab"[i]);
                    }
                    cerr<<endl;
                    throw runtime_error("uncovered orbit");
                }
                p->second=true;return;
            }
            for(int i=0;i<(1<<step);i++){
                U z=w+sets[i];
                if(!good(z))return;
                sets[i+(1<<step)]=z;
            }
            visit(step+1,left-w,t,keep,keep2);
        };
        test(left,total);
        if(low>upper)return;
        auto choose=[&](auto&&self,int i,int t,U w,int available)->void{
            if(t+available<low || t>upper || (step && t+available==low && w>row[step-1]))return;
            if(!available || t==upper){test(w,t);return;}
            int k=countAt(left,i);
            for(int j=0;j<=k;j++){
                if((i&1)&&(ties>>(i-1)&1)&&j>countAt(w,i-1))continue;
                self(self,i+1,t+j,w+slot(i)*j,available-k);
            }
        };
        choose(choose,0,0,0,total);
    }
    void execute(){
        if(base_ok())visit(0,stock,0,freePairs,(1<<same.size())-1);
        for(auto &x:entries)assert(x.second);
        assert(entries.size()==listed);
    }
};
int main(int argc,char**argv){
    assert(argc>=3);side=stoi(argv[2]);assert(side==6||side==12);
    Adj a;a.fill(-1);matchings(0,a);
    cerr<<"Crossing shapes "<<signatures.size()<<endl;
auto start=chrono::steady_clock::now();
    ifstream in(argv[1]);assert(in);
    string line,prev;
    Audit* active=nullptr;
    long long total=0;
    auto end=[&]{
        if(!active)return;
        Key q=active->geometry.canonical({});
        assert(signatures.erase(q)==1);
        active->execute();total+=active->listed;
        cout<<prev<<" orbits "<<active->listed<<" ordered representatives "<<active->complete
            <<" leaves of canonicalization "<<active->names<<" nodes "<<active->visits
            <<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
        delete active;active=nullptr;
    };
    while(getline(in,line)){
        string s=line.substr(0,line.find(' '));
        if(argc>=4 && s!=argv[3])continue;
        if(s!=prev){end();active=new Audit(s);prev=s;}
        active->read(line);
    }
    end();
    if(argc==3)assert(signatures.empty());
    cout<<"Verified "<<total<<" layouts."<<endl;
}

