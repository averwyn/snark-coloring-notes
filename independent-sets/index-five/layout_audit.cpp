// Independent C++20 index-five layout enumeration.  No headers or code
// from the first generator are needed.  Build with -O3 -std=c++20.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using P=array<unsigned char,10>;
using Key=array<uint16_t,6>;
using Shape=pair<int,int>; // total length, number of right-side incidences
constexpr int N=59049;
constexpr int T[]={1,3,9,27,81,243,729,2187,6561,19683};
using Vec=vector<uint16_t>;
int mark[N], id[N], rankOf[N], decodeRank[N];
P digits[N];
map<Shape,Vec> buckets;
vector<Shape> shapes;
vector<Vec*> candidates;
vector<Vec> cache;
void require(bool b,const string &msg){if(!b)throw runtime_error(msg);}
// Sort only the nonzero prefix.  The tail is empty padding.
void sortKey(Key &k){
    for(int i=1;i<6 && k[i];i++)
        for(int j=i;j>0 && k[j]<k[j-1];j--)swap(k[j],k[j-1]);
}
void words(){
    for(int z=0;z<N;z++){
        int h=0,r=0,m=0;
        for(int i=0;i<10;i++){
            int a=digits[z][i]=z/T[i]%3;
            if(i>=8)r+=a;
            h+=a;m=max(m,a);
            mark[z]|=((1<<a)-1)<<(2*i);
        }
        if(h>=3 && (h-2*r)%3==0 && (h!=3 || m==1))
            buckets[{h,r}].push_back(z);
    }
    int k=0;
    for(auto &[s,v]:buckets){
        for(auto z:v){
            id[z]=int(shapes.size());
            rankOf[z]=++k;
            decodeRank[k]=z;
        }
        shapes.push_back(s);candidates.push_back(&v);
    }
    cache.resize(shapes.size()*N);
}
Vec const& eligible(int z,int s){
    auto &out=cache[s*N+z];
    if(out.empty()){
        for(auto x:*candidates[s])if(!(mark[x]&~mark[z]))out.push_back(x);
        // Cache an empty result by the sentinel zero (never a word).
        if(out.empty())out.push_back(0);
    }
    return out;
}
vector<P> group(){
    P e; iota(e.begin(),e.end(),0);
    vector<P> g{e};set<P> have{e};
    // Generate the action by endpoint transpositions and swaps of
    // consecutive left pairs, without iterating permutations of pairs.
    for(size_t i=0;i<g.size();i++)for(int j=0;j<8;j++){
        P x=g[i];
        if(j<5)swap(x[2*j],x[2*j+1]);
        else {int a=2*(j-5);swap(x[a],x[a+2]);swap(x[a+1],x[a+3]);}
        if(have.insert(x).second)g.push_back(x);
    }
    require(g.size()==768,"wrong group size");
    return g;
}
string remap(const string &e,P p){
    if(e=="-")return e;
    vector<string> arcs;
    for(size_t i=0;i<e.size();i+=2)
        arcs.push_back(string(1,char(48+p[e[i]-48]))+char(48+p[e[i+1]-48]));
    sort(arcs.begin(),arcs.end());
    string out;for(auto&t:arcs)out+=t;
    return out;
}
map<string,vector<P>> representatives(){
    vector<P> g=group();
    vector<int> nb;
    for(int x=0;x<256;x++)
        if(popcount(unsigned(x))<=1 || x==(3<<(2*(countr_zero(unsigned(x))/2))))nb.push_back(x);
    require(nb.size()==13,"neighbor choices");
    set<string> raw;
    for(int a:nb)for(int b:nb){
        string t;
        for(int i=0;i<8;i++){
            if(a>>i & 1)t+=string(1,char(48+i))+'8';
            if(b>>i & 1)t+=string(1,char(48+i))+'9';
        }
        raw.insert(t.empty()?"-":t);
    }
    map<string,vector<P>> reps;
    require(raw.size()==169,"crossing pattern count");
    while(!raw.empty()){
        auto e=*raw.begin();
        auto &stab=reps[e];size_t before=raw.size();
        for(auto p:g){
            auto f=remap(e,p);
            if(f==e)stab.push_back(p);
            raw.erase(f);
        }
        require((before-raw.size())*stab.size()==g.size(),"crossing orbit");
    }
    return reps;
}
struct Relabel {
    uint16_t lo[243]={},hi[243]={};
    explicit Relabel(P p){
        for(int a=0;a<243;a++)for(int j=0;j<5;j++){
            lo[a]+=digits[a][j]*T[p[j]];
            hi[a]+=digits[a][j]*T[p[j+5]];
        }
    }
    int operator()(int z) const {return lo[z%243]+hi[z/243];}
};
struct Trial {
    string e;
    int cap=N-1,L=16,R=4;
    vector<pair<int,int>> cross;
    bool bad[N]={};bool baseline=true;
    long long raw=0,roots=0;
    vector<Key> good;
    explicit Trial(string name):e(name){
        if(e!="-")for(size_t i=0;i<e.size();i+=2){
            int a=e[i]-48,b=e[i+1]-48;
            cross.push_back({a,b});
            cap-=T[a]+T[b];
            L--;R--;
        }
        precompute();
    }
    // Switches of an arbitrary subfamily of whole words give a count z_i
    // of switched incidences at each label i.  For fixed z, minimize the
    // costs q - m and q + m over the ten boundary bits.  Here m counts
    // split uncut pairs, q counts split crossing edges and split exits.
    // Fix the last two bits first.  The four remaining pairs now separate.
    // If no word is switched, exclude the unchanged boundary by keeping
    // a flag for whether a one has been used. For nonempty proper word
    // families, even constant boundary assignments have cost at least 3.
    bool obstructs(int z)const{
        int diff[8][2]={};
        for(auto [a,b]:cross)diff[a][b-8]=1;
        for(int right=0;right<4;right++){
            auto exitCost=[&](int i,int v){
                return v ? digits[cap][i]-digits[z][i] : digits[z][i];
            };
            int b=right&1,c=right>>1;
            int fixed=exitCost(8,b)+exitCost(9,c);
            for(int sign:{-1,1}){
                int target=sign<0?0:2;
                int val=fixed+sign*(b^c);
                int zero=right?99:val,nonzero=right?val:99;
                for(int i=0;i<8;i+=2){
                    auto node=[&](int j,int a){
                        return exitCost(j,a)+diff[j][0]*(a^b)+diff[j][1]*(a^c);
                    };
                    int u=node(i,0),v=node(i,1),s=node(i+1,0),t=node(i+1,1);
                    int off=u+s,on=min({u+t+sign,v+s+sign,v+t});
                    nonzero=min(nonzero+min(off,on),zero+on);
                    zero+=off;
                }
                if(nonzero<target || (z && zero<target))return true;
            }
        }
        return false;
    }
    void precompute(){
        baseline=!obstructs(0);
        for(int z=1;z<cap;z++)if(!(mark[z]&~mark[cap]))
            bad[z]=obstructs(z);
    }
    // Choose the multiset of word shapes first, without symmetry pruning.
    // For equal shapes impose only nondecreasing ternary word codes.
    int form[6]={},chosen[6]={};
    Key key{};
    void accept(int n){
        raw++;
        if(!baseline)return;
        // Complementation allows omitting the last word.
        int sum[32]={};
        for(int j=0;j<n-1;j++)for(int t=0;t<(1<<j);t++){
            int z=sum[t]+chosen[j];if(bad[z])return;
            sum[t+(1<<j)]=z;
        }
        good.push_back(key);roots+=1LL<<n;
    }
    void fill(int i,int n,int rem){
        int s=form[i],lower=i && form[i-1]==s?chosen[i-1]:1;
        if(i==n-1){
            if(rem<lower || !rankOf[rem] || id[rem]!=s)return;
            chosen[i]=rem;key[i]=rankOf[rem];accept(n);return;
        }
        auto &opts=eligible(rem,s);
        auto it=lower_bound(opts.begin(),opts.end(),lower);
        for(;it!=opts.end();++it){
            int q=*it;chosen[i]=q;key[i]=rankOf[q];fill(i+1,n,rem-q);
        }
    }
    void shape(int i,int low,int l,int r){
        if(l+r==0){key.fill(0);fill(0,i,cap);return;}
        if(l+r<3 || i==6)return;
        for(int s=low;s<int(shapes.size());s++){
            auto [t,b]=shapes[s];int a=t-b;
            if(t>l+r)break;
            if(a>l || b>r || (l+r!=t && l+r<2*t))continue;
            form[i]=s;shape(i+1,s,l-a,r-b);
        }
    }
    Key parse(vector<string> const&w)const{
        require(w.size() && w.size()<=6 && is_sorted(w.begin(),w.end()),"bad input word order");
        Key ans{};int rem=cap,j=0;
        for(auto &word:w){
            require(is_sorted(word.begin(),word.end()),"bad character order");
            int z=0;
            for(char c:word){
                int i=c-48;
                require(0<=i && i<10 && digits[rem][i],"label or multiplicity");
                rem-=T[i];z+=T[i];
            }
            require(rankOf[z],"bad word in input");
            ans[j++]=rankOf[z];
        }
        require(!rem,"missing labels");sortKey(ans);
        return ans;
    }
    void compare(vector<vector<string>> const&input,vector<P> const&stab){
        vector<Relabel> action;for(auto p:stab)action.emplace_back(p);
        vector<Key> expected;expected.reserve(input.size()*stab.size());
        vector<Key> orb;orb.reserve(stab.size());
        long long repRoots=0;
        for(auto &w:input){
            auto a=parse(w);
            orb.clear();
            repRoots+=1LL<<w.size();
            for(auto &p:action){
                Key b{};
                for(size_t j=0;j<w.size();j++){
                    int code=p(decodeRank[a[j]]);
                    b[j]=rankOf[code];
                }
                sortKey(b);orb.push_back(b);
            }
            sort(orb.begin(),orb.end());
            orb.erase(unique(orb.begin(),orb.end()),orb.end());
            require(stab.size()%orb.size()==0,"bad stabilizer action");
            expected.insert(expected.end(),orb.begin(),orb.end());
        }
        sort(expected.begin(),expected.end());
        require(adjacent_find(expected.begin(),expected.end())==expected.end(),"duplicate input orbit: "+e);
        good.reserve(expected.size());
        shape(0,0,L,R);
        sort(good.begin(),good.end());
        require(adjacent_find(good.begin(),good.end())==good.end(),"independent enumeration repeated: "+e);
        if(good!=expected){
            cerr<<"Mismatch on "<<e<<" found "<<good.size()<<" expected "<<expected.size()<<endl;
            throw runtime_error("coverage disagreement");
        }
        cout<<e<<" "<<stab.size()<<" "<<raw<<" "<<good.size()<<" "<<input.size()<<" "<<repRoots<<" "<<roots<<endl;
    }
};
int main(int argc,char**argv){
    try{
        bool matching=argc==3 && string(argv[2])=="--matching";
        require(argc==2 || matching,"Usage: layout_audit valid5.txt [--matching]");
        auto start=chrono::steady_clock::now();
        words();auto reps=representatives();
        ifstream stream(argv[1]);require(bool(stream),"cannot read file");
        map<string,vector<vector<string>>> lines;
        string ln;
        while(getline(stream,ln)){
            if(!ln.empty() && ln.back()=='\r')ln.pop_back();
            require(!ln.empty(),"blank line");
            istringstream in(ln);string e,t;in>>e;
            require(reps.count(e),"unexpected crossing representative: "+e);
            vector<string>w;while(in>>t)w.push_back(t);
            lines[e].push_back(w);
        }
        size_t nr=0,ng=0,nn=0,allRaw=0,allGood=0,sr=0,nPatterns=0;
        cout<<"E stab labeled_raw labeled_valid representatives parity_roots labeled_parity_roots"<<endl;
        for(auto &[name,stab]:reps){
            if(matching && set<char>(name.begin(),name.end()).size()!=name.size())continue;
            Trial f(name);f.compare(lines[name],stab);
            nPatterns+=768/stab.size();
            nr+=f.raw;ng+=f.good.size();nn+=lines[name].size();
            allRaw+=f.raw*(768/stab.size());allGood+=f.good.size()*(768/stab.size());
            for(auto &w:lines[name])sr+=1ULL<<w.size();
        }
        cout<<"Total on crossing representatives: "<<nr<<" raw, "<<ng<<" valid, "<<nn<<" layout orbits, "<<sr<<" parity roots.\n";
        cout<<"Total on "<<nPatterns<<" labeled crossing patterns: "<<allRaw<<" raw, "<<allGood<<" valid.\n";
        cout<<"All input orbits are disjoint and their expansions agree exactly.\n";
        cerr<<"seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
    }catch(exception const&x){
        cerr<<"FAIL: "<<x.what()<<endl;return 1;
    }
}
