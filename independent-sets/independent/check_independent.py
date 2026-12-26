"""Cross-check the fixed-set algorithm with exhaustive edge assignments and ranks."""
from independent import solve, pieces, extend, project, independent, require
from itertools import combinations
from collections import Counter
from random import Random
from certificate import graph, g6, all_sets


def make(n, edges):
    adj = [set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    require(all(len(nbrs)==3 for nbrs in adj))
    return adj


def ring(n, shift):
    return make(2*n, [(i,(i+1)%n) for i in range(n)] +
                [(n+i,n+(i+shift)%n) for i in range(n)] +
                [(i,n+i) for i in range(n)])


def rank_oracle(fam, cap):
    best = -1
    common = set(range(len(fam)))
    for subset in range(1 << len(fam)):
        keep = [i for i in range(len(fam)) if subset>>i&1]
        rows = [(v,0) for i in keep for v in fam[i]]
        score = sum(cap[i] for i in keep) - len(extend({},rows))
        if score > best:
            common=set(keep)
            best=score
        elif score == best:
            common.intersection_update(keep)
    return best,sorted(common)


def brute(adj):
    n = len(adj)
    edges = [(i,j) for i in range(n) for j in adj[i] if i<j]
    masks = [sum(1<<k for k,e in enumerate(edges) if i in e) for i in range(n)]
    result=set()
    # Color reversal preserves exactly the same saturated set.
    for b in range(1 << (len(edges)-1)):
        d=[(b&m).bit_count() for m in masks]
        if all(d[u]!=d[v] for u,v in edges):
            result.add(frozenset(i for i,v in enumerate(d) if v in (0,3)))
    return result


def test(name, adj, counter):
    n=len(adj)
    actual=brute(adj)
    satisfied=set()
    count=0
    for S in all_sets(adj,set(range(n))):
        bits, info=solve(adj,S)
        if bits is not None:
            satisfied.add(frozenset(S))
        count+=1
        if 'reason' in info:
            counter[info['reason']]+=1
            continue
        key=('full' if info['deficit']==0 else 'core')
        counter[key+' '+('yes' if bits else 'no')]+=1
        cc=pieces(adj,set(S))
        m=extend({},(r for t in cc for r in t.mandatory()))
        fam=[[project(m,t.affine(row,0)[0]) for row in t.basis()] for t in cc
             if not t.cycle and len(t.links)!=4]
        cap=[len(f)-1 for f in fam]
        d, core=rank_oracle(fam,cap)
        require(info['deficit']==d and info['core']==len(core))
    require(actual==satisfied)
    print(name, 'independent sets', count, 'feasible', len(actual))


if __name__ == '__main__':
    rng=Random(612043)
    for rep in range(1200):
        n=rng.randrange(1,9)
        fam=[[rng.randrange(1<<rng.randrange(1,10)) for j in range(rng.randrange(1,6))]
             for i in range(n)]
        cap=[rng.randrange(1,len(F)+1) for F in fam]
        ans,core=independent(fam,cap)
        score,minimum=rank_oracle(fam,cap)
        require(core==minimum and len(ans)+score==sum(cap))
        require(len(extend({},((fam[i][j],0) for i,j in ans)))==len(ans))
        require(all(c<=cap[i] for i,c in Counter(i for i,j in ans).items()))
    print('Rank oracle and 1200 seeded linear instances agree.')
    stats=Counter()
    test('K4',make(4,combinations(range(4),2)),stats)
    test('K3,3',make(6,((i,j) for i in range(3) for j in range(3,6))),stats)
    for n in range(3,7):
        test('prism '+str(n),ring(n,1),stats)
    test('Petersen',ring(5,2),stats)
    test('G(6,2)',ring(6,2),stats)
    test('Mobius 12',make(12,[(i,(i+1)%12) for i in range(12)]+
         [(i,i+6) for i in range(6)]), stats)
    print('Fixed-set outcomes',dict(stats))
    A=graph(g6)
    W={5,7,8,12,13,15,16,18,19,24}
    answer, info=solve(A,W)
    require(answer is not None)
    print('Order 26, successful set', sorted(W), info)
    print('Lexicographic bits', ''.join(str(answer[e]) for e in sorted(answer)))
    print('All checks passed.')
