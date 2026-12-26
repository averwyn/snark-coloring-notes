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
constexpr int N = 88; // internal IDs
using V = vector<int>;
using E = pair<int, int>;
struct Block {
  V v;
  int bit;
};
struct State {
  V p;
  vector<E> e;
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
};
struct Solver {
  State const &G;
  int n, k;
  struct Arc {
    int id, r, slot;
  };
  Arc adj[N][3];
  int adjN[N] = {};
  int tp[N], order[N], w[N], degree[N], mask[N] = {}, last[N], rem[N], opp[N],
                                        score[N][8];
  int orient, goal;
  Plan selected;
  Solver(const State &g) : G(g) {
    n = G.cnt();
    k = G.z.size();
    assert(n < N && k < 20);
    for (auto [u, v] : G.e) {
      int a = adjN[u]++, b = adjN[v]++;
      adj[u][a] = {v, b, -1};
      adj[v][b] = {u, a, -1};
    }
    for (int j = 0; j < k; j++) {
      const V &v = G.z[j].v;
      for (int i = 0; i < (int)v.size(); i++) {
        int x = v[i];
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
      rem[t] = 0;
      for (int j = 0; j < k; j++)
        if (last[j] == t)
          rem[t] |= 1 << j;
    }
  }
  // Controls and callback for an admissible set of pin requests.
  int lim = 0;
  int costs[N];

  static constexpr int maxpins = 2;

  bool dfs(int t, int eq, int cost) {

    if (t == n) {
      assert(!eq);
      selected = {V(mask, mask + k), orient, V(w, w + n)};
      return true;
    }
    int v = order[t], fixed = 0, bits = 0, ex = 0;
    for (int a = 0; a < 3; a++) {
      auto [x, r, i] = adj[v][a];
      if (i < 0 && tp[x] < t)
        fixed |= 1 << a, bits |= ((w[x] >> r) & 1) << a, ex |= 1 << degree[x];
    }
    int lim2 = lim - cost;
    for (int b = bits; b < 8; b++)
      if ((b & fixed) == bits && ((ex >> pc(b)) & 1) == 0 &&
          score[v][b] <= lim2) {
        int y = eq, d = pc(b);
        bool ok = true;
        int active[3], ct = 0;
        for (int a = 0; a < 3; a++) {
          auto [x, r, i] = adj[v][a];
          if (i < 0) continue;
          x -= n;
          int c = (b >> a) & 1;
          y ^= c << x;
          if ((d & 1) == (r ^ (orient >> x & 1))) {
            if (pc(mask[x]) >= maxpins) {
              ok = false;
              break;
            }
            int color = int(d == c);
            if (mask[x] && opp[x] != color &&
                G.p[v] != G.p[G.z[x].v[countr_zero((unsigned)mask[x])]]) {
              ok = false;
              break;
            }
            if (!mask[x])
              opp[x] = color; // same internal bits needed across classes
            mask[x] |= 1 << i;
            active[ct++] = x * 32 + i;
          }
        }
        if (ok && !(y & rem[t])) {
          w[v] = b;
          degree[v] = d;
          if (dfs(t + 1, y, cost + score[v][b]))
            return true;
        }
        while (ct) {
          int u = active[--ct];
          mask[u / 32] ^= 1 << (u % 32);
        }
      }
    return false;
  }
  bool run(int m) {
    lim = m;
    for (orient = 0; orient < (1 << k); orient++) {
      goal = 0;
      for (int j = 0; j < k; j++)
        goal |= (G.z[j].bit ^ ((orient >> j & 1) & (G.z[j].v.size() % 2))) << j;
      for (int x = 0; x < n; x++)
        for (int b = 0; b < 8; b++) {
          score[x][b] = 0;
          for (int a = 0; a < 3; a++) {
            auto [j, r, i] = adj[x][a];
            if (i < 0)
              continue;
            j -= n;
            if ((pc(b) & 1) == (r ^ (orient >> j & 1))) {
              if ((b >> a & 1) != (pc(b) & 1))
                score[x][b] = 999;
              score[x][b] += costs[j];
            }
          }
        }
      fill(mask, mask + k, 0);
      if (dfs(0, goal, 0))
        return true;
    }
    return false;
  }
  bool search() {
    int big = k;
    for (int j=0;j<k;j++) {
      assert(G.z[j].v.size()>=5);
      costs[j]=1;
    }
    if (run(0))return true;
    if (!big)
      return false;
    // Prefer solutions using smaller pieces.
    for (int j = 0; j < k; j++)
      costs[j] = min(4, (int)G.z[j].v.size() - 3);
    return run(2) || run(4) || run(8) || (big > 1 && run(8 * big));
  }
};
State parse(string line) {
  State g;
  for (int j = 0; j < 10; j++) {
    g.add(j / 8);
    if (j % 2)
      g.edge(j - 1, j);
  }
  istringstream in(line);
  string s;
  in >> s;
  if (s != "-")
    for (int i = 0; i < (int)s.size(); i += 2)
      g.edge(s[i] - 48, s[i + 1] - 48);
  while (in >> s) {
    V v;
    for (char c : s)
      v.push_back(c - 48);
    g.z.push_back({v, 0});
  }
  return g;
}
// Independent check of the chosen local word. Reconstruct incidences in
// input order. Only calls ending here can rely on a binary witness.
void audit(const State &g, const Plan &sol) {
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
  for (int j = 0; j < g.z.size(); j++) {
    const Block &B = g.z[j];
    int flip = (sol.orient >> j) & 1;
    int count = 0, mask = 0, fix[2] = {-1, -1};
    for (int i = 0; i < B.v.size(); i++) {
      int v = B.v[i], a = take(v), d = degree[v];
      int r = (1 - g.p[v]) ^ flip;
      count += a;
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
    assert(mask == sol.masks[j] && pc(mask) <= 2);
    assert(fix[0] < 0 || fix[1] < 0 || fix[0] == fix[1]);
    assert((count + flip * B.v.size()) % 2 == B.bit);
  }
  for (int i = 0; i < n; i++)
    assert(next[i] == 3);
}
