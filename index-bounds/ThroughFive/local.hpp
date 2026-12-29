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
#if defined(INDEX_THREE)
constexpr int D = 6, SIDE = 6;
#elif defined(INDEX_FOUR)
constexpr int D = 8, SIDE = 4;
#else
constexpr int D = 10, SIDE = 8;
#endif
using V = vector<int>;
using E = pair<int, int>;
struct Block {
  V v;
  int bit;
};
struct State {
  V p;
  vector<E> e, flex;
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
bool flexok(int e, int f, int x, int y) { return x != y || e != f; }

int tricode(int a, int b, int c) { return a + 6 * b + 36 * c; }
int state(int bit, int d) { return 2 * (d - bit) + bit; }
int trirow[2][216];
void initrules() {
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
      trirow[s][m] = (literal || (pins <= 2 && ordinary)) ? 0 : -1;
      if (trirow[s][m] == 0 && !literal) {
        for (int j = 0; j < 3; j++) {
          bool works = false;
          for (int r = 0; r < 2; r++) {
            int d = sum + r - colors[j];
            if (degree[(j + 1) % 3] != d && degree[(j + 2) % 3] != d &&
                flexok(colors[j], r, degree[j], d))
              works = true;
          }
          if (!works)
            trirow[s][m] |= 1 << j;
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
    for (auto [u, v] : G.flex) {
      assert(adjN[u] < 3 && adjN[v] < 3 && u != v);
      int a = adjN[u]++, b = adjN[v]++;
      adj[u][a] = {v, b, -2};
      adj[v][b] = {u, a, -2};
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

  bool dfs(int t, int eq, int cost) {

    if (t == n) {
      assert(!eq);
      selected = {V(mask, mask + k), orient, V(w, w + n), {}, {}};
      return true;
    }
    int v = order[t], fixed = 0, bits = 0, ex = 0;
    for (int a = 0; a < 3; a++) {
      auto [x, r, i] = adj[v][a];
      if (i == -1 && tp[x] < t)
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
          if (i == -2 && tp[x] < t &&
              !flexok((b >> a) & 1, (w[x] >> r) & 1, d, degree[x])) {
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
            if (!(relax && G.z[x].v.size() == 4) && mask[x] &&
                opp[x] != color &&
                G.p[v] != G.p[G.z[x].v[countr_zero((unsigned)mask[x])]]) {
              ok = false;
              break;
            }
            if (pc(mask[x]) >= 2) {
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
            int r = trirow[G.z[j].bit ^ 1 ^ G.p[G.z[j].v[0]]]
                          [tricode(a[0], a[1], a[2])];
            if (r == -1 || (!lim && (r & arms[j]))) {
              ok = false;
              break;
            }
            mask[j] = r & arms[j];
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
    for (orient = 0; orient < (1 << kr); orient++) {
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
      fill(mask, mask + k, 0);
      if (dfs(0, goal, 0))
        return true;
    }
    return false;
  }
  bool search() {
    int big = k;
    for (int j = 0; j < k; j++) {
      assert(G.z[j].v.size() >= 3);
      costs[j] = 1;
    }
    if (run(0))
      return true;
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
    if (run(max(1, total)))
      return true;
    relax = true;
    if (run(max(1, total)))
      return true;
    maxpins = 3;
    for (int j = 0; j < k; j++)
      costs[j] = 1;
    return run(3) || run(4) || run(6) || run(3 * big);
  }
};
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
  for (auto [i, j] : g.flex) {
    int x = take(i), y = take(j);
    assert(flexok(x, y, degree[i], degree[j]));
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
      bool single = true;
      for (int z : d)
        if (z == total)
          single = false;
      if (!single) {
        int target = ((1 - g.p[B.v[0]]) ^ B.bit ^ (total % 2)), m = 0;
        for (int i = 0; i < 3; i++)
          if (d[i] % 2 == target) {
            ++m;
            assert(t[i] == target);
          }
        assert(m <= 2);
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
            if (h != d[a] && h != d[b] && (t[i] != x || d[i] != h))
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
    assert(mask == sol.masks[j] && pc(mask) <= 3);
    if (pc(mask) == 3)
      assert(fix[0] < 0 || fix[1] < 0);
    assert((relaxed && B.v.size() == 4) || fix[0] < 0 || fix[1] < 0 ||
           fix[0] == fix[1]);
    assert((count + flip * B.v.size()) % 2 == B.bit);
  }
  for (int i = 0; i < n; i++)
    assert(next[i] == 3);
}
