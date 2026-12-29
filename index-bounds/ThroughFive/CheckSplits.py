# SPDX-License-Identifier: MIT
"""Differential test of the exact source of Engine::split in cover.cpp.

The production recursive callback is replaced by a recorder in a temporary
translation unit. Its children are compared with direct position subsets,
including choices that split a label receiving two different colors.
Usage. python -B CheckSplits.py [directory containing cover.cpp and local.hpp]
"""
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError('Use Python with assertions enabled.')


DRIVER = r"""
#include <set>
#include <numeric>
#include <random>

using U64=unsigned long long;
struct Recorder {
    int k, sig;
    V capacity;
    set<U64> observed;
    U64 code(V const& mult, int bit){
        U64 r=bit;
        for(int x:mult){assert(x>=0 && x<=2);r=3*r+x;}
        return r;
    }
    U64 key(V const& mult, int bit){
        V residual(capacity);
        for(int i=0;i<mult.size();i++)residual[i]-=mult[i];
        return min(code(mult,bit),code(residual,sig^bit));
    }
    bool check(State const& g,int depth){
        assert(depth==1 && g.z.size()==2);
        auto const &a=g.z[0],&b=g.z[1];
        assert((a.bit^b.bit)==sig);
        V first(capacity.size()), second(capacity.size());
        for(auto entry:{pair{&a,&first},pair{&b,&second}}){
            V seen(k);
            for(auto v:entry.first->v){
                if(v<k)++seen.at(v);
                else ++entry.second->at(v-k);
            }
            for(int n:seen)assert(n==1);
        }
        for(int i=0;i<first.size();i++)assert(first[i]+second[i]==capacity[i]);
        observed.insert(key(first,a.bit));
        return true;
    }
    // INSERT_SPLIT_HERE
};

mt19937 gen(395);
long long small=0, large=0, children=0, examined=0;
void permute(V& a){
    for(int n=a.size();n>1;n--)swap(a[n-1],a[gen()%n]);
}
void trial(V mult,int sides,int k,int pin_sides,int colors,int flips,int want,bool prune,bool smallcase){
    Recorder test;
    test.k=k;test.capacity=mult;
    State g;
    V exits,pins(k);
    iota(pins.begin(),pins.end(),0);
    int need=0,pinsum=0;
    for(int i=0;i<k;i++){
        int p=(pin_sides>>i)&1;
        g.add(p);
        need+=1-2*p;
        pinsum+=p;
    }
    for(int i=0;i<mult.size();i++){
        int p=(sides>>i)&1;
        g.add(p);
        need+=mult[i]*(2*p-1);
        exits.insert(exits.end(),mult[i],k+i);
    }
    if(need%3)return;
    if(smallcase)++small;else ++large;
    if(!smallcase)permute(exits);
    int l=exits.size(),t=k+l;
    int sig=(pc(colors)+flips*l)%2;
    test.sig=sig;
    // Interleave the pin entries with the remaining boundary entries.
    V order(t);iota(order.begin(),order.end(),0);
    permute(order);
    int cut=0;
    for(int i=0;i<k;++i)cut|=1<<order[i];
    int j=gen()%6;
    Plan sol;sol.orient=flips<<j;
    sol.boundary.resize(j+1);sol.forced.resize(j+1);
    int a=0,b=0;
    for(int i=0;i<t;i++){
        if(cut>>i&1){
            sol.boundary[j].push_back(g.p[a]^flips);
            sol.forced[j].push_back(a++==0?want:0);
        }else{
            sol.boundary[j].push_back((colors>>b++)&1);
            sol.forced[j].push_back(gen()&1);
        }
    }
    assert(a==k && b==l);
    assert(test.split(g,exits,pins,sig,0,prune?&sol:nullptr,j,cut));
    set<U64> independent;
    // Direct subsets of labeled positions in both orders. No multiset pruning.
    for(unsigned mask=1;mask+1<(1u<<l);++mask){
        examined++;
        int length=k+pc(mask), left=pinsum;
        for(int i=0;i<l;++i)if(mask>>i&1)left+=g.p[exits[i]];
        if((length-2*left)%3)continue;
        V count(mult.size());
        for(int i=0;i<l;++i)if(mask>>i&1)++count[exits[i]-k];
        // For either candidate sigma compute the two component deficits.
        for(int s=0;s<2;++s){
            int a=(s+flips*length+pc(mask&colors)+want)%2;
            int b=((s^sig)+flips*(l+2*k-length)+pc((~mask)&colors)+want)%2;
            assert(a==b);
            if(!prune||a)independent.insert(test.key(count,s));
        }
    }
    if(independent!=test.observed){
        cerr<<"Mismatch t="<<t<<" k="<<k<<" colors="<<colors<<" prune="<<prune<<endl;
        abort();
    }
    children+=independent.size();
}


void run(int t,int k,int rem,V& sizes){
    if(rem){
        for(int n=1;n<=min(2,rem);n++){
            sizes.push_back(n);run(t,k,rem-n,sizes);sizes.pop_back();
        }
        return;
    }
    for(int sides=0;sides<(1<<sizes.size());sides++){
        for(int ps=0;ps<(1<<k);ps++){
            if(k==3&&ps!=0&&ps!=7)continue;
            if(t==4&&k==1)for(int s=0;s<2;s++)trial(sizes,sides,k,ps,s,0,0,false,true);
            for(int c=0;c<(1<<(t-k));c++)for(int f=0;f<2;f++)for(int w=0;w<2;w++)
                trial(sizes,sides,k,ps,c,f,w,true,true);
        }
    }
}

int main(){
    for(int t=4;t<=7;++t)for(int k=1;k<=3;++k){
        V sizes;run(t,k,t-k,sizes);
    }
    for(int t=8;t<=20;++t)for(int k=1;k<=3;++k){
        auto start=large;
        while(large-start<2){
            V sizes;
            for(int l=t-k;l;){
                int n=min(l,int(1+gen()%2));
                sizes.push_back(n);l-=n;
            }
            int ps=k==3?(gen()%2)*7:gen()%(1<<k);
            int sides=gen()%(1<<sizes.size());
            int colors=gen()%(1<<(t-k));
            int flip=gen()%2;
            int want=gen()%2;
            trial(sizes,sides,k,ps,colors,flip,want,true,false);
        }
    }
    cout<<"Small split tests "<<small<<", larger samples "<<large<<endl;
    cout<<"Labeled nontrivial subsets "<<examined<<", different children within tests "<<children<<endl;
    cout<<"Split checks passed."<<endl;
}
"""


def extract(source):
    start = re.search(r'\bbool\s+split\s*\(', source)
    if start is None:
        raise ValueError('No split method found')
    pos = source.index('{', start.end())
    depth = 1
    while depth:
        pos += 1
        depth += (source[pos]=='{')-(source[pos]=='}')
    return source[start.start():pos+1]


def run(where):
    method = extract((where/'cover.cpp').read_text(encoding='utf-8'))
    source = (where/'local.hpp').read_text(encoding='utf-8')
    driver = DRIVER.replace('// INSERT_SPLIT_HERE',method)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'CheckSplits.exe'
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++20','-O2','-x','c++','-','-o',str(exe)],
                       text=True, input=source+'\n'+driver, check=True, encoding='utf-8')
        subprocess.run([str(exe)],check=True)


if __name__=='__main__':
    where=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    if not (where/'cover.cpp').exists() and (where.parent/'release/cover.cpp').exists():
        where=where.parent/'release'
    run(where)
