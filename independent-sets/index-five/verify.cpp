#include "local.hpp"


#include <array>
#include <charconv>
#include <stdexcept>
#include <limits>
#include <fstream>
#include <map>
#include <set>
#include <tuple>
using namespace std;
struct Prune {
  // If a connected bipartite block has two exits to an explicit
  // vertex, adjoining the vertex reduces the boundary by one and
  // creates a cycle.  Avoid the two ends of any uncut edge together.
  static bool bad(State const& g){
    for(auto &b:g.z){
      int t=b.v.size();
      if(t<5||t>8)continue;
      unsigned long long used=0,rep=0;
      for(int i:b.v){
        auto x=1ull<<i;rep|=used&x;used|=x;
      }
      if(!rep)continue;
      for(int i=0;i<10;i+=2)
        if(((rep>>i)&3)==3)rep^=1ull<<i;
      if(t-popcount(rep)<=4)return true;
    }
    return false;
  }
};
struct Sym {

  int same[5],inv[5],parent[5];
  Sym(State const&G,V const&r){
    fill(parent,parent+5,-1);
    array<vector<int>,10> code;
    for(int i=0;i<10;i++){
       // Only equal signatures may be interchanged.  Freeze endpoints
       // of explicit crossing edges inside the initial ten labels.
       V nb;
       int freeze=-1;
       for(auto [v,w]:G.e){
          if(i!=v && i!=w)continue;
          int j=v^w^i;
          if(j==(i^1))continue;
          if(j<10)freeze=i;
          else nb.push_back(j);
       }
       sort(nb.begin(),nb.end());
       code[i]={G.p[i],freeze,(int)nb.size()};
       for(int v:nb)code[i].push_back(v);
       for(auto &b:G.z)code[i].push_back(count(b.v.begin(),b.v.end(),i));
       code[i].push_back(count(r.begin(),r.end(),i));
    }
    for(int i=0;i<5;i++){
       inv[i]=code[2*i]>code[2*i+1];
       same[i]=(code[2*i]==code[2*i+1]);
       auto p=minmax(code[2*i],code[2*i+1]);
       for(int j=i-1;j>=0;j--)if(p==minmax(code[2*j],code[2*j+1])){
           parent[i]=j;break;
       }
    }
  }
  bool canonical(int *x){
     for(int i=0;i<5;i++){
       if(same[i]&&x[2*i]<x[2*i+1])return false;
       int j=parent[i];if(j<0)continue;
       int a=2*i+inv[i],b=2*j+inv[j];
       if(make_pair(x[a],x[a^1])>make_pair(x[b],x[b^1]))return false;
     }
     return true;
  }
};
struct Engine {
  long long ctr=0, settled=0, words=0, invalid=0;
  int maxn=0;
  string cause;
  bool check(State g, int depth = 0) {
    assert(depth < 160 && g.cnt() <= 62 && g.z.size() <= 18);
    ++ctr;
    maxn = max(maxn, g.cnt());
    vector<Block> znew;
    for(auto &b:g.z){
       const int t=b.v.size();int d=0;
       for(int v:b.v)d+=g.p[v]?1:-1;
       assert(t>=3 && t<=20 && d%3==0);
       if(t==3){
          int p=1-g.p[b.v.front()];
          if(b.bit!=p)return true;
          int y=g.add(p);for(int v:b.v)g.edge(v,y);
       }else if(t==4){
          if(b.bit!=1)return true;
          int y=g.add(0),x=g.add(1);
          g.edge(x,y);for(int v:b.v)g.edge(v,g.p[v]?y:x);
       }else znew.push_back(b);
    }
    g.z=move(znew);
    assert(g.cnt()<=62);
    maxn=max(maxn,g.cnt());
    unsigned long long adj[64]={};
    for(auto [i,j]:g.e){
       if(adj[i]>>j&1)return true;
       adj[i]|=1ull<<j;adj[j]|=1ull<<i;
    }
    for(int v=0;v<g.cnt();v++){
       unsigned long long seen=adj[v];
       for(auto b=adj[v];b;b&=b-1){
          auto x=adj[countr_zero(b)]^(1ull<<v);
          if(seen&x)return true;
          seen|=x;
       }
    }
    if(Prune::bad(g)){invalid++;return true;}
    Solver s(g);
    if(!s.search()){
       cause=g.name();return false;
    }
    audit(g, s.selected);
    ++words;
    bool done = true;
    for (int j = 0; j < g.z.size(); j++) {
      int pin = s.selected.masks[j];
      const auto &b = g.z[j];
      if (pin == 0)
        continue;
      done = false;
      int t = b.v.size();
      State init = g;
      init.z.erase(init.z.begin() + j);
      for (int a = 0; a < t; a++)
        if ((pin >> a) & 1) {
          // With two pins at a repeated label, either single-pin exposure
          // gives the same child up to a permutation of the exits.
          if ((pin & ((1<<a)-1)) && b.v[a]==b.v[countr_zero((unsigned)pin)])continue;
          int i = b.v[a], p = 1 - g.p[i];
          // Leaf with a second exit to another exterior label.
          for (int c = 0; c < t; c++)
            if (c != a && g.p[b.v[c]] != p && b.v[c] != i) {
              int v = b.v[c];

              State child = init;
              int y = child.add(p);
              child.edge(i, y);
              child.edge(v, y);
              V r;
              for (int k = 0; k < t; k++)
                if (k != a && k != c)
                  r.push_back(b.v[k]);
              r.push_back(y);
              child.z.push_back({r, b.bit ^ p});
              if (!check(child, depth + 1))
                return false;
            }
          // One-exit vertex whose deletion separates two pieces.
          V r;
          for (int k = 0; k < t; k++)
            if (k != a)
              r.push_back(b.v[k]);
          State F = init;
          int y = F.add(p);
          F.edge(i, y);
          if (!split(F, r, V{y}, b.bit ^ p, depth))
            return false;
        }
      if (pc(pin) == 2) {
        int a = countr_zero((unsigned)pin),
            c = countr_zero((unsigned)pin & (pin - 1));
        int i = b.v[a], v = b.v[c];
        V r;
        for (int k = 0; k < t; k++)
          if (k != a && k != c)
            r.push_back(b.v[k]);
        State F = init;
        int y = F.add(1 - g.p[i]), z = F.add(1 - g.p[v]);
        F.edge(i, y);
        F.edge(v, z);
        if (!split(F, r, V{y, z}, b.bit ^ F.p[y] ^ F.p[z], depth))
          return false;
      }
    }
    if (done)
      settled++;
    return true;
  }

