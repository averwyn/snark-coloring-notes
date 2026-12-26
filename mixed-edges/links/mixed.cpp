// Mixed joins at three positions. Compiler with 128-bit integer support.
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using Mask=__uint128_t;
using W=uint32_t;
const int S=22;
int bit(Mask m){return uint64_t(m)?countr_zero(uint64_t(m)):64+countr_zero(uint64_t(m>>64));}
int wt(Mask m){return popcount(uint64_t(m))+popcount(uint64_t(m>>64));}
struct Pole{
 bool tait;
 string name;
 W col[22][22];
 W partial[22][22];
 vector<array<int,3>> triples;
};
vector<Pole> P;
struct D{
 W r[22];
 bool t;
 int key;
 bool sub(const D&b)const{for(int i=0;i<S;i++)if(r[i]&~b.r[i])return false;return true;}
};
vector<D> db;
W C[22];int code[22];
int main(int argc,char**argv){
 assert(argc==3);

 auto recode=[](int i){return i%11==0?(i?0:11):(1-i/11)*11+1+(1-(i%11-1)/5)*5+(i%11-1)%5;};
 for(int i=0;i<S;i++){
   int b=i/11,a=i%11,d=a?1+(a-1)/5:3*b,h=a?1+(a-1)%5:0;
   code[i]=a?b*10+1+(d-1)*5+5-h:b*21;
   for(int j=0;j<S;j++){
     int q=j/11,x=j%11,e=x?1+(x-1)/5:3*q,t=x?1+(x-1)%5:0;
     if(b==q&&d!=e&&h+t<=5)C[i]|=1u<<j;
   }
 }
 ifstream f(argv[1]);assert(f);
 int k=0,flag,size;string name;
 while(f>>flag>>name>>size){
     D r{};r.key=++k;r.t=flag;W q[22];
     for(auto&x:q){f>>x;assert(f&&x<(1u<<22));}
     for(int i=0;i<S;i++)for(int j=0;j<S;j++)if(q[code[i]]>>code[j]&1)r.r[i]|=1u<<j;
     for(int i=0;i<22;i++)for(int j=0;j<22;j++)assert((r.r[i]>>j&1)==(r.r[recode(i)]>>recode(j)&1));
     bool keep=true;for(auto &b:db)if(b.sub(r)){keep=false;break;}
     if(keep)db.push_back(r);
 }
 assert(k==131&&db.size()==74);
 for(auto&x:db){
    bool ok=false;
    for(auto&y:db){
       bool same=true;for(int i=0;i<S;i++)for(int j=0;j<S;j++)if((x.r[i]>>j&1)!=(y.r[j]>>i&1))same=false;
       if(same)ok=true;
    }
    assert(ok);
 }
 ifstream fp(argv[2]);assert(fp);
 while(fp>>flag>>name>>size){
    Pole a{};a.tait=flag;a.name=name;
    for(int i=0;i<S;i++)for(int j=0;j<S;j++){
      auto&z=a.col[i][j];fp>>z;
      assert(fp&&z<(1u<<22));if(!z)continue;
      for(W x=C[i];x;x&=x-1)for(W y=C[j];y;y&=y-1)a.partial[countr_zero(x)][countr_zero(y)]|=z;

    }
    for(int i=0;i<S;i++)for(int j=0;j<S;j++)for(W w=a.col[i][j];w;w&=w-1)
       assert(a.col[recode(i)][recode(j)]>>recode(countr_zero(w))&1);
    P.push_back(move(a));
 }

 assert(P.size()==6110);
 struct Min{
   W e[11][22];
   int size=0;
   string n;
   int r;
   bool sub(const Min&b)const{
     if(size>b.size)return false;
     for(int i=0;i<11;i++)for(int j=0;j<22;j++)if(e[i][j]&~b.e[i][j])return false;
     return true;
   }
 };
 vector<Min> reduced;
 D direct{};direct.key=0;copy_n(C,22,direct.r);
 db.insert(db.begin(),direct);

 for(int w=0;w<db.size();w++){
   auto&d=db[w];int count=0;
   for(auto&p:P){
     Min y{};y.r=d.key;
     for(int i=0;i<11;i++)for(int j=0;j<22;j++){
       for(W z=p.partial[i][j];z && y.e[i][j]!=(1u<<22)-1;z&=z-1)y.e[i][j]|=d.r[countr_zero(z)];
       y.size+=popcount(y.e[i][j]);
     }
     bool ok=false;
     for(int k=0;k<reduced.size();k++)if(reduced[k].sub(y)){ok=true;if(k>4)swap(reduced[k],reduced[k/2]);break;}
     if(ok)continue;
     count++;

     {
       erase_if(reduced,[&](auto&b){return y.sub(b);});y.n=p.name;
       reduced.push_back(move(y));
     }
   }
   if(!w||w%20==0)cerr<<w<<" key "<<d.key<<" added "<<count<<" keep "<<reduced.size()<<endl;
 }

 assert(reduced.size()==10396);
 size_t genuine=reduced.size();
 // Only use the single vertex as the first side, with its own decoration.
 // The distinct second side may have a bare or decorated middle arm.
 Pole vertex{};vertex.name="v";
 auto vd=[](int i){return i%11?(i%11-1)/5+1:3*(i/11);};
 auto vh=[](int i){return i%11?4-(i%11-1)%5:0;};
 int words=0;
 for(int i=0;i<22;i++)for(int j=0;j<22;j++)for(int l=0;l<22;l++){
    if(vd(i)!=vd(j)||vd(i)!=vd(l)||vd(i)!=i/11+j/11+l/11)continue;
    if(vd(i)%3&&(vh(i)+vh(j)+vh(l)!=4||min({vh(i),vh(j),vh(l)})))continue;
    vertex.col[i][j]|=1u<<l;words++;
 }
 assert(words==74);
 P.push_back(move(vertex));
 for(int i=1;i<db.size();i++){
    Min d{};d.n="v";d.r=db[i].key;reduced.push_back(d);
 }
 vector<Pole> A,B;
 vector<array<W,S>> leg;
 for(auto&d:db){
   // M times the upper residual of the outer relation.
   array<W,S> t{};
   if(!d.key){for(int i=0;i<S;i++)t[i]=1u<<i;}
   else{
     for(int u=0;u<S;u++)for(int v=0;v<S;v++){
       bool valid=true;
       for(W x=C[u];x;x&=x-1)if(C[v]&~d.r[countr_zero(x)])valid=false;
       if(valid)for(W x=C[u];x;x&=x-1)t[countr_zero(x)]|=1u<<v;
     }
   }
   for(int i=0;i<S;i++){
      W r=0;
      for(W x=t[i];x;x&=x-1)r|=C[countr_zero(x)];
      assert(r==d.r[i]);
   }
   leg.push_back(t);
 }
 map<string,int> idx;for(int i=0;i<P.size();i++)idx[P[i].name]=i;
 int q=0;
 for(auto&d:reduced){
    if(d.r)q++;
    int z=0;while(db[z].key!=d.r)z++;
    Pole &r=P[idx.at(d.n)];
    Pole a{},b{};
    a.name=b.name=d.n+":"+to_string(d.r);
    for(int i=0;i<S;i++)for(int j=0;j<S;j++){
      for(W x=r.col[i][j];x;x&=x-1){
         W y=leg[z][countr_zero(x)];
         for(W p=y;p;p&=p-1){
             int l=countr_zero(p);
             a.col[l][i]|=1u<<j;
             b.col[i][l]|=1u<<j;
         }
      }
    }
    // Keep only a normalized half of A, by bit complement on all terminals.
    for(int i=0;i<S;i++)for(int j=0;j<S;j++){
      if(i<11)for(W x=a.col[i][j];x;x&=x-1)a.triples.push_back({i,j,countr_zero(x)});
      if(b.col[i][j])for(W x=C[i];x;x&=x-1)for(W y=C[j];y;y&=y-1)b.partial[countr_zero(x)][countr_zero(y)]|=b.col[i][j];
    }
    auto rank=[](int i){return (i%11==0?10:5-(i%11-1)%5);};
    sort(a.triples.begin(),a.triples.end(),[&](auto u,auto v){
       return rank(u[0])+rank(u[1])+rank(u[2])>rank(v[0])+rank(v[1])+rank(v[2]);
    });
    A.push_back(move(a));if(d.n!="v")B.push_back(move(b));
 }
 cerr<<"retained "<<genuine<<" decorated "<<q-74<<" star options "<<A.size()-genuine<<endl;
 assert(B.size()==genuine&&A.size()==genuine+74);
 db.erase(db.begin()); // The third link is always expanded.
 vector<W> index(1u<<22,W(-1)),patterns;
 for(auto&b:B)for(auto&r:b.partial)for(auto&t:r)if(index[t]==W(-1)){
    index[t]=patterns.size();patterns.push_back(t);
 }
 assert(db.size()<128);
 Mask tab[22][22]{},full=0;
 for(int k=0;k<db.size();k++){
    full|=Mask(1)<<k;
    for(int i=0;i<S;i++)for(W x=db[k].r[i];x;x&=x-1)tab[i][countr_zero(x)]|=Mask(1)<<k;
 }
 vector<array<Mask,S>> sample(patterns.size());
 for(int j=0;j<int(patterns.size());j++)for(int i=0;i<S;i++){
    Mask &c=sample[j][i];
    for(W x=patterns[j];x;x&=x-1)c|=tab[i][countr_zero(x)];
 }
 cerr<<"patterns "<<patterns.size()<<endl;
 for(auto&b:B)for(auto&r:b.partial)for(auto&t:r)t=index[t];
 long long count=0,fail=0;
 for(auto&a:A)for(auto&b:B){
    auto bad=full;
    for(auto [i,j,k]:a.triples){
       bad&=~sample[b.partial[i][j]][k];if(!bad)break;
    }
    count+=db.size();
    for(;bad;bad&=bad-1){
       auto &r=db[bit(bad)];
       fail++;if(fail<35)cerr<<"FAIL "<<a.name<<" "<<b.name<<" "<<r.key<<endl;
    }
 }
 cerr<<count<<" tests, failures "<<fail<<endl;
 assert(count==1ll*10470*10396*74&&fail==0);
}
