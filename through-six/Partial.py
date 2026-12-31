# SPDX-License-Identifier: MIT
"""Audit the paused second check without counting any unfinished reports."""
from collections import Counter
from hashlib import sha256
import lzma
from itertools import islice
from Audit import HOME,INPUT,LIMITS,load_records,chunks,options,consume

reference = HOME/'Recorded'
full = load_records(reference/'first.jsonl')
part = load_records(reference/'second-partial.jsonl')
sums = [Counter() for _ in range(3)]
all_roots=closed=incomplete=held=0
for group,(side,n,expected,digest) in INPUT.items():
    b=lzma.decompress((reference/(group+'.txt.xz')).read_bytes())
    assert sha256(b).hexdigest()==digest
    seq=iter(b.decode('ascii').splitlines())
    completed=seen=finalized=waiting=0
    for key,start,stop in chunks(group):
        lines=list(islice(seq,stop-start))
        assert len(lines)==stop-start
        main=full.pop(key)
        all_roots+=int(main[0]['report'][-4].split()[5])
        if key not in part:continue
        rows=part.pop(key)
        assert 1<=len(rows)<=3
        sz=[options(x,side) for x in lines]
        seen+=sum(sz)
        todo=None
        for k,block in enumerate(rows):
            todo,counts,_,_=consume(block,todo,start,lines,sz,LIMITS['second'][k])
            if k<2:
                # Exact strings include the key and all diagnostics.
                assert sorted(todo)==sorted(main[k]['report'][:-4]),(group,key,k)
            sums[k].update(counts)
            sums[k]['batches']+=1
        finalized+=sum(sz)-len(todo)
        waiting+=len(todo)
        completed+=not todo
    assert next(seq,None) is None
    closed+=finalized
    held+=waiting
    incomplete+=expected-seen
    print(group,'fully settled batches',completed,'first-pass roots',seen,
          'closed',finalized,'still open',waiting,'not yet in completed batches',expected-seen)
assert not full and not part
for k,s in enumerate(sums,1):
    print('second pass',k,'reports',s['batches'],'submitted',s['roots'],'left open in these reports',s['remaining'])
assert [(s['batches'],s['roots'],s['remaining']) for s in sums]==[(133,14635019,1784),(51,842,24),(50,16,0)]
assert (closed,held,incomplete,all_roots)==(14634069,950,4858748,19493767)
assert closed+held+incomplete==all_roots
assert closed==sum(s['roots']-s['remaining'] for s in sums)
print('Distinct roots closed:',closed,'of',all_roots)
print('Still open after a completed attempt:',held)
print('Outside completed first-pass reports:',incomplete)
print('Total left for the second implementation:',incomplete+held)
print('PARTIAL ONLY. Report accounting succeeded. The second proof check is unfinished.')
