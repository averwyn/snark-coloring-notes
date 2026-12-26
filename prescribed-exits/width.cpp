// Bipolar vertex orders of cutwidth at most four. No external tables.
// The final round forbids additions, so each transition must already be covered.
#ifdef NDEBUG
#error This checker needs assertions
#endif
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
#include <deque>
#include <array>
#include <map>
#include <numeric>
#include <tuple>
#include <set>
#include <string>
using namespace std;
using U=unsigned;

constexpr U Full=(1u<<22)-1,P=3995577, Q=2097150,R=4122429;
struct State{int b,d,a;};
struct Word{int w[3];};
struct Matrix{U r[22];};
State S[22];
vector<Word> W;
Matrix M[8]={};
U out(U a,U b){
 U c=0;
 for(auto& x:W)if((a>>x.w[0])&(b>>x.w[1])&1)c|=1<<x.w[2];
 return c;
}
U image(U x,const Matrix&m){
 U y=0;for(;x;x&=x-1)y|=m.r[countr_zero(x)];return y;
}
void init(){
 int n=0;
 for(int b=0;b<2;b++)for(int d=b;d<=b+2;d++)for(int a=0;a<(d%3?5:1);a++)S[n++]={b,d,a};
 assert(n==22);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  auto [b,d,h]=S[i];auto [c,e,k]=S[j];
  if(b==c&&d!=e&&(!(d*e%3)||h+k>=5))M[1].r[i]|=1<<j;
  for(int l=0;l<n;l++){
   auto [a,f,t]=S[l];
   if(d==e&&e==f&&f==a+b+c&&(!(d%3)||(h+k+t==4&&min({h,k,t})==0)))W.push_back({i,j,l});
  }
 }
 assert(W.size()==74);
 // Common chain lower bounds for P and R in arbitrary order.
 vector<Matrix> prev{M[1]};
 for(int k=2;k<=7;k++){
  for(auto &x:M[k].r)x=Full;
  vector<Matrix> next;
  for(auto &h:prev)for(U a:{P,R}){
   Matrix z{};
   for(int i=0;i<n;i++){
    z.r[i]=image(out(h.r[i],a),M[1]);
    M[k].r[i]&=z.r[i];
   }
   next.push_back(z);
  }
  prev.swap(next);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)
   assert((M[k].r[i]>>j&1)==(M[k].r[j]>>i&1));
 }
 for(int i=0;i<n;i++){
  assert(M[6].r[i]==Full && M[7].r[i]==Full);
  assert(!(M[2].r[i]&~M[4].r[i]) && !(M[3].r[i]&~M[5].r[i]));
 }
}

