// Verify four-port reductions for 27 order-18 arm types.
// Input: the exterior table of 218 order-18 seed records.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Mask=uint32_t;
constexpr int P=22, K=27;
constexpr Mask ALL=(1u<<P)-1, CHOICES=(1u<<K)-1;
using Matrix=array<Mask,P>;
const array<int,K> keys{3,4,13,15,17,18,19,21,25,33,35,37,38,41,55,57,61,81,83,84,99,100,123,127,129,215,216};
Matrix direct;
array<Matrix,K+2> H;
array<Mask,P*P> ids;  // bit t iff the indicated pair belongs to matrix t
vector<array<int,3>> words;
void check(bool x,const char* why){if(!x)throw runtime_error(why);}
bool entry(const Matrix& m,int i,int j){return (m[i]>>j)&1u;}
bool subset(const Matrix& m,const Matrix& b){
    for(int i=0;i<P;++i)if(m[i]&~b[i])return false;
    return true;
}
void local(){
    vector<array<int,3>> s;
    for(int b:{0,1})for(int d=b;d<=b+2;d++)
        for(int h=0;h<=(d%3?4:0);h++)s.push_back({b,d,h});
    check(s.size()==P,"state count");
    for(int i=0;i<P;i++)for(int j=0;j<P;j++){
        auto [a,d,h]=s[i];auto [b,e,k]=s[j];
        if(a==b && d!=e && (!d||d==3||!e||e==3||h+k>=5))direct[i]|=1u<<j;
        for(int t=0;t<P;t++){
            auto [c,f,g]=s[t];
            if(d==e && e==f && a+b+c==d && (!d||d==3||(h+k+g==4 && h*k*g==0)))
                words.push_back({i,j,t});
        }
    }
    check(words.size()==74,"vertex count");
}
vector<Matrix> read(const string& path,int expected){
    ifstream in(path);check(bool(in),"table missing");
    string line;
    vector<Matrix> v;
    while(getline(in,line)){
        istringstream parser(line);
        int f,z;string label;Matrix m;
        check(bool(parser>>f>>label>>z)&&(f==0||f==1),"bad header");
        for(auto& a:m){
            check(bool(parser>>a)&&a<=ALL,"bad mask");
            z-=popcount(a);
        }
        check(z==0&&!(parser>>label),"bad cardinality");
        v.push_back(m);
    }
    check(int(v.size())==expected,"table size");
    return v;
}
Mask image(Mask x,const Matrix& M){
    Mask y=0;
    for(;x;x&=x-1)y|=M[countr_zero(x)];
    return y;
}
Mask output(Mask v,Mask w){
    Mask x=0;
    for(auto [i,j,h]:words)if((v>>i&1u)&&(w>>j&1u))x|=1u<<h;
    return x;
}
// Universality means that, facing any of the 27 matrices,
// the leaf can accept every state of the other vertex.
bool universal(Mask x){
    for(int t=0;t<K;t++)if(image(x,H[t])!=ALL)return false;
    return true;
}
struct Group{
    Mask connector,adjacent,types;
    vector<int> states;
};
struct Arm{
    int i,j;
    vector<Group> groups;
    Arm(int a,int b):i(a),j(b){
        map<Mask,vector<int>> g;
        for(int x=0;x<P;x++)for(int y=0;y<P;y++)
            g[output(H[i][x],H[j][y])].push_back(P*x+y);
        for(auto& [s,v]:g){
            Mask z=0;
            for(int t:v)z|=ids[t];
            groups.push_back({s,image(s,direct),z,v});
        }
        sort(groups.begin(),groups.end(),[](auto&a,auto&b){return a.states.size()>b.states.size();});
    }
};
// Delete all pairs of output types that accept a forbidden quadruple.
struct Candidates{
    array<Mask,K> m;
    Mask live=CHOICES;
    Candidates(){m.fill(CHOICES);}
    void remove(Mask x,Mask y){
        for(x&=live;x;x&=x-1){
            int s=countr_zero(x);
            m[s]&=~y;
            if(!m[s])live&=~(1u<<s);
        }
    }
};
bool product(const Arm& l,const Arm& r,int style){
    Candidates f;
    for(auto&g:l.groups)for(auto&h:r.groups)if(!(g.adjacent&h.connector)){
        if(!style)f.remove(g.types,h.types);
        else for(int a:g.states)for(int c:h.states){
            int u=a/P,v=a%P,x=c/P,y=c%P;
            if(style==2)swap(x,y);
            f.remove(ids[u*P+x],ids[v*P+y]);
            if(!f.live)return false;
        }
        if(!f.live)return false;
    }
    return true;
}

int main(int argc,char**argv){
    try{
        check(argc==2,"usage: pairs18 seed218.txt");
        local();
        const auto large=read(argv[1],218);
        for(int i=0;i<K;i++){
            H[i]=large[keys[i]-1];
            for(int a=0;a<P;a++)for(int b=0;b<P;b++)
                if(entry(H[i],a,b))ids[P*a+b]|=1u<<i;
        }
        vector<Arm> arms;
        for(int i=0;i<K;i++)for(int j=i;j<K;j++)arms.emplace_back(i,j);
        int counts[4]{};
        for(size_t i=0;i<arms.size();i++)for(size_t j=i;j<arms.size();j++){
            const auto& l=arms[i];const auto& r=arms[j];
            int z=0;
            while(z<3&&!product(l,r,z))z++;
            counts[z]++;
            if(z==3){
                bool special=false;
                for(int k:{keys[l.i],keys[l.j],keys[r.i],keys[r.j]}){
                    special|=k==3||k==18||k==25;
                }
                check(special,"new exceptional case");
                cout<<keys[l.i]<<" "<<keys[l.j]<<" "<<keys[r.i]<<" "<<keys[r.j]<<'\n';
            }
        }
        cerr<<"Straight "<<counts[0]<<", crossed "<<counts[1]+counts[2]<<", no product "<<counts[3]<<endl;
        check(counts[0]+counts[1]+counts[2]+counts[3]==71631,"case count");
    }catch(const exception& e){cerr<<e.what()<<endl;return 1;}
}
