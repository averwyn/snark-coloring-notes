// C++20. Verify cycle closure for the edge cover theorem directly from the exterior relations.
// This program has no SAT or graph-library dependency.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Bits=uint32_t;
constexpr int q=22;
void require(bool test,const char *why) { if(!test)throw runtime_error(why); }
struct State{int b,d,h;};
vector<State> states;
struct Matrix{
    array<Bits,q> r{};
    bool has(int i,int j)const{return (r[i]>>j)&1;}
    void set(int i,int j){r[i]|=1u<<j;}
    bool in(const Matrix& t)const{
        for(int i=0;i<q;i++)if(r[i] & ~t.r[i])return false;
        return true;
    }
    bool same(const Matrix&t)const{return r==t.r;}
    int count()const{
        int s=0;for(Bits u:r)s+=popcount(u);return s;
    }
    Matrix tr()const{
        Matrix t;
        for(int i=0;i<q;i++)for(int j=0;j<q;j++)if(has(i,j))t.set(j,i);
        return t;
    }
    bool closes()const{
        for(int i=0;i<q;i++)if(has(i,i))return true;
        return false;
    }
    Matrix operator*(const Matrix& t)const{
        Matrix z;
        for(int k=0;k<q;k++){
            Bits a=t.r[k];
            if(a)for(int i=0;i<q;i++)if(has(i,k))z.r[i]|=a;
        }
        return z;
    }
    bool rectangle(Bits a,Bits b)const{
        for(int i=0;i<q;i++)if((a>>i&1)&&(b&~r[i]))return false;
        return true;
    }
};
Matrix direct;
vector<array<int,3>> vertex;
void init(){
    for(int b=0;b<2;b++)for(int d=b;d<=b+2;d++)
        for(int h=0;h<=(d%3?4:0);h++)states.push_back({b,d,h});
    require(states.size()==22,"states");
    for(int i=0;i<q;i++)for(int j=0;j<q;j++){
        auto [a,d,h]=states[i];auto [b,e,k]=states[j];
        if(a==b&&d!=e&&(d%3==0||e%3==0||h+k>=5))direct.set(i,j);
        for(int m=0;m<q;m++){
            auto [c,f,l]=states[m];
            if(d==e&&e==f&&a+b+c==d&&(d%3==0||(h+k+l==4&&h*k*l==0)))
                vertex.push_back({i,j,m});
        }
    }
    require(vertex.size()==74,"vertex words");
}
Matrix turn(Bits p){
    Matrix v;
    for(auto [i,j,m]:vertex)if((p>>m)&1)v.set(i,j);
    return v;
}
struct Family{
    vector<Matrix> a;
    bool insert(const Matrix& x){
        for(const auto& b:a)if(b.in(x))return false;
        erase_if(a,[&](const Matrix& b){return x.in(b);});
        a.push_back(x);
        return true;
    }
    bool covers(const Matrix&x)const{
        for(const auto& b:a)if(b.in(x))return true;
        return false;
    }
    void sortsmall(){
        sort(a.begin(),a.end(),[](auto&x,auto&y){return x.count()<y.count();});
    }
    size_t size()const{return a.size();}
};
vector<Matrix> profiles;
vector<int> flags;
void read(const string& path){
    ifstream f(path);
    require(bool(f),"cannot open profiles");
    int t,c;string name;
    while(f>>t){
        require((t==0||t==1)&&bool(f>>name>>c),"invalid row");
        Matrix m;
        for(auto&x:m.r)require((f>>x)&&x<(1u<<q),"row mask");
        require(m.count()==c,"cardinality");
        profiles.push_back(m);flags.push_back(t);
    }
    require(f.eof(),"parse error");
    for(size_t i=0;i<profiles.size();i++){
        auto m=profiles[i].tr();
        bool ok=false;for(size_t j=0;j<profiles.size();j++)if(m.same(profiles[j])&&flags[i]==flags[j])ok=true;
        require(ok,"missing transposed profile");
    }
}
Family product(const Family& a,const Family& b){
    Family c;
    for(const auto& u:a.a)for(const auto& v:b.a)c.insert(u*v);
    c.sortsmall();
    return c;
}
void test(const vector<Bits>& masks,bool allowDirect){
    Family v,expanded;
    for(auto mask:masks){
        require(mask>0&&mask<(1u<<q),"palette");
        v.insert(turn(mask));
    }
    int eligible=0,non=0;
    cout<<"eligible row numbers (one based)";
    for(size_t i=0;i<profiles.size();i++){
        const auto&m=profiles[i];
        bool ok=false;
        for(auto a:masks)for(auto b:masks)if(m.rectangle(a,b))ok=true;
        if(ok){eligible++;non+=!flags[i];cout<<" "<<i+1;}
        expanded.insert(m);
    }
    cout<<"\nprofiles "<<profiles.size()<<", eligible "<<eligible<<", of which non-Tait "<<non<<endl;
    auto options=expanded;
    if(allowDirect)options.insert(direct);
    auto step=product(v,options);
    auto pairs=product(step,step);
    auto triples=product(pairs,step);
    cout<<"relations "<<options.size()<<", vertex matrices "<<v.size()<<", steps "<<step.size()
        <<", pairs "<<pairs.size()<<", triples "<<triples.size()<<endl;
    auto special=product(v,expanded);
    int missed=0;
    // A triangle may be rotated so that an expanded edge comes last.
    for(auto &x:pairs.a)for(auto &y:special.a)if(!(x*y).closes())missed++;
    cout<<"failures with a replaced edge in a triangle "<<missed<<endl;
    require(!missed,"closed test for triangles");
    Family old=allowDirect?product(triples,step):triples;
    unsigned long long attempts=0;
    for(int i=0;i<100;i++){
       for(const auto&x:old.a)require(x.closes(),"missing diagonal");
       Family next=old;
       unsigned add=0;
       for(const auto&x:old.a)for(const auto&y:step.a){
           ++attempts;
           auto z=x*y;
           require(z.closes(),"missing diagonal in extension");
           if(next.insert(z))add++;
       }
       cout<<"round "<<i<<" stored "<<old.size()<<" accepted "<<add<<endl;
       if(!add){
           // Every retained product has a diagonal entry. For each right
           // extension by a step, a subset is already retained.
           cout<<"verified closure on "<<old.size()<<" matrices, "<<attempts<<" products"<<endl;
           return;
       }
       next.sortsmall();old=move(next);
    }
    throw runtime_error("no fixed point");
}
int main(int argc,char**argv){
    try{
        init();
        read("profiles.txt");
        require(profiles.size()==131,"wrong profile count");
        read("seed/seed218.txt");
        require(profiles.size()==349,"wrong seed count");
        cout<<"Cycle verification. Global indices 132-349 refer to seed rows 1-218."<<endl;
        test({2099005,2099129,4065278,4124673},true);
        cout<<"Cycle tests passed"<<endl;
    }catch(const exception&e){cerr<<e.what()<<endl;return 1;}
}
