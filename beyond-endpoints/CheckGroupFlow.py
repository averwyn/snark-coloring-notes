# SPDX-License-Identifier: MIT
"""Maximum-flow test for EqualCoordinates.md, with exhaustive small cut checks.

A label is (active1, active2, pin1, pin2) in zero-based row numbers.
The argument groups partitions the nonbarred label indices. The others
form the ordinary-only set B. The test does not check geometric safety.
"""
from collections import Counter, deque
from itertools import product
from random import Random


def flow_deficit(rows, capacities):
    """The first row of the input array counts B, even when B is empty.
    Later rows count groups with offer rank >= 2. Columns are components.
    Return the least unfilled demand and an integral designation table.
    """
    k = len(capacities)
    n = len(rows)
    start, sink = n+k, n+k+1
    net = [dict() for _ in range(n+k+2)]

    def put(u,v,a):
        assert isinstance(a,int) and a >= 0
        net[u][v] = a
        net[v][u] = 0

    demand = 0
    for j,row in enumerate(rows):
        assert len(row) == k
        need = sum(row) - (2 if j else 0)
        put(start,j,need)
        demand += need
        for i,c in enumerate(row):
            if c:
                put(j,n+i,c)
    for i,c in enumerate(capacities):
        put(n+i,sink,c)
    value = 0
    while True:
        pred = {start: None}
        todo = deque([start])
        while todo and sink not in pred:
            a = todo.popleft()
            for b,r in net[a].items():
                if r and b not in pred:
                    pred[b] = a
                    todo.append(b)
        if sink not in pred:
            break
        b = sink
        add = demand
        while b != start:
            a = pred[b]
            add = min(add,net[a][b])
            b = a
        value += add
        assert 0 < add and value <= demand
        b = sink
        while b != start:
            a = pred[b]
            net[a][b] -= add
            net[b][a] += add
            b = a
    used = [[net[n+i].get(j,0) for i in range(k)] for j in range(n)]
    assert all(sum(row[i] for row in used) <= c for i,c in enumerate(capacities))
    assert all(0 <= x <= y for u,r in zip(used,rows) for x,y in zip(u,r))
    left = sum(max(0,sum(r)-sum(u)-(2 if j else 0))
               for j,(u,r) in enumerate(zip(used,rows)))
    assert left == demand - value
    return left, used


def arrays(k,labels,groups):
    seen = set()
    counts = Counter(i for label in labels for i in label)
    assert all(len(e) == 4 for e in labels) and set(counts) == set(range(k))
    assert min(counts.values()) >= 2
    caps = [q - 2*(q//4)-2 for q in (counts[i] for i in range(k))]

    def mult(group):
        count = Counter(i for j in group for i in labels[j])
        return [count[i] for i in range(k)]

    high = []
    for group in groups:
        assert group
        offers = set()
        for j in group:
            assert 0 <= j < len(labels) and j not in seen
            seen.add(j)
            a,b,c,d = [1 << x for x in labels[j]]
            offers.update((a,b,a^b^c^d))
        # Over F2 two distinct nonzero vectors are independent.
        if len(offers - {0}) >= 2:
            high.append(mult(group))
    return [mult(set(range(len(labels))) - seen)] + high,caps


def sufficient(k,labels,groups):
    return flow_deficit(*arrays(k,labels,groups))[0] <= 1


def direct(rows,caps):
    best = 0
    for flags in product((0,1), repeat=len(rows)-1):
        val = -2*sum(flags)
        for i,c in enumerate(caps):
            m = rows[0][i] + sum(r[i] for r,b in zip(rows[1:],flags) if b)
            val += max(0,m-c)
        best = max(best,val)
    return best


def exercise():
    rng = Random(2026)
    checked = Counter()
    for k in range(1,9):
        for j in range(125):
            size = rng.randint((k+1)//2, k+3)
            # Use both mixed counts and many pure six-contact instances.
            if k % 2 == 0 and j % 3 == 0:
                size = 3*k//2
                positions = list(range(k))*6
            else:
                positions = list(range(k))*2 + [rng.randrange(k) for _ in range(4*size-2*k)]
            rng.shuffle(positions)
            labels = [positions[x:x+4] for x in range(0,4*size,4)]
            groups = []
            for x in range(size):
                branch = rng.randrange(8)
                if not branch:
                    continue
                if groups and branch in (1,2):
                    rng.choice(groups).append(x)
                else:
                    groups.append([x])
            rows,caps = arrays(k, labels, groups)
            left, assignment = flow_deficit(rows,caps)
            assert left == direct(rows,caps)
            assert sufficient(k, labels, groups) == (left<=1)
            checked[min(left,2)] += 1
    # An asymmetric boundary case has exact deficit one.
    case = [(0,1,0,1), (1,2,2,2), (2,2,2,2)]
    groups = [[0],[1],[2]]
    rows,caps = arrays(3,case,groups)
    assert flow_deficit(rows,caps)[0] == direct(rows,caps) == 1
    assert sufficient(3,case,groups)
    checked[1] += 1
    assert len(checked) == 3
    print("Flow vs all deletion families:",sum(checked.values()),"tables")
    print("Deficits 0 / 1 / at least 2:",*(checked[i] for i in range(3)))


if __name__ == "__main__":
    exercise()