constexpr int q=22;
using V=array<int,3>;
struct Profile{
 // arity 2 or 3. flags 01,02,12 in order. Same=2, adjacent=1, other=0.
 int m; V rel; array<U,q*q> x{};
 int dim()const{return m==2?q:q*q;}
 int size()const{int k=0;for(int i=0;i<dim();i++)k+=popcount(x[i]);return k;}
 bool sub(const Profile&b)const{
   if(m!=b.m)return false;
   for(int i=0;i<3;i++)if(rel[i]>b.rel[i])return false;
   for(int i=0;i<dim();i++)if(x[i]&~b.x[i])return false;
   return true;
 }
 Profile perm(V p)const{
   if(p==V{0,1,2})return *this;
   Profile b{m,rel};
   if(m==2){
    for(int i=0;i<q;i++)for(U z=x[i];z;z&=z-1)b.x[countr_zero(z)]|=1u<<i;
   }else{
    b.rel={rel[2-p[2]],rel[2-p[1]],rel[2-p[0]]};
    for(int i=0;i<q;i++)for(int j=0;j<q;j++){
      if(p[2]==2)b.x[j*q+i]=x[i*q+j];
      else for(U z=x[i*q+j];z;z&=z-1){
       V t{i,j,countr_zero(z)};b.x[t[p[0]]*q+t[p[1]]]|=1u<<t[p[2]];
      }
    }
   }
   return b;
 }
 vector<Profile> orbit()const{
   vector<Profile> b;
   V permut{0,1,2};
   do{
     Profile w=perm(permut);
     bool fresh=true;
     for(auto&c:b)if(c.rel==w.rel&&c.x==w.x)fresh=false;
     if(fresh)b.push_back(w);
   }while(next_permutation(permut.begin(),permut.begin()+m));
   return b;
 }
};
struct Node {Profile s;bool active=true; int depth=0;};
struct Table{
 deque<Node> all;
 vector<pair<int,Profile>> D[4];
 long long tried=0,expanded=0,ends=0;
 int depth=0; bool frozen=false;
 void add(Profile b){
    tried++;
    auto &d=D[b.m];
    for(auto &t:d)if(t.second.sub(b))return;
    assert(!frozen && b.size());
    auto id=int(all.size());
    for(auto &t:d)if(b.sub(t.second))all[t.first].active=false;
    erase_if(d,[&](auto &t){return !all[t.first].active;});
    for(auto &s:b.orbit())d.emplace_back(id,s);
    all.push_back({b,true,depth});
 }
};
Matrix one,two, dbl[5];
const int pairsizes[5][2]={{1,3},{1,4},{2,2},{2,3},{3,3}};
using Row=pair<int,int>;
vector<Row> split[q],joinsets[4][q*q];
int dual(int a){
 auto [b,d,h]=S[a];
 for(int i=0;i<q;i++)if(S[i].b!=b&&S[i].d==3-d&&S[i].a==h)return i;
 abort();
}
void prepare(){
 init();
 for(int a=0;a<q;a++)one.r[a]=image(out(1u<<a,P),M[1]);
 for(int a=0;a<q;a++)two.r[a]=image(out(1u<<a,R),M[1]);
 for(auto&v:W){
  auto [p,a,x]=v.w;
  split[p].emplace_back(a,x);
  for(auto&u:W){
   auto [t,b,y]=u.w;
   for(int j=1;j<=3;j++)if(M[j].r[x]>>y&1)joinsets[j][p*q+t].emplace_back(a,b);
   for(int i=0;i<5;i++){
    auto [j,k]=pairsizes[i];
    if((M[j].r[a]>>b&1)&&(M[k].r[x]>>y&1))dbl[i].r[p]|=M[1].r[t];
   }
  }
 }
}
Profile start(int i){
 Profile r{2,{2,0,0}};
 for(auto&w:W){
   auto [a,b,c]=w.w;
   if(((M[1].r[i]|M[1].r[dual(i)])>>c)&1)
    for(U j=M[1].r[a];j;j&=j-1)r.x[countr_zero(j)]|=M[1].r[b];
 }
 return r;
}
Profile unary(const Profile&s,const Matrix&f,bool extended){
 auto [a,b,c]=s.rel;
 Profile v{s.m,{extended&&a==2,extended&&b==2,c}};
 int d=(s.m==2?1:q);
 for(int i=0;i<q;i++)for(U t=f.r[i];t;t&=t-1){
   int p=countr_zero(t);
   for(int j=0;j<d;j++)v.x[d*p+j]|=s.x[d*i+j];
 }
 return v;
}
// Scatter direct images on two outgoing positions. The last axis is unchanged.
Profile project(const array<U,q*q>& temp,V rel){
 Profile d{3,rel};
 array<U,q*q> mid{};
 for(int i=0;i<q;i++)for(U t=M[1].r[i];t;t&=t-1){
   int p=countr_zero(t);
   for(int j=0;j<q;j++){
     mid[j*q+p]|=temp[i*q+j];
   }
 }
 for(int j=0;j<q;j++)for(U t=M[1].r[j];t;t&=t-1){
   int p=countr_zero(t);
   for(int i=0;i<q;i++)d.x[i*q+p]|=mid[j*q+i];
 }
 return d;
}
Profile grow(const Profile&s){
 array<U,q*q> a{};
 for(int i=0;i<q;i++)for(auto [x,y]:split[i])a[x*q+y]|=s.x[i];
 return project(a,{2,s.rel[0]==2,s.rel[0]==2});
}
Profile merge2(const Profile&s){
 Profile t{2,{s.rel[1]==2||s.rel[2]==2,0,0}};
 for(auto&w:W){
  auto [x,y,z]=w.w;
  for(U k=M[1].r[z];k;k&=k-1)t.x[countr_zero(k)]|=s.x[x*q+y];
 }
 return t;
}
Profile across(const Profile&s,int j){
 array<U,q*q> a{};
 for(int t=0;t<q*q;t++)if(s.x[t])
    for(auto [x,y]:joinsets[j][t])a[x*q+y]|=s.x[t];
 return project(a,{j==1,s.rel[1]==2,s.rel[2]==2});
}
void run(int width){
 Table work;
 for(int round=0;round<2;round++){
 work.frozen=(round==1);
 work.tried=work.expanded=work.ends=0;
 for(int i:{0,1})work.add(start(i));
 for(int a=0;a<int(work.all.size());a++){
    auto&v=work.all[a];
    if(!v.active) continue;
    work.expanded++;
    work.depth=v.depth+1;
    if(v.s.m==2&&!v.s.rel[0]){
     for(U f:{P,R}){
     bool ok=false;
     for(auto&w:W){
       auto [i,j,k]=w.w;
       if((v.s.x[i]>>j&1)&&(f>>k&1))ok=true;
     }
     assert(ok); work.ends++;
     }
    }
    for(auto &s:v.s.orbit()){
     work.add(unary(s,one,true));
     work.add(unary(s,two,true));
     if(s.m==2){
       work.add(grow(s));
     }else{
       if(!s.rel[0])work.add(merge2(s));
       if(width==4){
        for(int j=1;j<=3;j++)if(j>1||s.rel[0]!=2)work.add(across(s,j));
        for(int j=0;j<5;j++)work.add(unary(s,dbl[j],false));
       }
     }
    }
 }
 int count[4]={};
 for(auto &v:work.all)if(v.active)count[v.s.m]++;
 if(round)cout<<"Final closure verified. ";
 else cout<<"Generation. ";
 cout<<"Width "<<width<<", arities 2 and 3: "<<count[2]<<" "<<count[3]<<", generated records "<<work.all.size()
     <<", processed "<<work.expanded<<", generated "<<work.tried<<", end tests "<<work.ends<<endl;
 }
}
int main(){
 prepare();run(3);run(4);
}
