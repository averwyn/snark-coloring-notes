#include "raw.hpp"
#include <cstdint>
#include <unordered_map>
#include <chrono>
using ZZ=uint64_t;
struct Tri {
 U bits[n][n]{};
 int i,j,total=0;
 bool flag;
 bool subset(const Tri&b)const{
    if(total>b.total)return false;
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(bits[i][j]&~b.bits[i][j])return false;
    return true;
 }
 void recount(){
    total=0;
    for(auto&r:bits)for(U s:r)total+=popcount(s);
 }
};
struct Bits{
 alignas(64) ZZ bit[8]{};
 bool meet(const Bits&o)const{
    ZZ u=0;
    for(int i=0;i<8;i++)u|=bit[i]&o.bit[i];
    return u;
 }
};
struct Tiles{
 Bits m[n];
 explicit Tiles(Tri const&t){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)
      for(U s=t.bits[i][j];s;s&=s-1)
        m[countr_zero(s)].bit[(n*i+j)/64]|=1ull<<((n*i+j)%64);
 }
};
struct Target{
 vector<pair<int,int>> need;
 Target(const Mat&r){
    for(int i=0;i<11;i++)for(int j=0;j<n;j++)
      if(r.test(i,j)&&(!slot[i].a || !r.test(i-1,j))&&(!slot[j].a || !r.test(i,j-1)))
          need.emplace_back(i,j);
    Mat z;
    for(auto [i,j]:need){
      for(int a=i;a<n;a++)if(slot[a].bit==slot[i].bit&&slot[a].d==slot[i].d)
      for(int b=j;b<n;b++)if(slot[b].bit==slot[j].bit&&slot[b].d==slot[j].d){
         z.add(a,b);
         auto x=slot[a],y=slot[b];
         z.add(id[1-x.bit][3-x.d][x.a],id[1-y.bit][3-y.d][y.a]);
      }
    }
    assert(r.subset(z)&&z.subset(r));
 }
 bool pass(const Tiles&a,const Tiles&b)const{
   for(auto [i,j]:need)if(!a.m[i].meet(b.m[j]))return false;
   return true;
 }
};
Tri fork(const vector<Pole>&p,int i,int j,bool outside){
 Tri r;
 Mat a=p[i].outer.transpose(),b=p[j].outer.transpose();
 r.i=i;r.j=j;r.flag=p[i].tait&&p[j].tait;
 for(auto [x,y,z]:words){
   U mask=outside?C.w[z]:(1u<<z);
   for(U s=a.w[x];s;s&=s-1)
     for(U t=b.w[y];t;t&=t-1)
       r.bits[countr_zero(s)][countr_zero(t)]|=mask;
 }
 r.recount();return r;
}
Tri oppose(Tri const&t,const Pole&c){
 Tri r;
 r.i=t.i;r.j=t.j;r.flag=t.flag&&c.tait;
 for(auto [x,u,l]:words)for(auto [y,v,d]:words)
   if(c.outer.test(l,d))r.bits[u][v]|=t.bits[x][y];
 return r;
}
Mat evaluate(const Tiles&a,const Tiles&b){
 Mat r;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(a.m[i].meet(b.m[j]))r.add(i,j);
 return r;
}
void stable(){
 set<pair<string,string>> seen;
 for(int rep=0;rep<30;rep++){
    auto p=ps;int inc=0;
    for(auto&a:p){
      inc+=add({X(a.outer),"X("+a.name+")",a.tait});
      inc+=add({join(a.outer,C),"D("+a.name+")",a.tait});
      for(auto&b:p){
        if(!seen.emplace(a.name,b.name).second)continue;
        auto z=a.inner.mul(C).mul(b.inner);
        if(!(a.tait&&b.tait)){
          bool ok=false;
          for(int j=0;j<n;j++)if((z.w[j]&C.w[j]))ok=true;
          if(!ok){cerr<<"NO CLOSURE "<<a.name<<" "<<b.name<<endl;exit(2);}
        }
        inc+=add({z,"S("+a.name+","+b.name+")",a.tait&&b.tait});
        if(a.name<=b.name)inc+=add({join(a.outer,b.outer),"P("+a.name+","+b.name+")",a.tait&&b.tait});
      }
    }
    cerr<<"small round "<<rep+1<<" new "<<inc<<" total "<<ps.size()<<endl;
    if(!inc)return;
 }
 assert(false);
}
long long exp_count=0;
int diamond(){
 auto p=ps;
 p.insert(p.begin(),Pole({}, "e",true));p[0].outer=C;
 vector<Tri> fs;
 for(int i=0;i<p.size();i++)for(int j=0;j<p.size();j++){
   Tri t=fork(p,i,j,true);
   bool ok=true;
   for(auto&r:fs)if((r.i||r.j||(!i&&!j))&&r.flag==t.flag&&r.subset(t)){ok=false;break;}
   if(!ok)continue;
   for(int l=0;l<fs.size();l++)
     if((i||j||(!fs[l].i&&!fs[l].j))&&fs[l].flag==t.flag&&t.subset(fs[l]))fs[l--]=fs.back(),fs.pop_back();
   fs.push_back(t);
 }
 sort(fs.begin(),fs.end(),[](auto&a,auto&b){return a.total<b.total;});
 cerr<<"forks "<<fs.size()<<" reps "<<p.size()<<endl;
 vector<Tiles> tables;
 for(auto&t:fs)tables.emplace_back(t);
 vector<Target> targets[2];
 for(auto&a:ps)targets[a.tait].emplace_back(a.outer);
 for(auto&ts:targets)sort(ts.begin(),ts.end(),[](auto&a,auto&b){return a.need.size()<b.need.size();});
 int found=0;long long count=0;
 for(int c=0;c<p.size();c++){
   if(c%10==0)cerr<<"center "<<c<<" found "<<found<<endl;
   for(int i=0;i<fs.size();i++)if(c||fs[i].i||fs[i].j){
     auto t=oppose(fs[i],p[c]);Tiles top(t);
     for(int j=i;j<fs.size();j++)if(c||fs[j].i||fs[j].j){
       // terminal swap corresponds exactly to transposition
       count++;
       bool f=t.flag&&fs[j].flag;
       auto& ts=targets[f];bool ok=false;
       for(int a=0;a<ts.size();a++)if(ts[a].pass(top,tables[j])){
          if(a)swap(ts[a],ts[a-1]);ok=true;break;
       }
       if(ok)continue;
       auto in=oppose(fork(p,t.i,t.j,false),p[c]);
       auto down=fork(p,fs[j].i,fs[j].j,false);
       Mat H=evaluate(Tiles(in),Tiles(down));
       Mat outer=evaluate(top,tables[j]);
       auto name="K("+p[t.i].name+","+p[t.j].name+","+p[c].name+","+p[fs[j].i].name+","+p[fs[j].j].name+")";
       Pole a(H,name,f);
       assert(a.outer.subset(outer)&&outer.subset(a.outer));
       assert(!covered(outer,f));
       if(!outer.size()){cerr<<"EMPTY "<<name<<endl;exit(3);}
       if(add(move(a))){targets[f].emplace_back(outer);found++;}
       if(add({H.transpose(),"R("+name+")",f})){targets[f].emplace_back(outer.transpose());found++;}
       cerr<<"found "<<found<<" "<<f<<" "<<outer.size()<<" "<<name<<endl;
     }
   }
 }
 cerr<<"tested "<<count<<" added "<<found<<endl; exp_count+=count;
 return found;
}
void report(string filename){
 ofstream f(filename);
 for(auto&a:ps){
  f<<a.tait<<" "<<a.name<<" "<<a.outer.size();
  for(U v:a.outer.w)f<<" "<<v;f<<endl;
 }
}
#include "extra.hpp" 
int main(int argc,char**argv){
 assert(argc==4);readseeds(argv[1]);
 ifstream extra(argv[2]);
 string g,more;
 assert((extra>>g)&&!(extra>>more));
 Seed h(g);
 Mat r=h.matrix();
 bool ok=h.tait();
 assert(h.m==20&&ok&&C.mul(r).mul(C).size()==426);
 add({r,"H",ok});
 add({r.transpose(),"HR",ok});
 augment(argv[3]);for(int i=1;i<=15;i++){
   stable();
   report("fram"+to_string(i)+".txt");
   for(auto&t:ps)assert(covered(t.outer.transpose(),t.tait));
   if(!diamond()){
      cerr<<"all closed "<<ps.size()<<" tested "<<exp_count<<endl;
      report("finalF.txt");return 0;
   }
 }
 return 2;
}

