"""Check order-19 exceptional representatives by the independent path method."""
from Check import root,label,frame,S,M,majority,Q,T,check_graph
def main():
    lines=(root/'three.txt').read_text(encoding='utf-8-sig').splitlines()
    assert lines[-1].startswith('n 19 ')
    done={}
    for line in lines:
        if not line.startswith('Example'):continue
        a=line.split()
        assert a[2]=='n=19' and a[-2:]==['4','4']
        colors=a[4]
        E=[tuple(map(int,z.split('-')))for z in a[6:a.index('capacities')]]
        assert len(E)==27 and E==sorted(set(E)) and all(0<=u<v<19 for u,v in E)
        ports=[i for i,u in enumerate(colors)if u in 'PN']
        assert colors[0]=='r' and len(ports)==2
        tag=label(19,E,[0]+ports)
        if tag not in done:
            check_graph(frame(tag,3,True),{0,1,2})
            done[tag]=frame(tag,3)
        def allow(i,c):
            return i in T or S[i][2]>=1+int(majority(i)==(c=='P'))
        D={z for z,x,y in done[tag] if allow(x,colors[ports[0]]) and allow(y,colors[ports[1]])}
        assert not D&T and {5,10,15,20}<=D
        print(a[1],tag,len(done[tag]),'maximal triples, unsaturable, both isolated types')
    assert int(lines[-1].split()[-1])==sum(s.startswith('Example')for s in lines)
    print('Order-19 checks passed.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
