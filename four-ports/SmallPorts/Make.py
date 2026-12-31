# SPDX-License-Identifier: MIT
"""Optional certificate construction. Only this file requires python-sat."""
from itertools import combinations
from pathlib import Path
from pysat.solvers import Solver
from Families import families, incidence


def find(n, E, B):
    base = [0] * n
    links = [[] for _ in range(n)]
    for i,(u,v) in enumerate(E,1):
        links[u].append(i)
        links[v].append(i)
    for u, bit, h in B:
        base[u] += bit
    with Solver(name="g4") as S:
        def forbid(variables, ones):
            S.add_clause([-i if i in ones else i for i in variables])
        for v, _, h in B:
            if h >= base[v]:
                for A in combinations(links[v], h-base[v]):
                    forbid(links[v], A)
        for i,(u,v) in enumerate(E,1):
            a = [j for j in links[u] if j != i]
            b = [j for j in links[v] if j != i]
            for x in range(len(a)+1):
                y = base[u]+x-base[v]
                if y >= 0:
                    for A in combinations(a, x):
                        for C in combinations(b, y):
                            forbid(a+b, A+C)
        assert S.solve()
        ones = {v for v in S.get_model() if v > 0}
        return "".join("1" if i in ones else "0" for i in range(1, len(E)+1))


def main():
    results = []
    for case in families():
        word = find(*incidence(*case))
        results.append(word)
    out = Path(__file__).with_name("Weights.txt")
    out.write_bytes(("\n".join(results)+"\n").encode("ascii"))
    print(len(results), "local weightings")


if __name__=="__main__":
    main()

