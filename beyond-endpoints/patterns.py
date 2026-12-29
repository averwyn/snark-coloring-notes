# SPDX-License-Identifier: MIT
"""Exhaustive independent check of the four degree-three vertices in LocalSix.md."""
from itertools import combinations, product
def analyze(name,terms,p=6,extra=()):
 n = max(max(e) for e in list(terms)+list(extra))+1
 edges = [(u,n+i) for i,(u,v) in enumerate(terms)]+[(v,n+i) for i,(u,v) in enumerate(terms)]+list(extra)
 full = n+len(terms)
 opts={0:['S','a','C'],1:['B','A','D']}
 answers=set()
 for data in product(range(2),repeat=len(edges)):
  sums=[0]*full
  for bit,(u,v) in zip(data,edges):
   sums[u]+=bit
   sums[v]+=bit
  if any(sums[u]==sums[v] for u,v in edges if max(u,v)<n):continue
  candidates=[]
  for i,(u,v) in enumerate(terms):
   vals=[b for b in (0,1) if sums[n+i]+b not in (sums[u],sums[v])]
   if not vals:break
   candidates.append([a for b in vals for j,a in enumerate(opts[b]) if j!=sums[n+i]])
  else:
   answers.update(''.join(word) for word in product(*candidates))
 required={''.join(a) for a in product("SACD",repeat=p)
           if (a.count("S")+a.count("C"))%2==0
           and not (name=="K4alt" and a[4]==a[5]=="D")}
 missing=required-answers
 print(name, "required", len(required), "missing", len(missing))
 if missing:raise AssertionError(sorted(missing)[:5])
 if name=="K4alt":
  unrestricted={''.join(a) for a in product("SACD",repeat=p)
                if (a.count("S")+a.count("C"))%2==0}
  bad=unrestricted-answers
  assert len(unrestricted)==2048 and len(bad)==48 and "ACACDD" in bad
  assert all(row.endswith("DD") for row in bad)
  print("Without the forbidden pair:",len(unrestricted),"tested,",len(bad),"unfillable, including ACACDD")
 return answers
if __name__=='__main__':
 analyze('K4',list(combinations(range(4),2)))
 analyze('K4alt',[(0,1),(0,1),(2,3),(2,3),(0,2),(1,3)])
