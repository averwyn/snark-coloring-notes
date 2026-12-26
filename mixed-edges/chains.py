"""Independent degree-three vertices. Checks for all lengths, using only check.py."""
from check import N,M,O,W,sub,bits,image,need,pairs,product,transpose
P=3995577
Q=2097150
all_states=(1<<22)-1
sat=(0,21)
need(all(any(w[0]==i for w in W)for i in N))
need(all(O(a,b)&c for a,b,c in pairs([P,Q],3)))
def step(t):return image(O(t,P),M)
arrivals={image(O(a,b),M)for a,b in pairs([P,Q],2)}
for r in arrivals:
    need(r&1 and r>>21 and r&Q)
    need(step(r)==all_states)
    for a,b in pairs([P,Q],2):need(O(a,b)&r)
need(step(all_states)==all_states)
print('Leaf arrivals',sorted(arrivals),'full after one more step.')
T=M
for length in range(2,8):
    T=tuple(step(r) for r in T)
    need(transpose(T)==T)
    need(all(T[i]&Q for i in sat))
    need(any(T[j]&Q for j in bits(Q)))
    if length==3:
        need(T[0]==all_states-1 and T[21]==all_states-(1<<21))
    else:
        need(all(T[i]>>j&1 for i,j in product(sat,repeat=2)))
    if length>=6:need(all(x==all_states for x in T))
    print('Length',length,'pairs',sum(x.bit_count()for x in T))
print('Independent degree-three vertex tests passed.')
