// SPDX-License-Identifier: MIT
#include "local.hpp"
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
  using Row = array<unsigned char, 22>;
  Row adj[80] = {}, sig[80] = {};
  int typ[80], d[80] = {}, col[80], ord[80], idx[80];
  auto add = [&](int i, int j) {
    assert(d[i] < 20 && d[j] < 20);
    adj[i][d[i]++] = j;
    adj[j][d[j]++] = i;
  };
  for (int i = 0; i < n; i++)
    typ[i] = g.p[i];
  for (auto [i, j] : g.e)
    add(i, j);
  for (int j = n; j < n + g.z.size(); j++) {
    typ[j] = 2 + g.z[j - n].bit;
    for (int i : g.z[j - n].v)
      add(i, j);
  }
  for (int j = 0; j < g.flex.size(); j++) {
    int id = n + g.z.size() + j;
    typ[id] = 4;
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
struct Engine {
  unordered_set<string> proven;
  long long hits = 0;
  long long ctr = 0, settled = 0, words = 0;
  int maxn = 0, peak = 0;
  long long triple = 0, exposed = 0, adjacent = 0, arm = 0;
  string cause;

  long long taits = 0;
  bool check(State g, int depth = 0) {
    peak = max(peak, depth);
    assert(depth < 80 && g.cnt() <= 62 && g.z.size() <= 18);
    ++ctr;
    maxn = max(maxn, g.cnt());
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
    Solver s(g);
    if (!s.search()) {
      State T = g;
      T.e.insert(T.e.end(), T.flex.begin(), T.flex.end());
      T.flex.clear();
      if (all_of(T.z.begin(), T.z.end(),
                 [](auto &q) { return q.v.size() <= (D == 10 ? 6 : 8); }) &&
          Tait(T).check()) {
        taits++;
        return true;
      }

      if (D == 8 && !depth && g.cnt() == 8 && g.flex.empty()) {
        bool good = true;
        int id = -1;
        for (int j = 0; j < g.z.size(); j++) {
          int k = 0;
          for (int v : g.z[j].v)
            k += g.p[v] ? 1 : -1;
          int t = g.z[j].v.size();
          if (k || !(t == 4 || t == 6 || t == 8))
            good = false;
          if (t == 8) {
            if (id != -1)
              good = false;
            id = j;
          }
        }
        if (good) {
          if (id < 0)
            return true;
          return hall(g, id, depth);
        }
      }

      cause = g.name();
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
            int i = b.v[pos], a = b.v[(pos + 1) % 3], d = b.v[(pos + 2) % 3];
            State F = init;
            int w = F.add(1 - g.p[i]);
            F.edge(a, w);
            F.edge(d, w);
            F.flex.emplace_back(i, w);
            ++arm;
            if (!check(F, depth + 1))
              return false;
          }
        continue;
      }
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
                     (s.relax && t == 4) ? nullptr : &s.selected, j, 1u << a))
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
          if (!split(F, r, V{y, z}, b.bit ^ F.p[y] ^ F.p[z], depth, &s.selected,
                     j, pin))
            return false;
        }
      if (pc(pin) == 3) {
        ++triple;
        State F = init;
        V r, A;
        int side = 1 - g.p[b.v[countr_zero((unsigned)pin)]];
        for (int k = 0; k < t; k++) {
          if (pin >> k & 1) {
            int x = b.v[k];
            assert(side != F.p[x]);
            int y = F.add(side);
            A.push_back(y);
            F.edge(x, y);
          } else
            r.push_back(b.v[k]);
        }
        if (!split(F, r, A, b.bit ^ side, depth, &s.selected, j, pin))
          return false;
        int value = 0;
        for (int k = 0; k < t; k++)
          if (pin >> k & 1)
            value ^= s.selected.forced[j][k];
        if (value == (1 ^ side ^ ((s.selected.orient >> j) & 1)))
          continue;
        ++exposed;
        int y = F.add(1 - side);
        for (int i : A)
          F.edge(i, y);
        r.insert(r.end(), A.begin(), A.end());
        F.z.push_back({r, b.bit ^ 1});
        if (!check(F, depth + 1))
          return false;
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

  // Balanced pieces with at most 8 exits. If all have internal perfect
  // matchings, their union with the uncut matching is a Tait color.
  // Otherwise Hall forces a bridge of the unique eight-position word.
  bool hall(const State &g, int j, int depth) {
    State base = g;
    auto W = g.z[j];
    base.z.erase(base.z.begin() + j);
    int a = base.add(0), b = base.add(1);
    base.edge(a, b);
    V U, VV;
    for (int x : W.v)
      (g.p[x] == 0 ? U : VV).push_back(x);
    assert(U.size() == 4 && VV.size() == 4);
    auto parts = [](V w, int v) {
      vector<vector<V>> out;
      V t = w;
      t.push_back(v);
      t.push_back(v);
      out.push_back({t});
      for (int k = 1; k <= 3; k++) {
        V L{v, w[0], w[k]}, R{v};
        for (int i = 1; i < 4; i++)
          if (i != k)
            R.push_back(w[i]);
        out.push_back({L, R});
      }
      return out;
    };
    for (auto A : parts(U, a))
      for (auto Y : parts(VV, b)) {
        auto X = A;
        auto c = base;
        X.insert(X.end(), Y.begin(), Y.end());
        for (auto t : X)
          c.z.push_back({t, 0});
        for (int r = 0; r < (1 << (X.size() - 1)); r++) {
          int val = W.bit ^ 1;
          for (int k = 0; k < X.size() - 1; k++)
            val ^= (c.z[base.z.size() + k].bit = r >> k & 1);
          c.z.back().bit = val;
          if (!check(c, depth + 1))
            return false;
        }
      }
    return true;
  }

  bool split(const State &F, V r, V pins, int sig, int depth,
             Plan const *sol = nullptr, int j = 0, unsigned cut = 0) {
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
      if (q < 1 || q * 2 > l || d % 3)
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
  if (argc < 2) {
    cerr << "usage: cover layouts.txt [threads] [first] [end]\n";
    return 2;
  }
  initrules();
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
  assert(lines.size() == (D == 10 ? 15398 : D == 8 ? 833 : 227));
  int jobs = argc > 2 ? stoi(argv[2]) : 4;
  int first = argc > 3 ? stoi(argv[3]) : 0,
      last = argc > 4 ? stoi(argv[4]) : int(lines.size());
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
    if (i % 1000 == 0) {
#pragma omp critical
      cerr << "starting " << i << " elapsed "
           << chrono::duration<double>(chrono::steady_clock::now() - start)
                  .count()
           << endl;
    }
    auto G = parse(lines[i]);
    int free = 0;
    for (auto &w : G.z)
      free += w.v.size() > 2 && !literal(G, w);
    for (int m = 0; m < (1 << free); m++) {
      roots++;
      int l = 0;
      for (auto &w : G.z)
        w.bit = literal(G, w)     ? 1 - G.p[w.v.front()]
                : w.v.size() == 2 ? 0
                                  : ((m >> l++) & 1);
      assert(l == free);
      if (D == 10 && lines[i] == "- 024 135 6789 0123456789" && m == 1) {
        assert(G.z.size() == 4 && G.z[0].bit == 1 && G.z[1].bit == 1 &&
               G.z[2].bit == 1 && G.z[3].bit == 0);
        ++except;
        continue;
      }
      Engine e;
      if (!e.check(G)) {
        bad++;
#pragma omp critical
        cout << "UNRESOLVED " << i << " mask " << m << " " << lines[i] << " | "
             << e.ctr << " " << e.cause << endl;
      }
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
  if (first == 0 && last == lines.size()) {
    assert(roots == (D == 10 ? 189770 : D == 8 ? 6170 : 1360));
    assert(except == (D == 10 ? 1 : 0));
  }
  return bad ? 1 : 0;
}
