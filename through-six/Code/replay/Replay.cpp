// SPDX-License-Identifier: MIT
#include "Advice.hpp"
#include "Table.hpp"
#include "Structural.hpp"
#include "Colors.hpp"
#include "Linear.hpp"
#include "Symmetry.hpp"
#include "Replay.hpp"

namespace replay {
struct Job {
  int line,which=-1,free=0;
  string layout;
  State root;
  Job(string raw,int i):line(i){
    layout=raw;
    if(raw.substr(0,11)=="UNRESOLVED "){
       istringstream a(raw);string h,tag;
       a>>h>>line>>tag>>which;
       assert(a&&tag=="mask"&&which>=0);
       size_t p=raw.find(' ',raw.find(' ',raw.find("mask"))+1);
       layout=raw.substr(p+1,raw.find(" | ")-p-1);
    }
    for(int v=0;v<D;v++)root.add(v>=SIDE);
    for(int v=0;v<D;v+=2)root.edge(v,v+1);
    auto decode=[](char c){
       int v=string("0123456789ab").find(c);
       assert(0<=v && v<D);return v;
    };
    istringstream in(layout);
    string w;in>>w;
    int cnt[D]={};
    if(w!="-"){
       assert(w.size()%2==0);
       for(int j=0;j<w.size();j+=2){
         int a=decode(w[j]),b=decode(w[j+1]);
         assert(root.p[a]!=root.p[b] && cnt[a]==0 && cnt[b]==0);
         root.edge(a,b);cnt[a]++;cnt[b]++;
       }
    }
    while(in>>w){
       V v;
       for(char c:w){int t=decode(c);++cnt[t];v.push_back(t);}
       Block b{v,0};
       assert(v.size()>=2);
       if(lone(root,b))b.bit=1-root.p[v[0]];
       else if(v.size()>2)++free;
       root.z.push_back(b);
    }
    for(int v:cnt)assert(v==2);
    assert(free<=12 && which<(1<<free));
  }
  State seed(int mask)const {
     State f=root;
     int k=0;
     for(auto&b:f.z)if(b.v.size()>2 && !lone(f,b))b.bit=(mask>>(k++))&1;
     assert(k==free);return f;
  }
};
}

int main(int argc,char **argv){
  using namespace replay;
  assert(argc>=3);
  SIDE=stoi(argv[2]);assert(SIDE==6 || SIDE==12);
  int threads=argc>3?stoi(argv[3]):1,first=argc>4?stoi(argv[4]):0,last=argc>5?stoi(argv[5]):-1;
  if(argc>6)ceiling=stoll(argv[6]);
  if(argc>7)steps=stoi(argv[7]);
  initrules();arcs::prepare();rel.init();
  ifstream in(argv[1]);assert(in);string row;vector<string> jobs;
  while(getline(in,row)){
     if(!row.empty() && row.back()=='\r')row.pop_back();
     if(!row.empty())jobs.push_back(row);
  }
  if(last<0)last=jobs.size();
  assert(threads>0 && first>=0 && first<last && last<=jobs.size());
  long long roots=0,open=0,examined=0,checked=0,saved=0,ta=0,br=0,expanding=0,picks=0;
  int depth=0,countMax=0;
#pragma omp parallel for schedule(dynamic,1) num_threads(threads) \
 reduction(+:roots,open,examined,checked,saved,ta,br,expanding,picks) reduction(max:depth,countMax)
  for(int i=first;i<last;i++){
     Job job(jobs[i],i);
     for(int w=0;w<(1<<job.free);w++){
         if(job.which!=-1 && w!=job.which)continue;
         Verifier v;
         ++roots;
         if(!v.prove(job.seed(w))){
            ++open;
#pragma omp critical
            cout<<"UNRESOLVED "<<job.line<<" mask "<<w<<" "<<job.layout<<" | "<<v.calls<<" "<<v.why<<endl;
         }
         examined+=v.calls;checked+=v.words;saved+=v.hits;ta+=v.colors;br+=v.hard;
         expanding+=v.exposures;picks+=v.arms;
         depth=max(depth,v.height);countMax=max(countMax,v.explicitMax);
     }
  }
  cout<<"index 6 layouts "<<last-first<<" roots "<<roots<<" paired-star cases 0 failures "<<open<<endl;
  cout<<"calls "<<examined<<" plans "<<checked<<" cache hits "<<saved<<" Tait "<<ta<<endl;
  cout<<"independent checks: bridges "<<br<<" contacts "<<expanding<<" arms "<<picks<<endl;
  cout<<"max explicit "<<countMax<<" max depth "<<depth<<endl;
  return open?1:0;
}

