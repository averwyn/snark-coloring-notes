# SPDX-License-Identifier: MIT
"""Reconcile every layout, summary and handoff. This is not a derivation replay."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import islice
import json
import lzma
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
HOME=Path(__file__).resolve().parent
INPUT={
    "pure":(12,85470,1542475,"c70fc322e143d415e3c8f29bf82620b4158e7ba308d3b8b11bbdc3f48919d21f"),
    "bal":(6,939398,17951292,"786849b0c3e5d088869c599e9cddff31c11e6b622ca65ce4b97994e17021d6c0"),
}
LIMITS={"first":(20000,780000,9000000,70000000),"second":(20000,780000,70000000)}
WIDTH=5000
DIGITS="0123456789ab"
INDEX={c:i for i,c in enumerate(DIGITS)}
PARTNERS=tuple(DIGITS[i:i+2] for i in range(0,12,2))
ROW=re.compile(r"UNRESOLVED ([0-9]+) mask ([0-9]+) ([-0-9ab ]+) \| ([0-9]+) ([a-zA-Z-]+)")
HEAD=re.compile(r"index 6 layouts ([0-9]+) roots ([0-9]+) paired-star cases 0 failures ([0-9]+)")
DEPTH=re.compile(r"max explicit ([0-9]+) max depth ([0-9]+)")
COUNTS=re.compile(r"calls ([0-9]+) plans ([0-9]+)(?: terminal plans [0-9]+)? cache hits ([0-9]+) Tait ([0-9]+)")

def chunks(which):
    for start in range(0,INPUT[which][1],WIDTH):
        stop=min(start+WIDTH,INPUT[which][1])
        yield f"{which}-{start:06d}-{stop:06d}",start,stop

def options(layout,side):
    r,*words=layout.split(" ")
    assert words
    terminals="" if r=="-" else r
    assert len(terminals)%2==0 and len(set(terminals))==len(terminals)
    assert all(INDEX[x]<side<=INDEX[y] for x,y in zip(terminals[::2],terminals[1::2]))
    assert "".join(sorted(terminals+"".join(words)))=="00112233445566778899aabb"
    free=0
    for w in words:
        l=len(w)
        assert l>=2
        assert (2*sum(INDEX[c]<side for c in w)-l)%3==0
        if l==2:
            a,b=sorted(map(INDEX.__getitem__,w))
            match=set(zip(map(INDEX.__getitem__,terminals[::2]),map(INDEX.__getitem__,terminals[1::2])))
            assert any(e in match for e in ((a,b),(a^1,b),(a,b^1)))
        if l==3:assert len(set(w))==3
        if l>=4 or (l==3 and any(a in w and b in w for a,b in PARTNERS)):
            free+=1
    return 1<<free

def identify(row,base,lines,sizes):
    m=ROW.fullmatch(row)
    assert m,row
    i,k,layout,calls,cause=m.groups()
    j=int(i)-base
    assert 0<=j<len(lines) and layout==lines[j] and 0<=int(k)<sizes[j],row
    return int(i),int(k),layout

def stats(rows,expected_lines,expected_roots):
    assert len(rows)>=4
    a=HEAD.fullmatch(rows[-4])
    b=DEPTH.fullmatch(rows[-1])
    assert a and b,rows[-4:]
    layouts,roots,left=map(int,a.groups())
    assert layouts==expected_lines and roots==expected_roots and left==len(rows)-4<=roots
    largest,height=map(int,b.groups())
    if roots:
        c=COUNTS.fullmatch(rows[-3]);assert c
        calls,plans,hits,tait=map(int,c.groups())
        assert plans<=calls and hits<=plans and largest<=62 and height<72
    else:
        assert rows[-3:-1]==["calls 0","no refinements"]
        calls=plans=hits=tait=0
    return Counter(roots=roots,remaining=left,calls=calls,plans=plans,hits=hits,tait=tait),largest,height

def consume(block,original,start,lines,sizes,limit):
    assert set(block)=={"input","report"}
    if original is None:
        assert block["input"] is None
        total_lines=len(lines)
        total_roots=sum(sizes)
    else:
        actual=block["input"]
        assert isinstance(actual,list)
        assert len(set(actual))==len(actual) and set(actual)==set(original)
        total_lines=total_roots=len(actual)
    out=block["report"]
    report,mx,dep=stats(out,total_lines,total_roots)
    keys=set()
    for line in out[:-4]:
        k=identify(line,start,lines,sizes)
        assert k not in keys
        keys.add(k)
        if original is not None:assert line.split(" | ")[0] in {r.split(" | ")[0] for r in original}
        m=ROW.fullmatch(line)
        if m[5]=="budget":assert int(m[4])==limit+1
        else:assert int(m[4])<=limit
    return out[:-4],report,mx,dep

def load_records(path):
    result={}
    for line in path.read_text(encoding="ascii").splitlines():
        entry=json.loads(line)
        assert sorted(entry)==["chunk","stages"]
        name=entry["chunk"]
        assert name not in result
        result[name]=entry["stages"]
    return result

def audit(directory,engines=("first","second")):
    records={e:load_records(directory/(e+".jsonl")) for e in engines}
    aggregate=Counter()
    for name,(side,n,expected,digest) in INPUT.items():
        data=lzma.decompress((directory/(name+".txt.xz")).read_bytes())
        assert sha256(data).hexdigest()==digest
        source=iter(data.decode("ascii").splitlines())
        allroots=0
        totals={e:[Counter() for _ in LIMITS[e]] for e in records}
        bounds={e:[0,0] for e in records}
        for chunk,start,stop in chunks(name):
            lines=list(islice(source,stop-start))
            assert len(lines)==stop-start
            sizes=[options(row,side) for row in lines]
            allroots+=sum(sizes)
            for engine in records:
                stages=records[engine].pop(chunk)
                assert len(stages)==len(LIMITS[engine])
                previous=None
                for index,(block,limit) in enumerate(zip(stages,LIMITS[engine])):
                    previous,c,mx,dep=consume(block,previous,start,lines,sizes,limit)
                    totals[engine][index]+=c
                    bounds[engine][0]=max(bounds[engine][0],mx)
                    bounds[engine][1]=max(bounds[engine][1],dep)
                assert not previous,(chunk,engine,previous[:1])
        assert allroots==expected and next(source,None) is None
        print(name,n,"layouts",allroots,"roots")
        for e in records:
            for i,row in enumerate(totals[e],1):
                print(" ",e,"stage",i,*(f"{col}={row[col]}" for col in ("roots","remaining","calls","plans","hits","tait")))
                aggregate[e]+=row["calls"]
            print(" ",e,"max explicit",bounds[e][0],"max depth",bounds[e][1])
    for e in records:
        assert not records[e]
        print(e,"total calls",aggregate[e],"pending 0")
    print("PASS: recorded coverage and transfers only. For derivations use Reproduce.py --full with the corresponding engine.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--records",type=Path,default=HOME/"Recorded")
    p.add_argument("--engine",choices=("first","second","both"),default="first")
    a=p.parse_args()
    audit(a.records,("first","second") if a.engine=="both" else (a.engine,))

