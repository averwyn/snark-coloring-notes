// SPDX-License-Identifier: MIT
// C++20. Each vertex word describes incidence bits in input order.
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Assertions are required.
#endif
using namespace std;
constexpr int N = 88;
constexpr int D = 12;
int SIDE=6;
using V = vector<int>;
using E = pair<int, int>;
struct Block {
  V v;
  int bit;
  int branch=-1; // Leaf arm chosen at this position (-1 if unspecified).
};
struct State {
  V p;
  vector<E> e, flex;
  V type; // 0 unknown, 1 class A, 2 class B
  vector<Block> z;
  int add(int side) {
    p.push_back(side);
    return p.size() - 1;
  }
  void edge(int u, int v) { e.emplace_back(min(u, v), max(u, v)); }
  string name() const {
    ostringstream out;
    for (int a : p)
      out << a;
    out << " ";
    for (auto [i, j] : e)
      out << char('A' + i) << char('A' + j);
    for (auto [i, j] : flex)
      out << " @" << char('A' + i) << char('A' + j);
    for (auto b : z) {
      out << " " << b.bit;
      for (int i : b.v)
        out << char('A' + i);
    }
    return out.str();
  }
  int cnt() const { return p.size(); }
};

int pc(int i) { return popcount((unsigned)i); }
struct Plan {
  V masks;
  int orient;
  V words;
  vector<V> boundary, forced;
};
bool flexok(int e, int f, int x, int y, int kind) {
  return x!=y || e!=f || x==2-e || (kind==1 && x==3*e) || (kind==2 && x==1+e);
}

