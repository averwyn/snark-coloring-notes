// SPDX-License-Identifier: MIT
#include "local.hpp"
#include "free.hpp"
#include "arc.hpp"
#include "tait.hpp"
#include <chrono>

#include <array>
#include <unordered_set>
// Construct an exact encoding of the colored incidence multigraph.  Color
// refinement is merely an ordering heuristic.  Ties retain arbitrary IDs.
// Failure to order isomorphic inputs identically is just a cache miss.
string exactKey(State const &g) {
  const int n = g.cnt(), m = n + (int)g.z.size() + g.flex.size();
  assert(m <= 80);
  using Row = array<unsigned char, 30>;
  Row adj[80] = {}, sig[80] = {};
  int typ[80], d[80] = {}, col[80], ord[80], idx[80];
  auto add = [&](int i, int j) {
    assert(d[i] < 28 && d[j] < 28);
    adj[i][d[i]++] = j;
    adj[j][d[j]++] = i;
  };
  for (int i = 0; i < n; i++)
    typ[i] = g.p[i];
  for (auto [i, j] : g.e)
    add(i, j);
  for (int j = n; j < n + g.z.size(); j++) {
    typ[j] = 2 + g.z[j - n].bit;
    const auto &B=g.z[j-n];
    if(B.branch<0){
        for(int i:B.v)add(i,j);
    }else{
        typ[j]+=10;
        for(int k=0;k<3;k++){
            int i=B.v[k];add(i,j);
            if(k==B.branch)add(i,j);
        }
    }
  }
  for (int j = 0; j < g.flex.size(); j++) {
    int id = n + g.z.size() + j;
    typ[id] = 4 + g.type.at(j);
    auto [a, b] = g.flex[j];
    add(a, id);
    add(b, id);
  }
  for (int i = 0; i < m; i++)
    col[i] = typ[i], ord[i] = i;
  int prev = 0;
  for (int step = 0; step < 8; step++) {
    for (int i = 0; i < m; i++) {
      auto &a = sig[i];
      a[0] = col[i];
      a[1] = d[i];
      for (int j = 0; j < d[i]; j++)
        a[2 + j] = col[adj[i][j]];
      sort(a.begin() + 2, a.begin() + 2 + d[i]);
    }
    sort(ord, ord + m, [&](int a, int b) {
      return sig[a] != sig[b] ? sig[a] < sig[b] : a < b;
    });
    int c = 0;
    for (int t = 0; t < m; t++) {
      if (t && sig[ord[t - 1]] != sig[ord[t]])
        c++;
      col[ord[t]] = c;
    }
    if (prev == c + 1)
      break;
    prev = c + 1;
  }
  string key;
  key.reserve(6 * m);
  key.push_back(n);
  key.push_back(m);
  for (int t = 0; t < m; t++)
    idx[ord[t]] = t;
  for (int t = 0; t < m; t++) {
    int i = ord[t];
    key.push_back(typ[i]);
    key.push_back(d[i]);
    for (int j = 0; j < d[i]; j++)
      adj[i][j] = idx[adj[i][j]];
    sort(adj[i].begin(), adj[i].begin() + d[i]);
    for (int j = 0; j < d[i]; j++)
      key.push_back(adj[i][j]);
  }
  return key;
}
bool literal(const State &g, const Block &b) {
  auto w = b.v;
  if (w.size() != 3)
    return false;
  sort(w.begin(), w.end());
  if (w[0] == w[1] || w[1] == w[2])
    return false;
  for (auto [i, j] : g.e)
    if (binary_search(w.begin(), w.end(), i) &&
        binary_search(w.begin(), w.end(), j))
      return false;
  return true;
}
long long maxcalls=5000;
int steplimit=1000000;
// Only in a fixed split, group assignments of positions that give
// isomorphic children. Nothing here assumes symmetry of the selected plan.
// The test comes *after* both the affine filter and the actual parity filter.
struct TwinPairs {
  using Key = unsigned long long;
  int nv=0,ng=0;
  V fixed;
  int u[6],v[6],tag[6],stop[6];
  bool self[6];
  unordered_set<Key> seen;
  TwinPairs(const State&F,const V &labels,const int cap[]){
    if(labels.size()<5)return;
    int role[D]={}; // 0 for no additional edge in the context.
    for(auto [a,b]:F.e) {
      if(a<D && b==(a^1))continue;
      if(a<D)role[a]=b<D?-1:1+b;
      if(b<D)role[b]=a<D?-1:1+a;
    }
    for(auto [a,b]:F.flex){
      if(a<D)role[a]=-1;
      if(b<D)role[b]=-1;
    }
    for(int j=0;j<F.z.size();j++){
      const auto&B=F.z[j];
      for(int r=0;r<B.v.size();r++)if(B.v[r]<D)
        role[B.v[r]]=100+2*j+(B.branch==r);
    }
    bool chosen[D]={};
    for(int i=0;i<D;i+=2){
      if(!cap[i] || !cap[i+1] || role[i]<0 || role[i+1]<0)continue;
      for(int t=i;t<=i+1;t++)assert(cap[t]==1+(role[t]==0));
      int a=i,b=i+1;
      if(role[a]>role[b])swap(a,b);
      assert(F.p[a]==F.p[b] && role[a]<200 && role[b]<200);
      int z=(F.p[a]*200+role[a])*200+role[b];
      int r=nv++;
      while(r && tag[r-1]>z) {
        tag[r]=tag[r-1];u[r]=u[r-1];v[r]=v[r-1];self[r]=self[r-1];--r;
      }
      u[r]=a;v[r]=b;tag[r]=z;self[r]=role[a]==role[b];chosen[a]=chosen[b]=true;
    }
    bool active=false;
    for(int i=0;i<nv;){
      int j=i+1;
      while(j<nv && tag[i]==tag[j])j++;
      active|=self[i]||j>i+1;
      stop[ng++]=j;i=j;
    }
    if(!active){ng=0;return;}
    for(int i:labels)if(i>=D || !chosen[i])fixed.push_back(i);
    assert(fixed.size()+2*nv==labels.size() && labels.size()<=24);
  }
  bool repeated(int p,const int x[]){
    if(!ng)return false;
    Key packed=p;
    for(int i:fixed)packed=(packed<<2)+x[i];
    for(int g=0,l=0;g<ng;g++){
      int a[6],m=0;
      for(;l<stop[g];l++){
        int r=x[u[l]],s=x[v[l]];
        if(self[l] && r>s)swap(r,s);
        int t=4*r+s,i=m++;
        while(i && a[i-1]>t){a[i]=a[i-1];i--;}
        a[i]=t;
      }
      for(int i=0;i<m;i++)packed=(packed<<4)+a[i];
    }
    return !seen.insert(packed).second;
  }
};
// Search only for witnesses contradicting the prescribed maximum cut
// or bridgelessness. A link between visible vertices contributes one
// crossing when they are separated by the test switch. This is attained
// by putting its whole hidden subgraph on the side of one end.
bool badSwitch(const State &g){
  int k=g.z.size(),n=g.cnt();
  if(!k || n+k>63)return false;
  // Test one new piece, next-to-new piece, or two together.
  using W=unsigned long long;
  W A[64]={},B[64]={},C[64]={};
  auto join=[&](int u,int v){
    auto setone=[&](int u,int v){
      if(!A[u])A[u]=W(1)<<v;
      else if(!B[u])B[u]=W(1)<<v;
      else {assert(!C[u]);C[u]=W(1)<<v;}
    };
    if(u<n)setone(u,v);
    if(v<n)setone(v,u);
  };
  for(auto [u,v]:g.e)join(u,v);
  for(auto [u,v]:g.flex)join(u,v);
  for(int j=0;j<k;j++)for(int u:g.z[j].v)join(u,n+j);
  auto test=[&](W set){
    for(int round=0;round<6;round++){
      W now=set;
      int delta=0,count=0;
      for(int u=D;u<n;u++){
        int a=bool(set&A[u])+bool(set&B[u])+bool(set&C[u]);
        if(a>=2)set|=W(1)<<u;
      }
      // Given the nonterminal set, take the best ordinary pair switch.
      // The estimate treats every crossing between terminals as going
      // to a fixed outside vertex. If both switch, this overcounts by 2.
      int edges=0;count=0;
      for(int j=0;j<k;j++)if(set>>(n+j)&1)edges+=g.z[j].v.size();
      for(int u=D;u<n;u++)if(set>>u&1){
        edges+=3;
        for(auto bit:{A[u],B[u],C[u]})if((bit&set) && bit>(W(1)<<u))edges-=2;
      }
      for(int i=0;i<D;i+=2){
        auto a=[&](int u){return bool(set&A[u])+bool(set&B[u])+bool(set&C[u]);};
        int x=a(i),y=a(i+1);
        delta+=min({0,1-2*x,1-2*y,4-2*(x+y)});
        count+=min({0,3-2*x,3-2*y,4-2*(x+y)});
      }
      if(edges+delta<0)return true;
      // In the unsigned test the optimized switch could be all of G.
      if(edges+count<2 && (set>>n)+1!=W(1)<<k)return true;
      if(now==set)break;
    }
    return false;
  };
  for(int j=0;j<k;j++)if(test(W(1)<<(n+j)))return true;
  return false;
}
// Contraction of connected pieces cannot create a bridge. The following
// test keeps parallel edges and gives each edge its own index.
bool disconnectedOrBridged(const State &g){
  int n=g.cnt()+int(g.z.size());
  vector<vector<E>> adj(n);
  int m=0;
  auto add=[&](int a,int b){
    adj[a].emplace_back(b,m);
    adj[b].emplace_back(a,m++);
  };
  for(auto [a,b]:g.e)add(a,b);
  for(auto [a,b]:g.flex)add(a,b);
  for(int j=0;j<g.z.size();j++)for(int a:g.z[j].v)add(a,g.cnt()+j);
  int time=0;V seen(n),reach(n);bool bridge=false;
  auto visit=[&](auto &&rec,int v,int id)->void{
    seen[v]=reach[v]=++time;
    for(auto [u,i]:adj[v]){
      if(id==i)continue;
      if(seen[u])reach[v]=min(reach[v],seen[u]);
      else{
        rec(rec,u,i);
        if(reach[u]>seen[v])bridge=true;
        reach[v]=min(reach[v],reach[u]);
      }
    }
  };
  visit(visit,0,-1);
  return bridge || time!=n;
}

