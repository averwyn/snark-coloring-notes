// SPDX-License-Identifier: MIT
// Adapted from local.hpp and cover.cpp in ThroughFive. (MIT.)
// A word has three bits in edge, flexible link and block incidence order.
// At vertices 2 and 3, the last bit is the fixed exterior bit.
// Only the successful plans, rechecked by audit, are used in the proof.
// Returning false anywhere means "not certified", never "impossible".
#include <algorithm>
#include <bit>
#include <cassert>
#include <iostream>
#include <sstream>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error Assertions are required.
#endif
using namespace std;
constexpr int N = 88;
int input[4] = {0, 0, 0, 0}, forbidden[4] = {0, 0, 0, 0};
bool test(unsigned x, unsigned b) {
  return ((b >> 2) == input[x]) && (popcount(b) != forbidden[x]);
}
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
};
bool flexok(int e, int f, int x, int y) { return x != y || e != f; }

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
    for (int i : {2, 3}) {
      assert(adjN[i] == 2);
      adj[i][adjN[i]++] = {i, 2, -3};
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
  bool relax = false;

  bool dfs(int t, int eq, int cost) {

    if (t == n) {
      assert(!eq);
      selected = {V(mask, mask + k), orient, V(w, w + n)};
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
          score[v][b] <= lim2 && ((v != 2 && v != 3) || test(v, b))) {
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
    for (int j = 0; j < k; j++) {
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
    return false;
  }
};
// Independent check of the chosen local word. Reconstruct incidences in
// input order. Only calls ending here can rely on a binary witness.
void audit(const State &g, Plan &sol, bool relaxed) {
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
    assert((relaxed && B.v.size() == 4) || fix[0] < 0 || fix[1] < 0 ||
           fix[0] == fix[1]);
    assert((count + flip * B.v.size()) % 2 == B.bit);
  }
  for (int i : {2, 3}) {
    assert(next[i] == 2 && test(i, sol.words[i]));
    next[i]++;
  }
  for (int i = 0; i < n; i++)
    assert(next[i] == 3);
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

// In the edge-simulation pass only, exclude the fully exposed 10-vertex
// example. Labels 0,1 denote a,b, labels 2,3 denote x,y. No virtual
// triple or flexible link may be involved in this exclusion.
static bool is_exception(const State &g) {
  if (g.cnt() != 10 || !g.flex.empty() || !g.z.empty())
    return false;
  vector<E> target = {{0, 1}, {0, 2}, {1, 3}, {2, 4}, {3, 5}, {0, 6}, {4, 6},
                      {1, 7}, {5, 7}, {4, 8}, {5, 8}, {6, 9}, {7, 9}, {8, 9}};
  auto observed = g.e;
  sort(observed.begin(), observed.end());
  V perm = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9};
  do {
    auto image = target;
    for (auto &[a, b] : image) {
      a = perm[a];
      b = perm[b];
      if (a > b)
        swap(a, b);
    }
    sort(image.begin(), image.end());
    if (image == observed)
      return true;
  } while (next_permutation(perm.begin() + 4, perm.end()));
  return false;
}
struct Engine {
  bool edge_pass = false;
  long long exceptions = 0;
  long long ctr = 0, settled = 0, words = 0;
  int maxn = 0, peak = 0;
  long long adjacent = 0, peels = 0;
  string cause;
  unordered_set<string> proven;
  long long hits = 0;

  bool check(State g, int depth = 0) {
    peak = max(peak, depth);
    assert(depth < 80 && g.cnt() <= 62 && g.z.size() <= 18);
    ++ctr;
    maxn = max(maxn, g.cnt());
    if (edge_pass) {
      // Expose all possible singleton cases before assuming that
      // each surviving block is nonsingleton. Recurring on other
      // blocks can reintroduce a case and causes harmless extra work.
      for (int j = 0; j < g.z.size(); j++) {
        const auto &b = g.z[j];
        if (!literal(g, b))
          continue;
        int p = 1 - g.p[b.v.front()];
        if (b.bit != p)
          continue;
        State H = g;
        H.z.erase(H.z.begin() + j);
        int y = H.add(p);
        for (int v : b.v)
          H.edge(v, y);
        if (!check(H, depth + 1))
          return false;
      }
      if (is_exception(g)) {
        ++exceptions;
        return true;
      }
    }
    vector<Block> znew;
    for (auto &b : g.z) {
      const int t = b.v.size();
      int d = 0;
      for (int v : b.v)
        d += g.p[v] ? 1 : -1;
      assert(t >= 2 && t <= 20 && d % 3 == 0);
      if (t == 2) {
        assert(g.p[b.v[0]] != g.p[b.v[1]]);
        g.flex.emplace_back(b.v[0], b.v[1]);
        continue;
      }
      if (!edge_pass && literal(g, b)) {
        int p = 1 - g.p[b.v.front()];
        int y = g.add(p);
        for (int v : b.v)
          g.edge(v, y);
      } else
        znew.push_back(b);
    }
    g.z = move(znew);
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
    stable_partition(g.z.begin(), g.z.end(),
                     [](const Block &b) { return b.v.size() > 3; });
    // Exact labelled state. Its two fixed outside demands are constant
    // during a root call. Store successes only, after checking children.
    string key = g.name();
    if (proven.count(key)) {
      ++hits;
      return true;
    }
    Solver s(g);
    if (!s.search()) {

      if (g.z.empty() || g.z.front().v.size() > 10 ||
          depth > (edge_pass ? 5 : 4)) {
        cause = g.name();
        return false;
      }
      if (!peel(g, depth))
        return false;
      proven.insert(key);
      return true;
    }
    audit(g, s.selected, s.relax);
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
          if (s.relax && t == 4 && F.p[y] != F.p[z]) {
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
          if (!split(F, r, V{y, z}, b.bit ^ F.p[y] ^ F.p[z], depth))
            return false;
        }
    }
    if (done)
      ++settled;
    proven.insert(key);
    return true;
  }

  // No useful word. Expose a chosen hidden contact and cover every
  // possible remainder. The choice is existential, its children universal.
  bool peel(State const &g, int depth) {
    ++peels;
    for (int j = 0; j < g.z.size(); j++) {
      auto b = g.z[j];
      int t = b.v.size();
      if (t <= 2)
        continue;
      for (int i = 0; i < t; i++) {
        State H = g;
        H.z.erase(H.z.begin() + j);
        int u = b.v[i], p = 1 - g.p[u], a = H.add(p);
        H.edge(u, a);
        bool ok = true;
        V r;
        for (int c = 0; c < t; c++)
          if (c != i) {
            r.push_back(b.v[c]);
            if (g.p[b.v[c]] == p || b.v[c] == u)
              continue;
            State T = H;
            T.edge(b.v[c], a);
            V z{a};
            for (int f = 0; f < t; f++)
              if (f != i && f != c)
                z.push_back(b.v[f]);
            T.z.push_back({z, b.bit ^ p});
            if (!check(T, depth + 1)) {
              ok = false;
              break;
            }
          }
        if (!ok)
          continue;
        if (!split(H, r, V{a}, b.bit ^ p, depth))
          continue;
        r.push_back(a);
        r.push_back(a);
        H.z.push_back({r, b.bit ^ p});
        if (!check(H, depth + 1))
          continue;
        return true;
      }
    }

    return false;
  }
  // Enumerate every unordered split, with both parities. No cut from
  // an order-minimality condition is excluded. A zero-old-position
  // shore is permitted provided it receives at least two new positions.
  bool split(const State &F, V r, V pins, int sig, int depth) {
    int l = r.size(), k = pins.size();
    int cap[N] = {}, subset[N] = {};
    V labels;
    for (int i : r)
      if (++cap[i] == 1)
        labels.push_back(i);
    int init = 0;
    for (int v : pins)
      init += F.p[v] ? 1 : -1;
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
      if (q + k < 2 || q * 2 > l || d % 3)
        return true;
      // For equal sizes take a representative of each complementary pair.
      if (2 * q == l)
        for (int v : labels) {
          if (2 * subset[v] > cap[v])
            return true;
          if (2 * subset[v] < cap[v])
            break;
        }
      V A = pins, B = pins;
      for (int v : labels) {
        A.insert(A.end(), subset[v], v);
        B.insert(B.end(), cap[v] - subset[v], v);
      }
      for (int p = 0; p < 2; p++) {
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
  string line;
  Engine eng;
  eng.edge_pass = (argc == 2 && string(argv[1]) == "--edge");
  int roots = 0, fails = 0;

  while (getline(cin, line)) {
    if (!line.size())
      continue;
    ++roots;
    istringstream st(line);
    State g;
    for (int i : {0, 0, 1, 1})
      g.add(i);
    int a, b;
    st >> a >> b;
    input[2] = a / 3;
    input[3] = b / 3;
    forbidden[2] = a - 2 * input[2];
    forbidden[3] = b - 2 * input[3];
    string t;
    st >> t;
    for (int i = 0; i < t.size(); i += 2)
      g.edge(t[i] - 48, t[i + 1] - 48);
    while (st >> t) {
      V v;
      for (int i = 1; i < t.size(); i++)
        v.push_back(t[i] - 48);
      g.z.push_back({v, t[0] - 48});
    }

    eng.proven.clear();
    if (!eng.check(g)) {
      cout << "FAIL " << line << " = " << eng.cause << endl;
      ++fails;
    }
  }
  cout << "roots " << roots << " fails " << fails << " calls " << eng.ctr
       << " plans " << eng.words << " settled " << eng.settled << " depth "
       << eng.peak << " maxn " << eng.maxn << " cache_hits " << eng.hits
       << " peels " << eng.peels << endl;
  if (eng.edge_pass)
    cout << "exception matches " << eng.exceptions << endl;
  return fails || !roots ? 1 : 0;
}