int tricode(int a, int b, int c) { return a + 6 * b + 36 * c; }
int state(int bit, int d) { return 2 * (d - bit) + bit; }
int trirow[2][216], leafrow[2][216];
unsigned domain[8][8][16];
void initrules() {
  for(int f=0;f<8;f++)for(int c=0;c<8;c++)for(int x=0;x<16;x++)for(int b=0;b<8;b++){
    if((b&f)==c && !((x>>pc(b))&1))domain[f][c][x]|=1u<<b;
  }
  for (int s = 0; s < 2; s++)
    for (int m = 0; m < 216; m++) {
      int colors[3], degree[3], sum = 0;
      for (int i = 0, r = m; i < 3; i++, r /= 6) {
        colors[i] = r % 2;
        degree[i] = colors[i] + r % 6 / 2;
        sum += colors[i];
      }
      bool literal = true, ordinary = true;
      int h = s ^ (sum % 2), pins = 0;
      for (int i = 0; i < 3; i++) {
        if (degree[i] == sum)
          literal = false;
        if (degree[i] % 2 == h) {
          ++pins;
          if (colors[i] != h)
            ordinary = false;
        }
      }
      if ((sum==0 || sum==3) &&
          none_of(degree,degree+3,[&](int d){return d==1+sum/3;}))literal=true;
      bool even_rule=false;
      if (s==0 && (sum==1 || sum==2)){
         int majority=sum==2, nice=0;
         even_rule=true;
         for(int i=0;i<3;i++){
            int h=majority?3-degree[i]:degree[i];
            if(h!=1 && h!=2)even_rule=false;
            if(colors[i]==majority && h==1)nice++;
         }
         even_rule&=(nice!=0);
      }
      bool odd_rule = s==1;
      if(s==1 && (sum==0 || sum==3)){
        int a=0,h=0;
        for(int i:degree){a+=i==sum;h+=i==1+sum/3;}
        if(a==1 && h==2)odd_rule=false;
      }
      trirow[s][m] = (literal || even_rule || odd_rule || (pins <= 2 && ordinary)) ? 0 : -1;
      {
        for (int j = 0; j < 3; j++) {
          bool works = false;
          for (int r = 0; r < 2; r++) {
            int d = sum + r - colors[j];
            if (degree[(j + 1) % 3] != d && degree[(j + 2) % 3] != d &&
                flexok(colors[j], r, degree[j], d, 1+s))
              works = true;
          }
          if (!works){
            leafrow[s][m] |= 1 << j;
            if(trirow[s][m]>=0 && !literal)trirow[s][m] |= 1 << j;
          }
        }
      }
    }
}
struct Solver {
  State const &G;
  int n, k, kr;
  int prevstate[N][3] = {}, arms[N] = {};
  struct Arc {
    int id, r, slot;
  };
  Arc adj[N][3];
  int adjN[N] = {};
  int tp[N], order[N], w[N], degree[N], mask[N] = {}, last[N], rem[N], opp[N],
                                        score[N][8];
  int orient, goal;
  int future[N+1] = {};
  unsigned allow[N] = {};
  long long visited=0;
  int armCost=1;
  int stepLimit=0;
  int perTry=500,steps=0;
  bool cutShort=false;
  // This negative-only heuristic never supplies a proof. Each selected plan
  // is audited from scratch even if the heuristic has pruned other witnesses.
  using U64=unsigned long long;
  struct Memo {U64 hash,epoch;int cost;};
  static thread_local Memo tab[16384];
  static thread_local U64 serial;
  U64 active[N]={};
  bool prior(int t,int eq,int cost){
    U64 seed=eq*6337u+t;
    for(U64 f=active[t];f;f&=f-1){
      int v=countr_zero(f);
      seed=seed*0x9e3779b185ebca87ULL+1+w[v];
    }
    for(int j=0;j<kr;j++)if(last[j]>=t){
      int k=pc(mask[j]);
      if(k && !relax){
        int v=G.z[j].v[countr_zero(unsigned(mask[j]))];
        k+=16*(1+opp[j]+2*G.p[v]);
      }
      seed=seed*0xd6e8feb86659fd93ull+k;
    }
    seed^=seed>>29;seed*=0x5052b179d76bcc4dull;
    auto &cell=tab[seed>>50];
    if(cell.epoch==serial && cell.hash==seed && cell.cost<=cost)return true;
    cell={seed,serial,cost};
    return false;
  }
  Plan selected;
  Solver(const State &g) : G(g) {
    n = G.cnt();
    k = G.z.size();
    kr = k;
    while (kr && G.z[kr - 1].v.size() == 3)
      kr--;
    for (int j = kr; j < k; j++) {
      for (int h = 0; h < 3; h++) {
        auto &v = G.z[j].v;
        int a = v[(h + 1) % 3], b = v[(h + 2) % 3], i = v[h];
        if (a == b ||
            find(G.e.begin(), G.e.end(), E{min(a, b), max(a, b)}) != G.e.end())
          continue;
        if (i == a || i == b || (i < D && ((i ^ 1) == a || (i ^ 1) == b)))
          arms[j] |= 1 << h;
      }
    }
    assert(n < N && k < 20);
    for (auto [u, v] : G.e) {
      assert(adjN[u] < 3 && adjN[v] < 3 && u != v);
      int a = adjN[u]++, b = adjN[v]++;
      adj[u][a] = {v, b, -1};
      adj[v][b] = {u, a, -1};
    }
    int linkId=0;
    for (auto [u, v] : G.flex) {
      int kind=G.type.at(linkId++);
      assert(adjN[u] < 3 && adjN[v] < 3 && u != v);
      int a = adjN[u]++, b = adjN[v]++;
      adj[u][a] = {v, b, -2-kind};
      adj[v][b] = {u, a, -2-kind};
    }
    for (int j = 0; j < k; j++) {
      const V &v = G.z[j].v;
      for (int i = 0; i < (int)v.size(); i++) {
        int x = v[i];
        assert(adjN[x] < 3);
        adj[x][adjN[x]++] = {n + j, 1 - G.p[x], i};
      }
    }
    for (int i = 0; i < n; i++)
      assert(adjN[i] == 3);
    bool done[N] = {};
    int seen[N] = {};
    for (int t = 0; t < n; t++) {
      int best = -1, sel = -1;
      for (int v = 0; v < n; v++)
        if (!done[v]) {
          assert(adjN[v] == 3);
          int weight = 0;
          for (auto [x, r, i] : adj[v]) {
            if (i < 0)
              weight += 1 + done[x] * 30;
            else {
              int q = G.z[x - n].v.size() - seen[x - n];
              weight += 3 + (q == 1 ? 22 : q == 2 ? 6 : 0);
            }
          }
          if (weight > best)
            best = weight, sel = v;
        }
      done[sel] = true;
      order[t] = sel;
      tp[sel] = t;
      for (auto [x, r, i] : adj[sel])
        if (i >= 0)
          seen[x - n]++, last[x - n] = t;
    }
    for (int t = 0; t < n; t++) {
      int v=order[t];
      for(auto [x,r,i]:adj[v]){
        int end=(i<0?tp[x]:(x-n>=kr?last[x-n]:-1));
        for(int z=t+1;z<=end;z++)active[z]|=1ull<<v;
      }
      rem[t] = 0;
      for (int j = 0; j < k; j++)
        if (last[j] == t)
          rem[t] |= 1 << j;
    }
  }
  // Controls and callback for an admissible set of pin requests.
  int lim = 0;
  int costs[N];

