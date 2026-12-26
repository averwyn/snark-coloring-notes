// C++20. Check a DIMACS CNF with a text RUP proof. Deletions are ignored.
// No SAT library. Only exact unit propagation can justify a new clause.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
void require(bool b,const string &s){if(!b)throw runtime_error(s);}
using Clause=vector<int>;
struct Checker{
 int n;
 vector<Clause> db;
 vector<vector<int>> watch;
 vector<unsigned char> val;
 vector<int> units,trail;
 bool contradiction=false;
 explicit Checker(int v):n(v),watch(2*n),val(2*n){}
 int enc(long long x){
    require(x!=0 && x>=-n && x<=n,"variable outside input range");
    return 2*(int(x>0?x:-x)-1)+(x<0);
 }
 bool setlit(int x){
    if(val[x^1])return false;
    if(!val[x]){val[x]=1;trail.push_back(x);}
    return true;
 }
 void insert(Clause c){
    if(c.empty()){contradiction=true;return;}
    if(c.size()==1){units.push_back(c[0]);return;}
    int j=int(db.size());
    watch[c[0]].push_back(j);
    watch[c[1]].push_back(j);
    db.push_back(move(c));
 }
 bool conflict(const Clause &claim){
    for(int x:trail)val[x]=0;
    trail.clear();
    if(contradiction)return true;
    for(int x:claim)if(!setlit(x^1))return true;
    for(int x:units)if(!setlit(x))return true;
    for(size_t i=0;i<trail.size();i++){
       int f=trail[i]^1;
       auto &events=watch[f];
       for(size_t j=0;j<events.size();){
          int h=events[j];auto &c=db[h];
          if(c[0]==f)swap(c[0],c[1]);
          if(c[1]!=f)throw runtime_error("watch mismatch");
          if(val[c[0]]){++j;continue;}
          size_t k=2;
          while(k<c.size() && val[c[k]^1])++k;
          if(k==c.size()){
             if(!setlit(c[0]))return true;
             ++j;
          }else{
             swap(c[1],c[k]);
             events[j]=events.back();events.pop_back();
             watch[c[1]].push_back(h);
          }
       }
    }
    return false;
 }
 Clause line(istringstream &s){
   Clause c;long long x;
   while(s>>x){
      if(!x){
         string junk;
         require(!(s>>junk),"junk after clause");
         sort(c.begin(),c.end());
         c.erase(unique(c.begin(),c.end()),c.end());
         return c;
      }
      c.push_back(enc(x));
   }
   throw runtime_error("missing clause terminator");
 }
};
int main(int argc,char **argv){
 try{
    require(argc==3,"usage: rup input.cnf proof.rup");
    ifstream f(argv[1]),g(argv[2]);
    require(f && g,"input error");
    int n=-1,m=-1;
    string z;
    while(getline(f,z)){
       if(z.empty() || z[0]=='c')continue;
       string p,fmt;istringstream s(z);
       require((s>>p>>fmt>>n>>m) && p=="p" && fmt=="cnf" && n>0 && n<10000000 && m>=0,"DIMACS header");
       break;
    }
    require(n>0 && m>=0,"missing DIMACS header");
    Checker c(n);
    int r=0;
    while(getline(f,z)){
       if(z.empty() || z[0]=='c')continue;
       istringstream s(z);c.insert(c.line(s));r++;
    }
    require(r==m,"clause count");
    int step=0;
    while(getline(g,z)){
       if(z.empty()||z[0]=='d'||z[0]=='c')continue;
       istringstream s(z);
       auto a=c.line(s);++step;
       if(!c.conflict(a))throw runtime_error("RUP violation at addition "+to_string(step));
       if(a.empty()){
           cout<<"UNSAT checked: "<<n<<" variables, "<<m<<" clauses, "<<step<<" RUP additions through empty clause"<<endl;
           return 0;
       }
       c.insert(move(a));
    }
    throw runtime_error("no empty clause");
 }catch(exception const&e){cerr<<"Rejected: "<<e.what()<<'\n';return 1;}
}