// All terminals are paired by crossing edges, and each uncut pair
// crosses to the two members of another pair. A bipartite closure
// along those crossing edges gives a Tait coloring, cycle by cycle.
bool squares(const State&g){
  int to[D];fill_n(to,D,-1);
  for(auto [a,b]:g.e)if(a<D && b<D && g.p[a]!=g.p[b]){
    assert(to[a]<0 && to[b]<0);
    to[a]=b;to[b]=a;
  }
  for(int i=0;i<D;i++)if(to[i]<0||(to[i]^1)!=to[i^1])return false;
  return true;
}
struct Engine {
  unordered_set<string> proven;
  long long hits = 0;
  long long ctr = 0, settled = 0, words = 0;
  int maxn = 0, peak = 0;
  long long triple = 0, exposed = 0, adjacent = 0, arm = 0;
  string cause;

  // A second refinement option. It does not rely on the current plan.
  // Expose one position even when deleting the contact leaves one piece.
  int pickContact(const State&g,const Plan&sol,int depth){
    if(depth>6 || g.cnt()>=62)return -1;
    int best=-1, score=0;
    for(int k=0;k<g.z.size();k++){
      int q=pc(sol.masks[k]), t=g.z[k].v.size();
      if(q && t>3)score+=q*(1<<min(15,t-3));
      if(t==3)score+=q;
    }
    if(score<12)return -1;
    int record=score;
    for(int j=0;j<g.z.size();j++){
      const auto &b=g.z[j];
      int t=b.v.size(), a=pc(sol.masks[j]);
      if(t<4 || t>12 || !a)continue;
      if(a<2 && score<=2+(1<<(t-3)))continue;
      unsigned long long done=0;
      for(int h=0;h<t;h++)if(sol.masks[j]>>h&1){
          int u=b.v[h];
          if(done>>u&1)continue;
          done|=1ull<<u;
          State f=g;
          int y=f.add(1-f.p[u]);f.edge(u,y);
          auto &C=f.z[j];
          C.v.erase(C.v.begin()+h);C.v.push_back(y);C.v.push_back(y);
          C.bit^=f.p[y];
          Solver probe(f);
          probe.stepLimit=8000;
          probe.perTry=200;
          fill(probe.costs, probe.costs+f.z.size(),1);
          if(!probe.run(0) && !probe.run(1) && !probe.run(2))continue;
          int val= (t<=6?t:((1<<(t-3))+t));
          for(int a=0;a<f.z.size();a++){
            int amount=pc(probe.selected.masks[a]);
            val+=amount*(1<<max(0,min(15,int(f.z[a].v.size())-3)));
          }
          if(val<record){
             best=j*32+h;record=val;
          }
      }
    }
    return best;
  }
  bool expose(const State&g,int code,int depth){
    int j=code/32,h=code%32;
    auto &b=g.z[j];int u=b.v[h];
    State f=g;
    f.z.erase(f.z.begin()+j);
    int y=f.add(1-f.p[u]);f.edge(u,y);
    int bit=b.bit^f.p[y];
    V r=b.v;r.erase(r.begin()+h);
    // The pinned contact is not a partial leaf.
    State C=f;
    V t=r;t.push_back(y);t.push_back(y);
    C.z.push_back({t,bit});
    if(!check(C,depth+1))return false;
    unsigned long long seen=0;
    for(int i=0;i<r.size();i++){
       int v=r[i];
       if(g.p[v]!=g.p[u] || u==v || (seen>>v&1))continue;
       seen|=1ull<<v;
       auto L=f;L.edge(y,v);
       V T=r;T.erase(T.begin()+i);T.push_back(y);
       L.z.push_back({T,bit});
       if(!check(L,depth+1))return false;
    }
    return split(f,r,V{y},bit,depth);
  }



