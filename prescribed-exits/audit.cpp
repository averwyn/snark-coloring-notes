// Count all residual order-18 label choices via inclusion-exclusion.
#define KERNEL_LIBRARY
#include "cover.cpp"
using L=long long;
L choose(int n,int k){
 if(k<0||k>n)return 0;
 L q=1;for(int i=1;i<=k;i++)q=q*(n+1-i)/i;
 return q;
}
L number(const Graph&g,int slots){
 int idx[N][N]={},m=0;
 for(auto f:g.e){
  if(g.adj[f.u][f.v]==2){--slots;continue;}
  idx[f.u][f.v]=1<<m++;
 }
 if(slots<0)return 0;
 vector<U> tris;
 for(int i=0;i<g.n;i++)for(int j=i+1;j<g.n;j++)for(int k=j+1;k<g.n;k++)
  if(idx[i][j]&&idx[i][k]&&idx[j][k])tris.push_back(idx[i][j]|idx[j][k]|idx[i][k]);
 L v=0;
 assert(tris.size()<25);
 for(U mask=0;mask<(1u<<tris.size());mask++){
  U blocks=0;
  for(U f=mask;f;f&=f-1)blocks|=tris[countr_zero(f)];
  L q=choose(m-popcount(blocks),slots);
  v+=popcount(mask)%2?-q:q;
 }
 assert(v>=0);return v;
}
int main(){
 for(int b:{12,14}){
  Graph g(b+1);set<Graph::Key> codes;vector<Graph> jobs;
  g.codes=&codes;g.jobs=&jobs;g.gen(0,1);
  L total=0;
  for(auto &a:jobs)total+=number(a,17-b);
  cout<<"b="<<b<<", positions "<<17-b<<", assignments "<<total<<", witnesses "<<3*total<<endl;
 }
}
