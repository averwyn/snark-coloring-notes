"""The extension from a matching to paths and cycles of direct edges."""
from matching14.verify import (P,Q,C,Q0,Q1,read,need,out,masks,bare,
                               image,mul,minimal,product,pairs)
from check import here,bits,sub,read as table
R=read()
M=R|{0:C}

def isolated():
    for t in pairs(masks,3):
        b=sum(a in bare for a in t)
        if b<=1 or (b==2 and P in t):
            need(out(*t[:2])&t[2])
    D=C
    for _ in range(2):
        D=tuple(image(out(r,P),C)for r in D)
    need(D[0]==4194302 and D[21]==2097151)
    need(sub(Q,D[0]) and sub(Q,D[21]))
    print('Isolates and both directions of a three-edge path checked.')
    for fn,n in [('seed/seed218.txt',218),('profiles.txt',131)]:
        T,nt=table(here/fn,n)
        full=[i for i,m in T.items()if all(sub(P,m[j])for j in bits(P))]
        half=[i for i,m in T.items()if all(sub(Q,m[j])for j in bits(P))]
        if n==218:need(len(set(full)&nt)==40 and 97 in set(full)&nt)
        print(fn,'P x P',len(full),'P x Q',len(half))

def forced_twins():
    for d in bare:need(out(Q0,Q1)&d)
    count=0
    for d,u,v,w,m in product(bare,masks[:6],masks[:6],masks[:6],R.values()):
        need(out(w,image(out(u,v),m)) & image(out(d,d),C))
        count+=1
    need(count==7776)
    print('Forced twin tests passed on',count,'weak offers and relations.')

def paths():
    bad={(2096897,2156542),(2096897,Q0),(4193793,Q0),(2156542,Q1),(2148351,Q1)}
    end={(a,b):(out(a,b),(a not in bare and b not in bare)or P in (a,b))
         for a,b in pairs(masks,2)if a not in bare or b not in bare}
    need(bad<=set(end))
    # The last coordinate is the specific first endpoint before any step.
    # It is None in every state reached after at least one step.
    first=[(x,g,p)for p,(x,g) in end.items()if p not in bad]
    queue=first.copy()
    seen=set(queue)
    failures=set()
    for x,g,start in queue:
        for i,m in M.items():
            if i==0 and not g:continue
            y=image(x,m)
            for last,(z,k) in end.items():
                if i==0 and not k:continue
                if not y&z:failures.add((start,i,last))
            for d in masks:
                if not i and d in bare:continue
                state=(out(y,d),bool(i and d not in bare)or d==P,None)
                if state not in seen:
                    seen.add(state)
                    queue.append(state)
    need(failures=={((P,d),0,(P,d))for d in bare})
    print('Path states',len(seen),'including',len(first),'tagged starts. Only two short failures.')

def closes(m):
    return any(v>>i&1 for i,v in enumerate(m))

def circles():
    steps={(a,b):[]for a,b in product(range(2),repeat=2)}
    for k,m in M.items():
        for d in masks:
            for prev in (0,1):
                if prev+(k==0)+(d in bare)>1 and d!=P:continue
                steps[prev,int(k==0)].append(tuple(image(out(1<<i,d),m)for i in range(22)))
    steps={k:minimal(z)for k,z in steps.items()}
    front=steps
    for i in range(16):
        print('Path and cycle extension, length',i+1,[len(x)for x in front.values()])
        if i==2: # Rotate a triangle so that it ends in a replacement.
            need(all(closes(m)for m in front[0,0]))
        if i>=3:
            for x in (0,1):need(all(closes(m)for m in front[x,x]))
        nxt={(a,b):minimal((front[a,b]if i>=3 else [])+
             [mul(x,y)for z in (0,1)for x in front[a,z]for y in steps[z,b]])for a,b in front}
        if i>=3 and all(set(nxt[k])==set(front[k])for k in front):return
        front=nxt
    raise ValueError('Cycle closure did not stabilize')

if __name__=='__main__':
    isolated()
    forced_twins()
    paths()
    circles()
    print('Direct paths and cycles passed.')
