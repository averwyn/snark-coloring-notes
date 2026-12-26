// Order 18: the two residual cases not covered by the main kernel test
// or by the ordinary two-port frame check.
#define KERNEL_LIBRARY
#include "cover.cpp"

// Vary only the order of trying word indices, with fixed-seed restarts.
// Every successful assignment is checked against the root and every edge.
// If the limited tries fail, revert to the unbounded solver in cover.cpp.
struct Finder{
 Graph& g;
 int budget,round=0;
 U rnd=90128531;
 U random_word(){rnd^=rnd<<13;rnd^=rnd>>17;rnd^=rnd<<5;return rnd;}
 bool fit(int v,int left){
  if(--budget<=0)return false;
  // g.dom[v] is the set of legal words compatible with all chosen neighbors.

  g.seen|=1u<<v;
  auto rollback=[&](){g.seen&=~(1u<<v);};
  int ixs[3],m=0;
  B save[3];
  for(int t=0;t<g.deg[v];t++){
   int j=g.nb[v][t];if(g.seen>>j&1)continue;
   ixs[m]=t;save[m++]=g.dom[j];
  }
  B w=g.dom[v];
  while(w&&budget>0){
   B cand=w;
   if(round&&w>>2){
    cand=w&(~B(0)<<(random_word()%74));
    if(!cand)cand=w;
    if((w&3)&&(random_word()&3))cand=w;
   }
   auto lo=(unsigned long long)cand;
   int z=lo?countr_zero(lo):64+countr_zero((unsigned long long)(cand>>64));
   w&=~(B(1)<<z);
   g.wit[v]=z;if(left==1){rollback();return true;}
   int best=-1, cnt=100;
   bool valid=true;
   for(int t=0;t<m;t++){
    int j=ixs[t],u=g.nb[v][j];
    int s=W[z].w[j];
    g.dom[u]&=forwardS[g.e[g.pos[v][j]].t][g.rev[v][j]][s];
    if(!g.dom[u]){valid=false;break;}
   }
   if(valid){
    for(int u=0;u<g.n;u++)if(!(g.seen>>u&1)){
     int c=popcount((unsigned long long)g.dom[u])+popcount((unsigned long long)(g.dom[u]>>64));
     if(c<cnt)cnt=c,best=u;
    }
    if(fit(best,left-1)){rollback();return true;}
   }
   for(int t=0;t<m;t++)g.dom[g.nb[v][ixs[t]]]=save[t];
  }
  rollback();return false;
 }
 bool solve(int i){
  g.tests++;
  for(round=0;round<40;round++){
   fill(g.dom,g.dom+g.n,all);
   g.dom[0]=forwardS[1][2][i];
   g.seen=0;budget=(round<5?75:350);
   if(fit(0,g.n))return true;
  }
  g.tests--;return g.solve(i);
 }
};

void remaining(Graph& g,int j,int left){
 if(left<0||left>int(g.e.size())-j)return;
 if(j==int(g.e.size())){
   if(g.invalid())return;
   g.assignments++;
   Finder f{g,0};
   for(int t:{0,3,7}){
     if(!f.solve(t)){g.print();assert(false);}
     assert((M[1].r[t]>>W[g.wit[0]].w[2])&1);
     for(int k=0;k<j;k++)assert(g.accepts(k,g.e[k].t));
   }
   return;
 }
 auto &a=g.e[j];
 // Each subdivision has length two here. Parallel chains must both
 // be subdivided, to avoid a repeated edge or a triangle.
 if(g.adj[a.u][a.v]==2){
   assert(j+1<int(g.e.size())&&a.u==g.e[j+1].u&&a.v==g.e[j+1].v);
   a.t=g.e[j+1].t=2;remaining(g,j+2,left-2);
 }else{
   a.t=1;remaining(g,j+1,left);
   if(left>0){a.t=2;remaining(g,j+1,left-1);}
 }
}
int main(int argc,char**argv){
 init();
 int workers=argc>1?stoi(argv[1]):4;
 assert(workers>=1&&workers<=32);
 for(int b:{12,14}){
  Graph g(b+1);
  set<Graph::Key> codes;vector<Graph> jobs;
  g.codes=&codes;g.jobs=&jobs;g.gen(0,1);
  assert(jobs.size()==(b==12?3712u:37902u));
  atomic<int> index=0;
  auto run=[&](){
   while(true){
    int a=index++;
    if(a>=int(jobs.size()))return;
    remaining(jobs[a],0,17-b);
   }
  };
  vector<thread> pool;
  for(int i=1;i<workers;i++)pool.emplace_back(run);
  run();for(auto&t:pool)t.join();
  for(auto&r:jobs){g.assignments+=r.assignments;g.tests+=r.tests;}
  assert(g.tests==3*g.assignments&&g.tests>0);
  cout<<"b="<<b<<", positions "<<17-b<<", assignments "<<g.assignments<<", witnesses "<<g.tests<<endl;
 }
 cout<<"Order 18 residual cases passed."<<endl;
}
