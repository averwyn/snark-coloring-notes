// SPDX-License-Identifier: MIT
namespace replay {
using Edges=vector<E>;
bool lone(const State&g,const Block&b){
   if(b.v.size()!=3)return false;
   for(int i=0;i<3;i++){
      int u=b.v[i],v=b.v[(i+1)%3];
      if(u==v || adjacent(g,u,v))return false;
   }
   return true;
}
// Check one of the extra hypotheses from the graph after contracting
// whole words and suppressing two-position pieces.
Edges contract(const State&g){
   Edges edges=g.e;
   edges.insert(edges.end(),g.flex.begin(),g.flex.end());
   int t=g.p.size();
   for(auto &b:g.z){
      for(int v:b.v)edges.emplace_back(t,v);
      ++t;
   }
   return edges;
}
bool bridge(const State&g){
   Edges edges=contract(g);
   int n=g.cnt()+g.z.size();
   V par(n);
   for(int drop=0;drop<edges.size();drop++){
     iota(par.begin(),par.end(),0);
     auto root=[&](int i){while(par[i]!=i)i=par[i];return i;};
     int joins=0;
     for(int j=0;j<edges.size();j++)if(j!=drop){
       auto [a,b]=edges[j];int r=root(a),s=root(b);
       if(r!=s){par[r]=s;++joins;}
     }
     if(joins<n-1)return true;
   }
   return false;
}
bool exhibitCut(const State&g){
   // badSwitch(g) was just a suggestion. Reconstruct a specific vertex
   // subset, then count all edges, including the crossing terminal edges.
   Edges E=contract(g);
   const int n=g.cnt(),m=n+g.z.size();
   vector<V> H(m);
   for(auto [a,b]:E){H[a].push_back(b);H[b].push_back(a);}
   for(int h=n;h<m;h++){
      V chosen(m);chosen[h]=1;
      while(true){
        V old=chosen;
        for(int v=D;v<n;v++){
          int c=0;for(int u:H[v])c+=chosen[u];
          if(c>1)chosen[v]=1;
        }
        for(int sign:{1,-1}){
          V take=chosen;
          for(int i=0;i<D;i+=2){
            int v[2]={};
            for(int j:{0,1})for(int u:H[i+j])if(u>=D)v[j]+=chosen[u];
            int best=0;
            for(int a:{0,1})for(int b:{0,1}){
               int cost=sign*(a^b)+a*(2-2*v[0])+b*(2-2*v[1]);
               if(cost<best){take[i]=a;take[i+1]=b;best=cost;}
            }
          }
          if(accumulate(take.begin(),take.end(),0)==m)continue;
          int change=0;
          for(auto [a,b]:E)if(take[a]!=take[b]){
             bool missed=a<D && b==(a^1);
             change+=missed?sign:1;
          }
          if(change<(sign==1?2:0))return true;
        }
        if(chosen==old)break;
      }
   }
   return false;
}
bool isSquareCover(const State&g){
    // Verify the decomposition on terminals directly.
    int row[D][D]={};int cnt=0;
    for(auto [a,b]:g.e)if(a<D && b<D)row[a][b]=row[b][a]=1;
    for(int u=0;u<D;u+=2)for(int v=u+2;v<D;v+=2){
      if((row[u][v]&&row[u+1][v+1]) || (row[u+1][v]&&row[u][v+1]))cnt++;
    }
    return cnt==D/4;
}
// Return false only when the state is proved structurally impossible.
bool normal(State&g,int depth){
  vector<Block> left;
  for(auto &b:g.z){
    int t=b.v.size(),balance=0;
    for(int v:b.v)balance+=2*g.p[v]-1;
    assert(t>=2 && t<=24 && balance%3==0 && (b.bit&1)==b.bit);
    if(t==2){
      g.flex.emplace_back(b.v.front(),b.v.back());
      g.type.push_back(depth?1+b.bit:0);
    }else if(t==3){
      bool dup=false,term=true;
      for(int i=0;i<3;i++){
        dup|=b.v[i]==b.v[(i+1)%3];
        term&=b.v[i]<D;
      }
      if(dup&&term)return false;
      if(lone(g,b)){
        if(b.bit==g.p[b.v[0]])return false;
        int w=g.add(b.bit);for(int v:b.v)g.edge(w,v);
      }else left.push_back(move(b));
    }else left.push_back(move(b));
  }
  stable_sort(left.begin(),left.end(),[](auto&a,auto&b){
    return (a.v.size()>3 && b.v.size()==3);
  });
  g.z=move(left);
  assert(g.cnt()<64 && g.cnt()+g.z.size()+g.flex.size()<=80);
  U f[64]={};
  int occ[64]={};
  for(auto [a,b]:g.e){
    if(a==b || ((f[a]>>b)&1) || (f[a]&f[b]))return false;
    f[a]|=U(1)<<b;f[b]|=U(1)<<a;
    assert((g.p[a]==g.p[b])==(a<D && b==(a^1)));
    ++occ[a];++occ[b];
  }
  for(auto [a,b]:g.flex){
    if(!(f[a]&f[b]) && !((f[a]>>b)&1))return false;
    assert(g.p[a]!=g.p[b]);
    ++occ[a];++occ[b];
  }
  for(auto&b:g.z)for(int i:b.v)++occ[i];
  for(int i=0;i<g.cnt();i++)assert(occ[i]==3);
  if(depth && badSwitch(g) && exhibitCut(g))return false;
  return true;
}

// An isomorphism key independently serialized by edge lists and sorted
// words. Arbitrary colors can suggest an ordering but never a match.
string memoKey(const State&g){
  int n=g.cnt(),m=n+g.z.size()+g.flex.size();
  using Row=array<unsigned char,30>;
  Row nb[80]={},tag[80]={};
  int len[80]={},color[80],mapID[80],inv[80];
  auto add=[&](int u,int v){
    nb[u][len[u]++]=v;nb[v][len[v]++]=u;
    assert(len[u]<=28 && len[v]<=28);
  };
  for(int i=0;i<n;i++)color[i]=g.p[i];
  for(auto [u,v]:g.e)add(u,v);
  int a=n;
  for(auto&b:g.z){
     color[a]=2+b.bit+10*(b.branch>=0);
     for(int v:b.v)add(a,v);
     if(b.branch>=0)add(a,b.v.at(b.branch));
     a++;
  }
  for(int j=0;j<g.flex.size();j++,a++){
     color[a]=4+g.type[j];auto [v,w]=g.flex[j];add(v,a);add(w,a);
  }
  iota(inv,inv+m,0);int prev=-1;
  for(int it=0;it<8;it++){
    for(int u=0;u<m;u++){
      tag[u][0]=color[u];tag[u][1]=len[u];
      for(int i=0;i<len[u];i++)tag[u][2+i]=color[nb[u][i]];
      sort(tag[u].begin()+2,tag[u].begin()+2+len[u]);
    }
    sort(inv,inv+m,[&](int u,int v){return tie(tag[u],u)<tie(tag[v],v);});
    int count=0;
    for(int i=0;i<m;i++){
      if(i==0||tag[inv[i]]!=tag[inv[i-1]])count++;
      color[inv[i]]=count-1;
    }
    if(count==prev)break;
    prev=count;
  }
  string result;
  result.push_back(n);
  for(int a=0,i=0;a<m;a++)if(inv[a]<n){
    mapID[inv[a]]=i++;result.push_back(g.p[inv[a]]);
  }
  V edges;
  auto addEdge=[&](int u,int v,int t){
    int x=mapID[u],y=mapID[v];
    edges.push_back(4096*t+64*min(x,y)+max(x,y));
  };
  for(auto [u,v]:g.e)addEdge(u,v,0);
  for(int i=0;i<g.flex.size();i++){
    auto [u,v]=g.flex[i];addEdge(u,v,g.type[i]+1);
  }
  sort(edges.begin(),edges.end());
  result.push_back(edges.size());
  for(int edge:edges){result.push_back(edge/128);result.push_back(edge%128);}
  vector<string> words;
  for(auto&b:g.z){
    string rec;
    rec.push_back(b.v.size());rec.push_back(b.bit);
    rec.push_back(b.branch<0?127:mapID[b.v[b.branch]]);
    for(int v:b.v)rec.push_back(mapID[v]);
    sort(rec.begin()+3,rec.end());
    words.push_back(move(rec));
  }
  sort(words.begin(),words.end());for(auto&w:words)result+=w;
  return result;
}
}

