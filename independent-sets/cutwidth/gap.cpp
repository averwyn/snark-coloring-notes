// g++ -O3 -std=c++20 gap.cpp -o gap
// ./gap 6 7
// Finite induction for all triangle-free bridgeless cubic graphs of cutwidth <=6
// with a bound on consecutive gaps larger than three.
// All pruning decisions are replayed on the full original tables.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <chrono>
#include <cstdint>
#include <deque>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr int M=6;
void check(bool ok){if(!ok){cout<<"internal check failed"<<endl;abort();}}
int dim[7][M+1];
int cmp(int i,int j){return i!=j && i/3==j/3;}
struct Bits{
 vector<U>w;
 Bits()=default;
 explicit Bits(int n):w((n+63)/64,0){}
 bool get(int i)const{return w[i/64]>>(i%64)&1ULL;}
 void set(int i){w[i/64]|=1ULL<<(i%64);}
 bool any()const{for(U x:w)if(x)return true;return false;}
 int count()const{int c=0;for(U x:w)c+=popcount(x);return c;}
};

struct Perm{
 int p[M];
 vector<int> map[7];
};
vector<Perm> group[M+1];
void preperm(int w){
 for(int k=2;k<w;k++){
  Perm P{};
  iota(P.p,P.p+k,0);
  do{
   for(int z:{3,6}){
    P.map[z].resize(dim[z][k]);
    for(int i=0;i<dim[z][k];i++){
     int v=0,t=i;
     for(int j=0;j<k;j++,t/=z)v+=(t%z)*dim[z][P.p[j]];
     P.map[z][i]=v;
    }
   }
   group[k].push_back(P);
  }while(next_permutation(P.p,P.p+k));
 }
}
struct State{
 int k;
 unsigned equal[M]={},block[M]={};
 Bits E,T;
 vector<int> hist;
 int depth=0;  // consecutive gaps of size greater than three
 State(int s):k(s),E(dim[6][k]),T(dim[3][k]){}
 // p maps the legs of b to the legs of this state. Check all four
 // inclusions directly. This audit is independent of the index search.
 void audit(const State&b,const Perm&p)const{
   check(k==b.k && depth<=b.depth);
   for(int i=0;i<k;i++)for(int j=0;j<k;j++){
     int u=p.p[i],v=p.p[j];
     if(equal[u]>>v&1)check(b.equal[i]>>j&1);
     if(block[u]>>v&1)check(b.block[i]>>j&1);
   }
   for(int i=0;i<dim[3][k];i++)if(T.get(p.map[3][i]))check(b.T.get(i));
   for(int i=0;i<dim[6][k];i++)if(E.get(p.map[6][i]))check(b.E.get(i));
 }
};
// At incidence i of a local bit pattern a, q=3c+s=2c+d.
int weight(int a,int i){return popcount(unsigned(a))+2*((a>>i)&1);}
// Consume r old legs in positions x,y (or all three if r=3).
// Keep untouched legs in their order. The 3-r new legs go last.
State step(const State&a,int r,int x=-1,int y=-1){
 int k=a.k,t=3-r,b=k-r;
 State h(b+t);
 int iold[M]={x,y,2},j=0;
 if(r==3){iold[0]=0;iold[1]=1;iold[2]=2;}
 else for(int i=0;i<k;i++)if(i!=x&&i!=y)iold[r+j++]=i;
 for(int i=0;i<b+t;i++)for(int v=0;v<b+t;v++){
  bool e=false,u=false;
  if(i>=b&&v>=b)e=u=true;
  else if(i<b&&v<b){
   e=(a.equal[iold[r+i]]>>iold[r+v])&1;
   u=(a.block[iold[r+i]]>>iold[r+v])&1;
  }else for(int l=0;l<r;l++)u=u||((a.equal[iold[r+min(i,v)]]>>iold[l])&1);
  if(e)h.equal[i]|=1u<<v;
  if(u)h.block[i]|=1u<<v;
 }
 for(int z:{3,6}){
  const Bits&old=z==3?a.T:a.E;
  Bits&nw=z==3?h.T:h.E;
  // pin encodes the test on consumed legs. allowed enumerates
  // simultaneous exterior tests at the output legs of this vertex.
  int pin[8]={},allowed[8][8]={},ways[8]={};
  int m=z==3?6:8;
  int p[3]={0,1,2};
  for(int u=0;u<m;u++){
   int q[3];
   for(int i=0;i<3;i++)q[i]=z==3?p[i]:weight(u,i);
   for(int i=0;i<r;i++)pin[u]+=dim[z][iold[i]]*q[i];
   for(int f=0;f<dim[z][t];f++){
    int v=f;bool ok=true;
    for(int i=r;i<3;i++,v/=z)if(z==3?v%z!=q[i]:!cmp(v%z,q[i])){ok=false;break;}
    if(ok)allowed[u][ways[u]++]=f*dim[z][b];
   }
   next_permutation(p,p+3);
  }
  for(int i=0;i<dim[z][b];i++){
   int v=i,q=0;
   for(int l=0;l<b;l++){q+=(v%z)*dim[z][iold[r+l]];v/=z;}
   for(int j=0;j<m;j++)if(old.get(q+pin[j]))
    for(int l=0;l<ways[j];l++)nw.set(i+allowed[j][l]);
  }
 }
 h.depth=h.k>=4?a.depth+1:0;
 h.hist=a.hist;h.hist.push_back(100*r+10*max(x,0)+max(y,0));
 return h;
}

