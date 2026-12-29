"""Small even-tail enumeration from words. Run with Python 3.10+."""
from functools import lru_cache
from itertools import product
from EvenChecks import W, compatible, mark, T


def graphs(n, na):
    nb = n-na
    # The first two A rows are p and u. Lexicographically decreasing rows
    # thereafter and lexicographically decreasing B columns retain at least
    # one presentation under permutations fixing p and u. Indeed choose the
    # lexicographically largest flattened matrix in each orbit.
    possible = [[k for k in range((1 << nb)-1, 0, -1)
                 if k.bit_count() in (size, size+1)] for size in (1,2)]
    graph = [[] for _ in range(n)]
    columns = [1 << i for i in reversed(range(nb))]

    def add(i, prev):
        if i == na:
            if valid(graph):
                yield graph
            return
        for row in possible[int(i >= 2)]:
            if i > 2 and row > prev:
                continue
            nodes = [j for j, bit in enumerate(columns, na) if row & bit]
            if any(len(graph[j]) == 3 or
                   (j > na and graph[j-1] == graph[j] and j-1 not in nodes)
                   for j in nodes):
                continue
            if any(len(graph[j]) + (j in nodes) + na-i-1 < 2 for j in range(na, n)):
                continue
            graph[i] = nodes
            for j in nodes:
                graph[j].append(i)
            yield from add(i+1, row)
            for j in nodes:
                graph[j].pop()
    yield from add(0, 0)


def valid(g):
    def reach(starts, blocked):
        seen = set(starts)
        work = list(seen)
        for i in work:
            for j in g[i]:
                if j not in seen and (min(i,j), max(i,j)) != blocked:
                    seen.add(j)
                    work.append(j)
        return len(seen) == len(g)
    return reach([0], None) and all(reach([0,1], (i,j)) for i, row in enumerate(g)
                                    for j in row if i < j)


@lru_cache(None)
def permitted(i, j, word):
    return sum(1 << k for k, w in enumerate(W) if compatible(W[word][i], w[j]))


@lru_cache(None)
def domain(s, tag):
    return sum(1 << k for k, w in enumerate(W)
               if (s != 0 or w[0] not in T)
               and (s != 1 or w[0][1] == 0)
               and (not tag or mark(w[-1], tag)))


def solve(g, ports):
    n = len(g)
    adj = [[(j, i, g[j].index(v)) for i,j in enumerate(row)] for v,row in enumerate(g)]
    initial = [domain(min(v, 2), ports.get(v)) for v in range(n)]
    choices = [-1]*n

    def search(domains, left):
        if not left:
            assert all(compatible(W[choices[v]][i], W[choices[u]][j])
                       for v in range(n) for u,i,j in adj[v])
            assert all(mark(W[choices[v]][-1], tag) for v,tag in ports.items())
            assert W[choices[0]][-1] not in T and W[choices[1]][-1] in T
            return True
        v = min(left, key=lambda u: domains[u].bit_count())
        other = left - {v}
        mask = domains[v]
        while mask:
            bit = mask & -mask
            mask ^= bit
            k = choices[v] = bit.bit_length()-1
            updated = domains.copy()
            for u,i,j in adj[v]:
                if u in other:
                    updated[u] &= permitted(i,j,k)
                    if not updated[u]:
                        break
            else:
                if search(updated, other):
                    return True
        return False
    return search(initial, set(range(n)))


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    total = 0
    for n in range(3,11):
        instances = tests = exceptions = 0
        for na in range(2,n):
            for g in graphs(n,na):
                instances += 1
                marked = [v for v,row in enumerate(g) if len(row)+(v<2) == 2]
                for tags in product("PN", repeat=len(marked)):
                    labels = dict(zip(marked, tags))
                    possible = solve(g, labels)
                    exception = (n == 4 and all(len(row) == 2 for row in g)
                                 and tags == ("P", "P"))
                    assert possible != exception, (g, labels)
                    tests += 1
                    exceptions += int(exception)
        print(n, "vertices,", instances, "presentations,", tests, "marked cases,", exceptions, "exceptions")
        total += tests
    print(total, "marked cases checked.")


if __name__ == "__main__":
    main()
