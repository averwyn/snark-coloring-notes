// SPDX-License-Identifier: MIT
#include <functional>
#include <map>
#include <numeric>
#include <unordered_map>
using Words = vector<V>;
using Shapes = vector<Words>;
struct Tait {
  using Word = unsigned long long;
  static Word bit(int i) { return Word{1} << i; }
  State const &G;
  struct SAT {
    Word adj[64] = {}, domains[3], verts = 0;
    V at[64];
    int n = 0;
    int colors[64] = {};
    int var() {
      assert(n < 64);
      verts |= bit(n);
      return n++;
    }
    bool neq(int a, int b) {
      if (a == b)
        return false;
      adj[a] |= bit(b);
      adj[b] |= bit(a);
      return true;
    }
    bool dfs(Word w) {
      if (!w)
        return true;
      Word any = domains[0] | domains[1] | domains[2];
      if (w & ~any)
        return false;
      Word two = (domains[0] & domains[1]) | (domains[0] & domains[2]) |
                 (domains[1] & domains[2]);
      Word c = w & ~two;
      int i;
      if (c)
        i = countr_zero(c);
      else {
        c = w & ~(domains[0] & domains[1] & domains[2]);
        if (!c)
          c = w;
        int mx = -1;
        for (auto q = c; q; q &= q - 1) {
          int j = countr_zero(q), d = popcount(adj[j] & w);
          if (d > mx)
            i = j, mx = d;
        }
      }
      for (int h = 0; h < 3; h++)
        if (domains[h] & bit(i)) {
          colors[i] = h;
          Word save = domains[h];
          domains[h] &= ~adj[i];
          if (dfs(w ^ bit(i)))
            return true;
          domains[h] = save;
        }
      return false;
    }
    bool solve(int n0) {
      for (int i = 0; i < n0; i++) {
        auto &w = at[i];
        assert(w.size() == 3);
        for (int j = 0; j < 3; j++)
          if (!neq(w[j], w[(j + 1) % 3]))
            return false;
      }
      for (auto &a : domains)
        a = verts;
      for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
          if (i != j)
            domains[i] &= ~bit(at[0][j]);
      if (!dfs(verts))
        return false;
      for (int v = 0; v < n; v++)
        for (int u = 0; u < n; u++)
          if (adj[v] & bit(u))
            assert(colors[u] != colors[v]);
      for (int i = 0; i < n0; i++) {
        int t = 0;
        for (int x : at[i])
          t |= 1 << colors[x];
        assert(t == 7);
      }
      return true;
    }
  };
  Tait(State const &g) : G(g) {}
  vector<Shapes> Z;
  map<vector<V>, bool> cache;
  bool extends(Words const &W) {
    if (auto f = cache.find(W); f != cache.end())
      return f->second;
    SAT s;
    for (auto [a, b] : G.e) {
      int v = s.var();
      s.at[a].push_back(v);
      s.at[b].push_back(v);
    }
    for (int j = 0; j < W.size(); j++) {
      auto &w = W[j];
      int q = *max_element(w.begin(), w.end()) + 1;
      int a = s.n;
      for (int i = 0; i < q; i++)
        s.var();
      for (int i = 0; i < q; i++)
        for (int h = 0; h < i; h++)
          s.neq(a + i, a + h);
      for (int i = 0; i < w.size(); i++)
        s.at[G.z[j].v[i]].push_back(a + w[i]);
    }
    return cache[W] = s.solve(G.cnt());
  }

  // A shape is the full set of patterns from one chosen closure
  // with a single specified inequality. The caller checks all patterns.
  Shapes patterns(const Block &b) {
    Shapes X;
    int t = b.v.size();
    V A, B;
    for (int i = 0; i < t; i++)
      (G.p[b.v[i]] ? A : B).push_back(i);
    if (A.size() < B.size())
      swap(A, B);
    int a = A.size(), b0 = B.size();
    assert((a - b0) % 3 == 0);
    assert(t >= 3 && t <= 8);
    do {
      bool ok = true;
      for (int j = b0; j < a; j++)
        if ((j - b0) % 3 == 0) {
          if (j > b0 && A[j] < A[j - 3])
            ok = false;
          if (A[j] > A[j + 1] || A[j + 1] > A[j + 2])
            ok = false;
        }
      if (!ok)
        continue;
      Words p;
      V w(t);
      auto f = [&](auto &&f, int i, int top) -> void {
        if (i == a) {
          int map[3] = {-1, -1, -1}, next = 0;
          V r;
          for (int c : w) {
            if (map[c] < 0)
              map[c] = next++;
            r.push_back(map[c]);
          }
          p.push_back(r);
          return;
        }
        for (int c = 0; c <= top && c < 3; c++) {
          if (i < b0)
            w[B[i]] = c;
          else {
            bool bad = false;
            for (int h = i - (i - b0) % 3; h < i; h++)
              if (w[A[h]] == c)
                bad = true;
            if (bad)
              continue;
          }
          w[A[i]] = c;
          f(f, i + 1, max(top, c + 1));
        }
      };
      f(f, 0, 0);

      if (a == 1)
        X.push_back(p);
      else {
        for (int i = 0; i < a; i++)
          for (int j = 0; j < i; j++) {
            Words r;
            for (auto &w : p)
              if (w[A[i]] != w[A[j]])
                r.push_back(w);
            assert(!r.empty());
            for (auto &w : r) {
              for (int v = 0; v < b0; v++)
                assert(w[A[v]] == w[B[v]]);
              for (int v = b0; v < a; v += 3)
                assert(((1 << w[A[v]]) | (1 << w[A[v + 1]]) |
                        (1 << w[A[v + 2]])) == 7);
              assert(w[A[i]] != w[A[j]]);
            }
            if (find(X.begin(), X.end(), r) == X.end())
              X.push_back(r);
          }
      }

    } while (next_permutation(A.begin(), A.end()));
    return X;
  }
  bool check() {
    if (G.z.empty())
      return extends({});
    for (auto &b : G.z)
      if (b.v.size() > 8)
        return false;
    long long prod = 1;
    for (auto &b : G.z) {
      Z.push_back(patterns(b));
      if (Z.back().empty())
        return false;
      prod = min<long long>(5000, prod * Z.back().size());
    }
    int k = Z.size();
    V ids(k, 0);
    Words W;
    auto f = [&](auto &&f, int i) -> bool {
      if (i == k)
        return extends(W);
      for (auto &w : Z[i][ids[i]]) {
        W.push_back(w);
        bool ok = f(f, i + 1);
        W.pop_back();
        if (!ok)
          return false;
      }
      return true;
    };
    for (int x = 0; x < prod && x < 5000; x++) {
      int p = x;
      for (int i = 0; i < k; i++)
        ids[i] = p % Z[i].size(), p /= Z[i].size();
      if (f(f, 0))
        return true;
    }
    return false;
  }
};