// Inverted index of absent tests, used only to find a proposed witness.
// Half the binary words suffice by complementation in this search.
// Every such witness must then pass the full State::audit check.
struct InvIndex{
  int k,w=0,m=0,ne,nt;
  vector<array<U,8>> tab;
  vector<int> freq;
  explicit InvIndex(int z):k(z),ne(dim[6][k]/2),nt(dim[3][k]),freq(ne+nt+2*k*k){}
  int key(int r,int i,int j)const{return ne+nt+r*k*k+i*k+j;}
  int stride()const{return (int)freq.size();}
  void insert(const State&s,const vector<int>&missing){
   if(m%512==0){++w;tab.resize(w*stride());}
   auto setone=[&](int pos){
    ++freq[pos];tab[(w-1)*stride()+pos][m/64%8]|=1ULL<<(m%64);
   };
   for(int i:missing)setone(i);
   for(int i=0;i<nt;i++)if(!s.T.get(i))setone(ne+i);
   for(int i=0;i<k;i++)for(int j=0;j<k;j++){
      if(!(s.block[i]>>j&1))setone(key(0,i,j));
      if(!(s.equal[i]>>j&1))setone(key(1,i,j));
   }
   ++m;
  }
  bool hit(const State&s,const vector<int>&missing,bool peak,const deque<State>&all,const vector<int>&ids)const{
   if(!m)return false;
   int q[5000];
   for(const Perm&p:group[k]){
    // At width w-1, the last two output legs are blocked.
    if(peak){
      int u=0,v=0;
      for(int i=0;i<k;i++){
       if(p.p[i]==k-1)u=i;
       if(p.p[i]==k-2)v=i;
      }
      if(!(s.block[u]>>v&1))continue;
    }
    int n=0;
    for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){
      if(!(s.block[i]>>j&1))q[n++]=key(0,p.p[i],p.p[j]);
      if(!(s.equal[i]>>j&1))q[n++]=key(1,p.p[i],p.p[j]);
    }
    for(int i=0;i<nt;i++)if(!s.T.get(i))q[n++]=ne+p.map[3][i];
    int n0=n,amax=0;
    // Inspect a rare missing test early. This changes only query order.
    for(int i:missing){
      int h=p.map[6][i];
      q[n++]=h<ne?h:2*ne-1-h;
      if(freq[q[n-1]]<freq[q[amax]])amax=n-1;
    }
    check(n>0 && n<=5000);
    if(!freq[q[amax]])continue;
    swap(q[0],q[amax]);
    if(n>n0+4){
      for(int z=1;z<5;z++){
       int v=n0+((n-n0)*z)/5;
       swap(q[z],q[v]);
      }
    }
    for(int b=0;b<w;b++){
      const auto*t=tab.data()+b*stride();
      auto r=t[q[0]];
      bool ok=true;
      for(int y=1;y<=n;y++){
        U acc=0;
        for(int i=0;i<8;i++)acc|=r[i];
        if(!acc){ok=false;break;}
        if(y==n)break;
        auto&v=t[q[y]];
        for(int i=0;i<8;i++)r[i]&=v[i];
      }
      if(ok){
        for(int i=0;i<8;i++)if(r[i]){
          int j=b*512+i*64+countr_zero(r[i]);
          check(j>=0 && j<m && j<int(ids.size()));
          all[ids[j]].audit(s,p);
          return true;
        }
        check(false);
      }
    }
   }
   return false;
  }
};
void show(const State&s){
 cout<<"k "<<s.k<<" E "<<s.E.count()<<" T "<<s.T.count()<<" history";
 for(int i:s.hist)cout<<" "<<i;
 cout<<endl;
}
int main(int argc,char**argv){
 int w=argc>1?atoi(argv[1]):6;
 int limit=argc>2?atoi(argv[2]):7;
 check(w==6 && limit>=1 && limit<=19 && limit%2==1);
 for(int z:{3,6}){dim[z][0]=1;for(int i=1;i<=M;i++)dim[z][i]=z*dim[z][i-1];}
 preperm(w);
 deque<State> all;
 vector<int> keep[23];
 vector<InvIndex> ix;for(int i=0;i<=3+limit;i++)ix.emplace_back(i<4?i:4+(i%2));
 int total=0,closed=0,bad=0,sn=0;
 auto add=[&](State&&s){
  ++total;
  if(!s.k){
   ++closed;if(!s.T.any())sn++;
   if(!s.E.any()){
    if(!s.T.any()){show(s);exit(1);}
    ++bad;
   }
   return;
  }
  check(s.k>=2 && s.k<w);
  vector<int> missing;
  for(int i=0;i<dim[6][s.k]/2;i++)if(!s.E.get(i))missing.push_back(i);
  int z=s.k<=3?s.k:3+s.depth;
  check(z<=3+limit && z>=s.k && (z-s.k)%2==0);
  auto&v=keep[z];
  for(int j=s.k;j<=z;j+=2)
    if(ix[j].hit(s,missing,s.k==w-1,all,keep[j]))return;
  ix[z].insert(s,missing);
  v.push_back(all.size());all.push_back(move(s));
 };
 State init(0);init.E.set(0);init.T.set(0);
 add(step(init,0));
 size_t lim=0;
 auto start=chrono::steady_clock::now();
 auto report=[&](int i){
  cout<<"time "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" id "<<i<<" of "<<all.size()<<" total "<<total<<" closed "<<closed<<" sn "<<sn<<" bad "<<bad<<" retained";
  for(int k=2;k<=3+limit;k++)cout<<" "<<keep[k].size();
  cout<<endl;
 };
 for(size_t i=0;i<all.size();i++){
  const auto&a=all[i];
  if(i>=lim||i%1000==0){report(i);lim=all.size();}
  for(int x=0;x<a.k;x++){
   // At least k-4 further high gaps are needed to return from k to 3.
   // A growth or a two-step peak increases depth+k by two.
   bool room=a.k<=3 || a.depth+a.k-2<=limit;
   if(a.k+1<w && room)add(step(a,1,x));
   else if(a.k+1==w && room){
      // The next two vertices are adjacent and use distinct old
      // endpoints. Interchanging them just permutes the two outputs.
      // Old slot y+1 becomes y after slot x has been consumed.
      State z=step(a,1,x);
      for(int y=x;y<w-2;y++)if(!(z.block[y]>>(w-1)&1))add(step(z,2,y,w-1));
   }
   if(a.k>=3)for(int y=x+1;y<a.k;y++)if(!(a.block[x]>>y&1))add(step(a,2,x,y));
  }
  if(a.k==3&&a.block[0]==1&&a.block[1]==2&&a.block[2]==4)add(step(a,3));
 }
 report(all.size());
 cout<<"PASS width "<<w<<" max_high_gaps "<<limit<<" stored "<<all.size()<<" calls "<<total
     <<" dominance_audits "<<total-closed-int(all.size())<<" closed "<<closed
     <<" binary_only "<<sn<<" Tait_only "<<bad<<" both "<<closed-sn-bad<<" neither 0"<<endl;
}


