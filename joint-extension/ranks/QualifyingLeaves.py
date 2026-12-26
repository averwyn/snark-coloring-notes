"""Additional tests for QualifyingLeaves.md, using PathRanks.py and check.py."""
from PathRanks import N, O, S, T, Q, E, L, require, image, need, product, compose

positive = sum(1 << i for i in N if S[i][2] >= 1)
small = sum(1 << i for i in N if S[i][2] <= 3)
restricted = [tuple(O(1 << i, require[x] & positive) for i in N) for x in (0,1)]
moves = L + restricted
cap = [u & small for u in E[2:5]]
extra = []
for t in (0,1,2):
    mask = 0
    for i,(b,s,a) in enumerate(S):
        if s not in (1,2) or a==4:
            continue
        if any(t+x in (1,2) and s==3-t-x and x+b+c==s
               for x,c in product((0,1),repeat=2)):
            mask |= 1 << i
    need(not cap[2-t] & ~mask)
    need({S[i][0] for i in N if mask>>i & 1} == {0,1})
    extra.append(mask)
need(extra == [984000,983070,30750])
print("Three masks",extra)

# Either endpoint transition at a terminal is allowed. A terminal gives
# the full mask because all splits in this result use P at both ends.
full = (1 << 22)-1
end = E[:2] + cap + [Q] + [image(full,m) for m in moves] + extra
todo = extra.copy()
seen = set(todo)
for m in todo:
    for j in range(2,7):
        n = image(m,T[j])
        need(all(x & n for x in end))
        for a in moves:
            y = image(n,a)
            if y not in seen:
                seen.add(y)
                todo.append(y)
print("Reachable prefix masks from an extra endpoint",len(seen))

# Two marked positions on one changed leaf.
for t,b,c in product((0,1,2),(0,1),(0,1)):
    feasible = any(t+x in (1,2) and x+b+c == 3-t-x for x in (0,1))
    need(feasible == ((t+b+c)%2 == 1))
need(all(bool(T[2][i]>>j & 1) == (S[i][0]==S[j][0]) for i in N for j in N
         if (Q>>i) & (Q>>j) & 1))
# A binary relation of size at least three survives composition with
# another such relation or a permutation. All have a diagonal entry.
relations = {(3,3),(1,3),(2,3),(3,1),(3,2)}
perms = {(1,2),(2,1)}
need(all(any(r>>i & 1 for i,r in enumerate(a)) for a in relations))
need(all(compose(a,b) in relations and compose(b,a) in relations
         for a in relations for b in relations | perms))
print("All marked-port tests passed.")