  int maxpins = 2;
  bool relax = false;

  int options=0,bestquality=1000000000;
  int quality() {
    int answer=0;
    for(int j=kr;j<k;j++)answer+=pc(mask[j])*2;
    for(int j=0;j<kr;j++)if(mask[j]){
      auto& B=G.z[j].v;
      int t=B.size(),num=pc(mask[j]),cc[24]={};
      for(int i=0;i<t;i++){
        int v=B[i];
        for(int a=0;a<3;a++)if(adj[v][a].slot==i && adj[v][a].id==n+j)
          cc[i]=w[v]>>a&1;
      }
      for(int i=0;i<t;i++)if(mask[j]>>i&1){
        int u=B[i],force=(degree[u]==cc[i]);
        bool identical=false;
        for(int z=0;z<i;z++)if(B[z]==u)identical=true;
        if(identical)continue;
        int sames=0;
        for(int h=0;h<t;h++)if(i!=h){
          int v=B[h];
          if(G.p[v]==G.p[u]){
            ++sames;
            if(v==u || (u<D && (u^1)==v)){
              answer+=t+3;
              continue;
            }
            if(cc[h]!=force || ((mask[j]>>h&1) && (degree[v]==cc[h])!=cc[i]))
              answer+=3+t;
          }else if(relax && (mask[j]>>h&1) && force!=(degree[v]==cc[h]))answer+=t*10;
        }
        if(t>6 || (sames+1!=t && t>4))answer+=(1<<min(t-2,18));
        answer+=1;
      }
      if(num>1)answer+=((1<<(num-1))-1)*(1<<min(t-1,18));
    }
    return answer;
  }
  bool dfs(int t, int eq, int cost) {

    if (++steps>perTry || (stepLimit && ++visited>stepLimit)) {
      cutShort=true;
      return false;
    }
    if (t == n) {
      assert(!eq);
      int val=lim>2?quality():0;
      if(val<bestquality){
        bestquality=val;
        selected={V(mask,mask+k),orient,V(w,w+n),{},{}};
      }
      return ++options>=(lim>30?20:8) || val<=3;
    }
    if(t>=2 && steps>80 && prior(t,eq,cost))return false;
    int v = order[t], fixed = 0, bits = 0, ex = 0;
    for (int a = 0; a < 3; a++) {
      auto [x, r, i] = adj[v][a];
      if (i == -1 && tp[x] < t)
        fixed |= 1 << a, bits |= ((w[x] >> r) & 1) << a, ex |= 1 << degree[x];
    }
    int lim2 = lim - cost - future[t+1];
    for (unsigned poss=allow[v] & domain[fixed][bits][ex]; poss; poss&=poss-1) {
      int b=countr_zero(poss);
      if (score[v][b] <= lim2) {
        int y = eq, d = pc(b), add = score[v][b];
        bool ok = true;
        int active[3], ct = 0;
        for (int a = 0; a < 3; a++) {
          auto [x, r, i] = adj[v][a];
          if (i <= -2 && tp[x] < t &&
              !flexok((b >> a) & 1, (w[x] >> r) & 1, d, degree[x],-2-i)) {
            ok = false;
            break;
          }
          if (i < 0)
            continue;
          x -= n;
          int c = (b >> a) & 1;
          if (x >= kr) {
            prevstate[x][i] = state(c, d);
            continue;
          }
          y ^= c << x;
          if ((d & 1) == (r ^ (orient >> x & 1))) {
            if (pc(mask[x]) >= maxpins) {
              ok = false;
              break;
            }
            int color = int(d == c);
            if (!relax && mask[x] &&
                opp[x] != color &&
                G.p[v] != G.p[G.z[x].v[countr_zero((unsigned)mask[x])]]) {
              ok = false;
              break;
            }
            if (!relax && pc(mask[x]) >= 2) {
              int a = countr_zero((unsigned)mask[x]),
                  b = countr_zero((unsigned)(mask[x] & (mask[x] - 1)));
              if (G.p[v] != G.p[G.z[x].v[a]] ||
                  G.p[G.z[x].v[a]] != G.p[G.z[x].v[b]]) {
                ok = false;
                break;
              }
            }
            if (!mask[x])
              opp[x] = color; // same internal bits needed across classes
            mask[x] |= 1 << i;
            active[ct++] = x * 32 + i;
          }
        }
        if (ok && !(y & rem[t])) {
          for (unsigned z = unsigned(rem[t]) >> kr; z; z &= z - 1) {
            int j = kr + countr_zero(z);
            auto a = prevstate[j];
            int code=tricode(a[0],a[1],a[2]);
            int side=G.z[j].bit ^ 1 ^ G.p[G.z[j].v[0]],h=G.z[j].branch;
            int r = h<0?trirow[side][code] : (leafrow[side][code]>>h&1)?-1:0;
            if (r == -1 || (!lim && (r & arms[j]))) {
              ok = false;
              break;
            }
            mask[j] = r & arms[j];
            add += armCost*pc(mask[j]);
            if(add>lim2){ok=false;break;}
          }
        }
        if (ok && !(y & rem[t])) {
          w[v] = b;
          degree[v] = d;
          if (dfs(t + 1, y, cost + add))
            return true;
        }
        while (ct) {
          int u = active[--ct];
          mask[u / 32] ^= 1 << (u % 32);
        }
      }
    }
    return false;
  }
  bool run(int m) {
    lim = m;options=0;bestquality=1000000000;
    for (orient = 0; orient < (1 << max(0,kr-1)); orient++) {
      goal = 0;
      for (int j = 0; j < k; j++)
        if (j < kr)
          goal |= (G.z[j].bit ^ ((orient >> j & 1) & (G.z[j].v.size() % 2)))
                  << j;
      for (int x = 0; x < n; x++)
        for (int b = 0; b < 8; b++) {
          score[x][b] = 0;
          for (int a = 0; a < 3; a++) {
            auto [j, r, i] = adj[x][a];
            if (i < 0)
              continue;
            j -= n;
            if (j >= kr)
              continue;
            if ((pc(b) & 1) == (r ^ (orient >> j & 1))) {
              if ((b >> a & 1) != (pc(b) & 1))
                score[x][b] = 99999;
              score[x][b] += costs[j];
            }
          }
        }
      bool go=true;
      future[n]=0;
      for(int tt=n-1;tt>=0;tt--){
        int x=order[tt];
        allow[x]=0;
        int lowest=99999;
        for(int b=0;b<8;b++)if(score[x][b]<=lim){
             lowest=min(lowest,score[x][b]); allow[x]|=1u<<b;
        }
        future[tt]=future[tt+1]+lowest;
        if(future[tt]>lim){go=false;break;}
      }
      if(!go)continue;
      fill(mask, mask + k, 0);
      if (stepLimit && visited>stepLimit)return false;
      steps=0;++serial;
      if (dfs(0, goal, 0) || options)
        return true;
    }
    return false;
  }
  bool emergency(){
    cutShort=false;visited=0;
    stepLimit=std::max(stepLimit,5000000);
    perTry=200000;
    armCost=0;relax=true;maxpins=4;
    for(int j=0;j<k;j++)costs[j]=1;
    if(run(3)||run(6)||run(12))return true;
    maxpins=8;visited=0;cutShort=false;
    return run(32);
  }
  bool search() {
    for(int cap:{3400,28000,480000}){
      perTry=cap;cutShort=false;armCost=1;maxpins=2;relax=false;
      if(attempt())return true;
      if(!cutShort || (stepLimit && visited>stepLimit))break;
    }
    return false;
  }
  bool attempt() {
    int big = k;
    for (int j = 0; j < k; j++) {
      assert(G.z[j].v.size() >= 3);
      costs[j] = 1;
    }
    if (run(0))return true;
    if (!big)
      return false;
    // Prefer solutions using smaller pieces.
    int total = 0;
    for (int j = 0; j < kr; j++) {
      int t = G.z[j].v.size();
      costs[j] = min(120, 1 + (t - 4) * (t - 3) / 2);
      total += costs[j] * 2;
    }
    for (int c : {1, 2, 4, 7, 11, 16, 22, 30, 43, 60, 90, 130, 200})
      if (c < total && run(c))
        return true;
    armCost=0;
    if (run(max(1, total)))return true;
    relax = true;
    if (run(max(1, total)))
      return true;
    maxpins = 3;
    for (int j = 0; j < k; j++)
      costs[j] = 1;
    if(run(3) || run(4) || run(6) || run(3 * big))return true;
    for(maxpins=4;maxpins<=8;maxpins++)if(run(50))return true;
    return false;
  }
};
thread_local Solver::Memo Solver::tab[16384];
thread_local Solver::U64 Solver::serial;
int read_id(char c) {
  int result = c >= 'a' ? c - 'a' + 10 : c - '0';
  assert(0 <= result && result < D);
  return result;
}
State parse(string line) {
  State g;
  for (int j = 0; j < D; j++) {
    g.add(j / SIDE);
    if (j % 2)
      g.edge(j - 1, j);
  }
  istringstream in(line);
  string s;
  in >> s;
  if (s != "-")
    for (int i = 0; i < (int)s.size(); i += 2)
      g.edge(read_id(s[i]), read_id(s[i + 1]));
  while (in >> s) {
    V v;
    for (char c : s)
      v.push_back(read_id(c));
    g.z.push_back({v, 0});
  }
  return g;
}
// Independent check of the chosen local word. Reconstruct incidences in
// input order. Only calls ending here can rely on a binary witness.
void audit(const State &g, Plan &sol, bool relaxed) {
  sol.boundary.resize(g.z.size());
  sol.forced.resize(g.z.size());
  int n = g.cnt();
  assert(sol.words.size() == n && sol.masks.size() == g.z.size());
  int next[N] = {}, degree[N] = {};
  for (int v = 0; v < n; v++) {
    int b = sol.words[v];
    assert(b >= 0 && b < 8);
    degree[v] = b % 2 + b / 2 % 2 + b / 4 % 2;
  }
  auto take = [&](int v) {
    assert(next[v] < 3);
    return (sol.words[v] >> (next[v]++)) & 1;
  };
  for (auto e : g.e) {
    auto [u, v] = e;
    int a = take(u), b = take(v), i = degree[u], j = degree[v];
    assert(a == b && i != j);
  }
  assert(g.type.size()==g.flex.size());
  int linkId=0;
  for (auto [i, j] : g.flex) {
    int x = take(i), y = take(j),kind=g.type.at(linkId++);
    assert(kind>=0 && kind<=2);
    if(x==y && degree[i]==degree[j]){
      if(degree[i]==3*x)assert(kind==1);
      if(degree[i]==1+x)assert(kind==2);
    }
  }
  for (int j = 0; j < g.z.size(); j++) {
    const Block &B = g.z[j];
    int flip = (sol.orient >> j) & 1;
    if (B.v.size() == 3) {
      // Independent three-position check. Test the local lists without
      // consulting the table used in the search.
      int t[3], d[3], total = 0, bad = 0;
      for (int i = 0; i < 3; i++) {
        int v = B.v[i];
        t[i] = take(v);
        d[i] = degree[v];
        total += t[i];
      }
      if(B.branch>=0){
        int i=B.branch,a=(i+1)%3,b=(i+2)%3,odd=B.bit^(1-g.p[B.v[0]]);
        bool works=false;
        for(int x:{0,1}){
          int h=t[a]+t[b]+x;
          works|=h!=d[a] && h!=d[b] && (t[i]!=x || d[i]!=h || (odd?h!=3*x:h!=1+x));
        }
        assert(works && sol.masks[j]==0);
        continue;
      }
      bool single = true;
      for (int z : d)
        if (z == total)
          single = false;
      if(t[0]==t[1] && t[0]==t[2] && d[0]!=1+t[0] && d[1]!=1+t[0] && d[2]!=1+t[0]) single=true;
      if (!single) {
        int target = ((1 - g.p[B.v[0]]) ^ B.bit ^ (total % 2)), m = 0;
        bool compatible=true;
        for (int i = 0; i < 3; i++)
          if (d[i] % 2 == target) {
            ++m;
            compatible &= t[i]==target;
          }
        int odd=B.bit^1^g.p[B.v[0]];
        if(odd){
           int d0=0,d1=0;
           for(int v:d)d0+=v==total,d1+=v==1+total/3;
           assert((total!=0 && total!=3) || (d0!=1 || d1!=2));
        }else if(m>2 || !compatible){
          assert(B.bit==(1-g.p[B.v[0]]) && (total==1 || total==2));
          int states[3];
          for(int i=0;i<3;i++){
            int r=d[i]+2*t[i];
            states[i]=total==1?r:5-r;
          }
          sort(states,states+3);
          assert(states[0]==1 && (states[1]==1 || states[1]==2)
             && (states[2]==3 || states[2]==4));
        }
        for (int i = 0; i < 3; i++) {
          int a = (i + 1) % 3, b = (i + 2) % 3;
          auto neighbor = [&](int x, int y) {
            for (auto [u, v] : g.e)
              if ((u == x && v == y) || (u == y && v == x))
                return true;
            return false;
          };
          if (B.v[a] == B.v[b] || neighbor(B.v[a], B.v[b]))
            continue;
          int v = B.v[i];
          if (v != B.v[a] && v != B.v[b] && !neighbor(v, B.v[a]) &&
              !neighbor(v, B.v[b]))
            continue;
          bool passes = false;
          for (int x : {0, 1}) {
            int h = t[a] + t[b] + x;
            if (h != d[a] && h != d[b] && (t[i] != x || d[i] != h || (odd ? h!=3*x : h!=1+x)))
              passes = true;
          }
          if (!passes)
            bad |= 1 << i;
        }
      }
      assert(sol.masks[j] == bad);
      continue;
    }
    int count = 0, mask = 0, fix[2] = {-1, -1};
    for (int i = 0; i < B.v.size(); i++) {
      int v = B.v[i], a = take(v), d = degree[v];
      int r = (1 - g.p[v]) ^ flip;
      count += a;
      sol.boundary[j].push_back(a);
      sol.forced[j].push_back(d == a);
      if (d % 2 == r) {
        mask |= 1 << i;
        int val = -1;
        for (int pin = 0; pin <= 1; pin++)
          if ((a + pin * 2) % 2 == r && a + pin * 2 != d)
            val = pin;
        assert(val >= 0);
        fix[r] = val;
      }
    }
    assert(mask == sol.masks[j] && pc(mask) <= 8);
    if (!relaxed && pc(mask) == 3)
      assert(fix[0] < 0 || fix[1] < 0);
    assert(relaxed || fix[0] < 0 || fix[1] < 0 ||
           fix[0] == fix[1]);
    assert((count + flip * B.v.size()) % 2 == B.bit);
  }
  for (int i = 0; i < n; i++)
    assert(next[i] == 3);
}
