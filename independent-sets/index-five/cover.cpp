#include "local.hpp"


#include <array>
#include <unordered_set>
// Construct an exact encoding of the colored incidence multigraph.  Color
// refinement is merely an ordering heuristic.  Ties retain arbitrary IDs.
// Failure to order isomorphic inputs identically is just a cache miss.
string exactKey(State const &g){
  const int n=g.cnt(),m=n+(int)g.z.size();
  assert(m<=80);
  using Row=array<unsigned char,22>;
  Row adj[80]={},sig[80]={};
  int typ[80],d[80]={},col[80],ord[80],idx[80];
  auto add=[&](int i,int j){
    assert(d[i]<20 && d[j]<20);
    adj[i][d[i]++]=j;adj[j][d[j]++]=i;
  };
  for(int i=0;i<n;i++)typ[i]=g.p[i];
  for(auto [i,j]:g.e)add(i,j);
  for(int j=n;j<m;j++){
    typ[j]=2+g.z[j-n].bit;
    for(int i:g.z[j-n].v)add(i,j);
  }
  for(int i=0;i<m;i++)col[i]=typ[i],ord[i]=i;
  int prev=0;
  for(int step=0;step<8;step++){
    for(int i=0;i<m;i++){
      auto &a=sig[i];
      a[0]=col[i];a[1]=d[i];
      for(int j=0;j<d[i];j++)a[2+j]=col[adj[i][j]];
      sort(a.begin()+2,a.begin()+2+d[i]);
    }
    sort(ord,ord+m,[&](int a,int b){
      return sig[a]!=sig[b]?sig[a]<sig[b]:a<b;
    });
    int c=0;
    for(int t=0;t<m;t++){
      if(t && sig[ord[t-1]]!=sig[ord[t]])c++;
      col[ord[t]]=c;
    }
    if(prev==c+1)break;
    prev=c+1;
  }
  string key;key.reserve(6*m);
  key.push_back(n);key.push_back(m);
  for(int t=0;t<m;t++)idx[ord[t]]=t;
  for(int t=0;t<m;t++){
    int i=ord[t];
    key.push_back(typ[i]);key.push_back(d[i]);
    for(int j=0;j<d[i];j++)adj[i][j]=idx[adj[i][j]];
    sort(adj[i].begin(),adj[i].begin()+d[i]);
    for(int j=0;j<d[i];j++)key.push_back(adj[i][j]);
  }
  return key;
}
struct Engine {
  unordered_set<string> proven;
  long long hits=0;
  long long ctr=0, settled=0, words=0;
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
    Solver s(g);
    if(!s.search()){
       cause=g.name();return false;
    }
    audit(g, s.selected);
    ++words;
    string key;
    if (s.lim) {
      key=exactKey(g);
      if (proven.count(key)) { ++hits; return true; }
    }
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
    if (done) ++settled;
    else {assert(!key.empty());proven.insert(move(key));}
    return true;
  }

  bool split(const State &F, V r, V pins, int sig, int depth) {
    int l=r.size(), k=pins.size();
    int cap[N]={}, subset[N]={};
    V labels;
    for(int i:r)if(++cap[i]==1)labels.push_back(i);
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
       if(q+k<3 || q*2>l || d%3)return true;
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
 long long roots=0,calls=0,bad=0,skipped=0,words=0,stops=0,hits=0;
 int mx=0;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:roots,calls,bad,skipped,words,stops,hits) reduction(max:mx)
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
     hits+=e.hits;calls+=e.ctr;words+=e.words;stops+=e.settled;mx=max(mx,e.maxn);
   }
 }
 cout<<"layouts "<<lines.size()<<" roots "<<roots<<" exceptions "<<skipped<<" failures "<<bad<<endl;
 cout<<"calls "<<calls<<" audited "<<words<<" without pins "<<stops<<" cache hits "<<hits<<" max explicit "<<mx<<endl;
 assert(roots==240028 && skipped==skip.size() && bad==0);
}