  bool split(const State &F, V r, V pins, int sig, int depth) {
    int l=r.size(), k=pins.size();
    int cap[N]={}, subset[N]={};
    V labels;
    for(int i:r)if(++cap[i]==1)labels.push_back(i);
    Sym sym(F,r);
    int init=0;for(int v:pins)init+=F.p[v]?1:-1;
    auto go=[&](auto&& self,int at,int q,int d)->bool{
       if(at<int(labels.size())){
           int u=labels[at];
           for(int i=0;i<=cap[u];i++){
             subset[u]=i;
             if(!self(self,at+1,q+i,d+(F.p[u]?i:-i)))return false;
           }
           return true;
       }
       if(q+k<3 || q*2>l || d%3 || !sym.canonical(subset))return true;
       V A=pins,B=pins;
       for(int v:labels){
          A.insert(A.end(),subset[v],v);
          B.insert(B.end(),cap[v]-subset[v],v);
       }
       for(int p=0;p<2;p++){
         State child=F;
         child.z.push_back({A,p});child.z.push_back({B,sig^p});
         if(!check(child,depth+1))return false;
       }
       return true;
    };
    return go(go,0,0,init);
  }
};



#include <set>
#include <fstream>
int main(int argc,char**argv){
 if(argc!=2){cerr<<"supply layouts\n";return 2;}
 string line;
 vector<string> lines;
 ifstream input(argv[1]);
 assert(input);
 while(getline(input,line)){
   if(!line.empty() && line.back()=='\r')line.pop_back();
   if(!line.empty())lines.push_back(line);
 }
 const set<pair<string,int>> skip={
   {"- 01234566778899 024 135",6},
   {"08 011234567899 246 357",6}
 };
 assert(lines.size()==14160);
 long long roots=0,calls=0,bad=0,skipped=0,words=0,pruned=0,stops=0;
 int mx=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:roots,calls,bad,skipped,words,pruned,stops) reduction(max:mx)
 for(int i=0;i<(int)lines.size();i++){
   auto G=parse(lines[i]);
   for(int m=0;m<(1<<G.z.size());m++){
     roots++;
     if(skip.count({lines[i],m})){skipped++;continue;}
     for(int k=0;k<G.z.size();k++)G.z[k].bit=(m>>k)&1;
     Engine e;
     if(!e.check(G)){
       bad++;
       #pragma omp critical
       cerr<<"failure: "<<m<<" "<<lines[i]<<" | "<<e.cause<<endl;
     }
     calls+=e.ctr;words+=e.words;pruned+=e.invalid;stops+=e.settled;mx=max(mx,e.maxn);
   }
 }
 cout<<"layouts "<<lines.size()<<" roots "<<roots<<" exceptions "<<skipped<<" failures "<<bad<<endl;
 cout<<"calls "<<calls<<" audited "<<words<<" without pins "<<stops<<" extra exclusions "<<pruned<<" max explicit "<<mx<<endl;
 assert(roots==240028 && skipped==skip.size() && bad==0);
}