  long long taits = 0;
  bool check(State g, int depth = 0) {
    peak = max(peak, depth);
    if(depth>=72 || g.cnt()>62 || g.z.size()>18){cause="size";return false;}
    if(!depth && squares(g)){++taits;return true;}
    ++ctr;
    if (maxcalls && ctr > maxcalls) {
      cause = "budget";
      return false;
    }
    maxn = max(maxn, g.cnt());
    vector<Block> znew;
    for (auto &b : g.z) {
      const int t = b.v.size();
      int d = 0;
      for (int v : b.v)
        d += g.p[v] ? 1 : -1;
      assert(t >= 2 && t <= 24 && d % 3 == 0);
      if (t == 2) {
        assert(g.p[b.v[0]] != g.p[b.v[1]]);
        g.flex.emplace_back(b.v[0], b.v[1]);
        g.type.push_back(depth ? 1+b.bit : 0);
        continue;
      }
      if(t==3 && *max_element(b.v.begin(),b.v.end())<D &&
          (b.v[0]==b.v[1] || b.v[0]==b.v[2] || b.v[1]==b.v[2]))return true;
      if (literal(g, b)) {
        int p = 1 - g.p[b.v.front()];
        if (b.bit != p)
          return true;
        int y = g.add(p);
        for (int v : b.v)
          g.edge(v, y);
      } else
        znew.push_back(b);
    }
    g.z = move(znew);
    if(g.cnt()>62 || g.cnt()+g.z.size()+g.flex.size()>80){cause="size";return false;}
    assert(g.cnt() <= 62);
    maxn = max(maxn, g.cnt());
    unsigned long long adj[64] = {};
    for (auto [i, j] : g.e) {
      assert(i != j);
      if (adj[i] >> j & 1)
        return true;
      adj[i] |= 1ull << j;
      adj[j] |= 1ull << i;
    }
    for (auto [i, j] : g.e)
      if (adj[i] & adj[j])
        return true;
    for (auto [i, j] : g.flex)
      if (!(adj[i] >> j & 1) && !(adj[i] & adj[j]))
        return true;
    stable_partition(g.z.begin(), g.z.end(),
                     [](const Block &b) { return b.v.size() > 3; });
    if(depth && badSwitch(g))return true;
    Solver s(g);
    s.stepLimit=steplimit;
    if (!s.search() && !arcs::tryPlan(s) && !s.emergency()) {
      if(disconnectedOrBridged(g))return true;
      State T = g;
      T.e.insert(T.e.end(), T.flex.begin(), T.flex.end());
      T.flex.clear();
      size_t vars=T.e.size();bool small=true;
      for(auto &b:T.z){vars+=b.v.size();if(b.v.size()>6)small=false;}
      if(small && vars<=64 && Tait(T).check()){++taits;return true;}
      if(s.cutShort){cause="DFS";return false;}
      cause = "no-plan";
      return false;
    }
    audit(g, s.selected, s.relax);
    ++words;
    string key;
    if (s.lim) {
      key = exactKey(g);
      if (proven.count(key)) {
        ++hits;
        return true;
      }
    }
    if(s.lim){
      int a=pickContact(g,s.selected,depth);
      if(a>=0){
        if(!expose(g,a,depth))return false;
        ++exposed;
        proven.insert(move(key));
        return true;
      }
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
      if (t == 3) {
        for (int pos = 0; pos < 3; pos++)
          if (pin >> pos & 1) {
            assert(b.branch<0);
            State F = g;
            F.z[j].branch=pos;
            ++arm;
            if (!check(F, depth + 1))
              return false;
          }
        continue;
      }
      Variations moves;
      moves.build(g,s.selected,j);
      Shift pinChange;
      for(int a=0;a<t;a++)if(pin>>a&1)pinChange^=moves.pin[b.v[a]];
      int sideMask=0;
      for (int a=0;a<t;a++)if(pin>>a&1)sideMask |= 1<<g.p[b.v[a]];
      bool mixed=(sideMask==3 && s.relax);
      for (int a = 0; a < t; a++)
        if ((pin >> a) & 1) {
          // With two pins at a repeated label, either single-pin exposure
          // gives the same child up to a permutation of the exits.
          if ((pin & ((1 << a) - 1)) &&
              b.v[a] == b.v[countr_zero((unsigned)pin)])
            continue;
          int i = b.v[a], p = 1 - g.p[i];
          // Leaf with a second exit to another exterior label.
          for (int c = 0; c < t; c++)
            if (c != a && g.p[b.v[c]] != p && b.v[c] != i) {
              int v = b.v[c];
              // The parity equation at a leaf fixes the third bit to the second
              // input. If that input is the requested bit, this pin is automatic.
              if (s.selected.forced[j][a]==s.selected.boundary[j][c] &&
                  (!(pin>>c&1) || s.selected.forced[j][c]==s.selected.boundary[j][a]))
                continue;
              if(pc(pin)==1 && (moves.reversible[v] || (moves.pin[i]^moves.delta[v]).any())) continue;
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
          if (!split(F, r, V{y}, b.bit ^ p, depth,
                     mixed ? nullptr : &s.selected, j, 1u << a,
                     pc(pin)==1?&moves:nullptr,pinChange))
            return false;
        }
      for (int sub = pin; sub; sub = (sub - 1) & pin)
        if (pc(sub) == 2) {
          int pin = sub;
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
          if (mixed && F.p[y] != F.p[z] &&
              !(sub==s.selected.masks[j] && (s.selected.forced[j][a]==s.selected.forced[j][c]
                       || (moves.pin[i]^moves.pin[v]).any()))) {
            ++adjacent;
            State Q = F;
            Q.edge(y, z);
            V B = r;
            B.push_back(y);
            B.push_back(z);
            Q.z.push_back({B, b.bit ^ 1});
            if (!check(Q, depth + 1))
              return false;
          }
          if (!split(F, r, V{y, z}, b.bit ^ F.p[y] ^ F.p[z], depth, &s.selected,
                     j, pin, sub==s.selected.masks[j]?&moves:nullptr,pinChange))
            return false;
        }
      for(int sub=pin;sub;sub=(sub-1)&pin)if(pc(sub)>=3){
        ++triple;
        State F=init;
        V r,A;
        int par=b.bit;
        for(int k=0;k<t;k++){
            int x=b.v[k];
            if(sub>>k&1){
                int y=F.add(1-g.p[x]);F.edge(x,y);
                A.push_back(y);par^=F.p[y];
            }else r.push_back(x);
        }
        if(!split(F,r,A,par,depth,&s.selected,j,sub,sub==pin?&moves:nullptr,pinChange))return false;
      }
    }
    if (done)
      ++settled;
    else {
      assert(!key.empty());
      proven.insert(move(key));
    }
    return true;
  }

  bool split(const State &F, V r, V pins, int sig, int depth,
             Plan const *sol = nullptr, int j = 0, unsigned cut = 0,
             const Variations *changes=nullptr, Shift pinChange={}) {
    int l = r.size(), k = pins.size();
    int cap[N] = {}, subset[N] = {};
    V labels;
    for (int i : r)
      if (++cap[i] == 1)
        labels.push_back(i);
    int init = 0;
    for (int v : pins)
      init += F.p[v] ? 1 : -1;
    int want = 0, one[N] = {};
    if (sol) {
      assert(pc(cut) == k);
      int m = 0;
      for (int a = 0; a < sol->boundary[j].size(); a++) {
        if (cut >> a & 1) {
          want ^= sol->forced[j][a];
          continue;
        }
        int v = r.at(m++);
        one[v] += sol->boundary[j][a];
      }
      assert(m == r.size());
    }
    TwinPairs orbit(F,labels,cap);
    auto go = [&](auto &&self, int at, int q, int d) -> bool {
      if (at < int(labels.size())) {
        int u = labels[at];
        for (int i = 0; i <= cap[u]; i++) {
          subset[u] = i;
          if (!self(self, at + 1, q + i, d + (F.p[u] ? i : -i)))
            return false;
        }
        return true;
      }
      if ((q==0 && k<=2) || q * 2 > l || d % 3)
        return true;
      // For equal sizes take a representative of each complementary pair.
      if (2 * q == l)
        for (int v : labels) {
          if (2 * subset[v] > cap[v])
            return true;
          if (2 * subset[v] < cap[v])
            break;
        }
      if(changes && changes->useful){
        Shift lhs=pinChange;
        for(int v:labels)if(subset[v]){
          if(subset[v]==cap[v])lhs^=changes->pairChange[v];
          else {
            if(changes->reversible[v])return true;
            lhs^=changes->delta[v];
          }
        }
        if(lhs.any())return true;
      }
      V A = pins, B = pins;
      for (int v : labels) {
        A.insert(A.end(), subset[v], v);
        B.insert(B.end(), cap[v] - subset[v], v);
      }
      int required = -1;
      if (sol) {
        int fail = 1 ^ want ^ ((sol->orient >> j) & int(A.size()) & 1);
        bool variable = false;
        for (int v : labels) {
          if (subset[v] == cap[v])
            fail ^= one[v] & 1;
          else if (subset[v]) {
            if (one[v] && one[v] != cap[v])
              variable = true;
            if (one[v])
              fail ^= subset[v] & 1;
          }
        }
        if (!variable)
          required = fail;
      }
      for (int p = 0; p < 2; p++) {
        if (required >= 0 && p != required)
          continue;
        if(orbit.repeated(p,subset))continue;
        State child = F;
        child.z.push_back({A, p});
        child.z.push_back({B, sig ^ p});
        if (!check(child, depth + 1))
          return false;
      }
      return true;
    };
    return go(go, 0, 0, init);
  }
};

#include <fstream>
#include <set>

int main(int argc, char **argv) {
  if (argc < 3) {
    cerr << "usage: cover layouts.txt side [threads] [first] [end] [maxcalls]\n";
    return 2;
  }
  initrules();arcs::prepare();
  string line;
  vector<string> lines;
  ifstream input(argv[1]);
  assert(input);
  while (getline(input, line)) {
    if (!line.empty() && line.back() == '\r')
      line.pop_back();
    if (!line.empty())
      lines.push_back(line);
  }
  SIDE=stoi(argv[2]);
  assert(SIDE==6 || SIDE==12);
  int jobs = argc > 3 ? stoi(argv[3]) : 4;
  int first = argc > 4 ? stoi(argv[4]) : 0,
      last = argc > 5 ? stoi(argv[5]) : int(lines.size());
  if(last<0)last=lines.size();
  if(argc>6)maxcalls=stoll(argv[6]);
  if(argc>7)steplimit=stoi(argv[7]);
  assert(jobs >= 1 && first >= 0 && first < last && last <= lines.size());
  long long roots = 0, calls = 0, bad = 0, except = 0, plans = 0, settled = 0,
            hits = 0, taits = 0;
  long long triples = 0, stars = 0, adjacent = 0, arm = 0;
  int mx = 0, dep = 0;
  auto start = chrono::steady_clock::now();
#pragma omp parallel for schedule(dynamic, 1) num_threads(jobs)                \
    reduction(+ : roots, calls, bad, except, plans, settled, hits, taits,      \
                  triples, stars, adjacent, arm) reduction(max : mx, dep)
  for (int i = first; i < last; i++) {
    if (i % 10000 == 0)  {
#pragma omp critical
      cerr << "starting " << i << " elapsed "
           << chrono::duration<double>(chrono::steady_clock::now() - start)
                  .count()
           << endl;
    }
    string layout=lines[i];
    int original=i,which=-1;
    if(layout.starts_with("UNRESOLVED ")){
        istringstream in(layout);
        string temp;
        in>>temp>>original>>temp>>which;
        assert(in && temp=="mask" && which>=0);
        getline(in,layout,'|');
        layout=layout.substr(1,layout.size()-2);
    }
    auto G = parse(layout);
    int free = 0;
    for (auto &w : G.z)
      free += w.v.size() > 2 && !literal(G, w);
    assert(which<(1<<free));
    for (int m = 0; m < (1 << free); m++) {
      if(which!=-1 && which!=m)continue;
      roots++;
      int l = 0;
      for (auto &w : G.z)
        w.bit = literal(G, w)     ? 1 - G.p[w.v.front()]
                : w.v.size() == 2 ? 0
                                  : ((m >> l++) & 1);
      assert(l == free);
      Engine e;
      if (!e.check(G)) {
        bad++;
#pragma omp critical
        cout << "UNRESOLVED " << original << " mask " << m << " " << layout << " | "
             << e.ctr << " " << e.cause << endl;
      }
#ifdef VERBOSE
#pragma omp critical
      cerr<<original<<" "<<m<<" "<<e.ctr<<" "<<e.cause<<" "<<chrono::duration<double>(chrono::steady_clock::now() - start).count()<<endl;
#endif
      hits += e.hits;
      calls += e.ctr;
      plans += e.words;
      settled += e.settled;
      mx = max(mx, e.maxn);
      dep = max(dep, e.peak);
      taits += e.taits;
      triples += e.triple;
      stars += e.exposed;
      adjacent += e.adjacent;
      arm += e.arm;
    }
  }
  cout << "index " << D / 2 << " layouts " << last - first << " roots " << roots
       << " paired-star cases " << except << " failures " << bad << endl;
  cout << "calls " << calls << " plans " << plans << " terminal plans "
       << settled << " cache hits " << hits << " Tait " << taits << endl;
  cout << "three pins " << triples << " bare stars " << stars
       << " adjacent pairs " << adjacent << " three-position arms " << arm
       << endl;
  cout << "max explicit " << mx << " max depth " << dep << endl;
  assert(except==0);
  return bad ? 1 : 0;
}
