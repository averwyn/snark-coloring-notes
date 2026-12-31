// SPDX-License-Identifier: MIT
// Alternative witness search. No negative answer is used for pruning
// the proof tree. Its only interface to the checker is a local plan.
namespace arcs {
using U64=unsigned long long;
unsigned char supports[4][3][3][256];
unsigned char bits[3][2],even[3][2];
void prepare(){
  for(int a=0;a<3;a++)for(int x=0;x<8;x++)bits[a][x>>a&1]|=1<<x;
  for(int a=0;a<3;a++)for(int r=0;r<3;r++)for(int kind=0;kind<4;kind++){
    auto &row=supports[kind][a][r];
    for(int x=0;x<8;x++)for(int y=0;y<8;y++){
      int c=x>>a&1,h=y>>r&1;
      bool ok=kind?flexok(c,h,pc(x),pc(y),kind-1):(c==h && pc(x)!=pc(y));
      if(ok) row[1<<x]|=1<<y;
    }
    for(int i=1;i<256;i++)row[i]=row[i&(i-1)] | row[i&-i];
  }
}
struct Box {unsigned char d[64];};
struct Find {
  Solver &s;
  const State &g;
  int n,k,kr, slots[20][24]{}, limit=0,visited=0;
  int flex,orient;
  explicit Find(Solver &w):s(w),g(w.G),n(w.n),k(w.k),kr(w.kr){
    for(int i=0;i<n;i++)for(int a=0;a<3;a++){
      auto [id,r,pos]=s.adj[i][a];
      if(pos>=0)slots[id-n][pos]=a;
    }
  }
  int triple(int j,int code){
    auto &B=g.z[j];
    int odd=B.bit^1^g.p[B.v[0]];
    if(B.branch>=0)return (leafrow[odd][code]>>B.branch&1)?-1:0;
    int x=trirow[odd][code];
    return x<0?-1:x&s.arms[j];
  }
  bool propagate(Box &box,U64 q){
    auto *d=box.d;
    while(q){
      while(q){
        int u=countr_zero(q);q&=q-1;
        for(int a=0;a<3;a++){
          auto [v,r,i]=s.adj[u][a];
          if(i>=0)continue;
          int x=d[v]&supports[-1-i][a][r][d[u]];
          if(!x)return false;
          if(x!=d[v]){d[v]=x;q|=1ull<<v;}
        }
      }
      for(int j=0;j<kr;j++){
        auto &B=g.z[j];int t=B.v.size();
        int h=B.bit^((orient>>j)&t&1);
        int v=-1,r=-1;
        for(int i=0;i<t;i++){
          int u=B.v[i],a=slots[j][i];
          bool b0=d[u]&bits[a][0],b1=d[u]&bits[a][1];
          if(b0 && b1){
            if(v>=0){v=-2;break;}
            v=u;r=a;
          }else h^=int(b1);
        }
        if(v==-1 && h)return false;
        if(v>=0){d[v]&=bits[r][h];q|=1ull<<v;}
      }
      for(int j=kr;j<k;j++){
        auto &B=g.z[j];int v=-1;
        for(int u:B.v)if(pc(d[u])>1){
          if(v>=0&&v!=u){v=-2;break;}
          v=u;
        }
        if(v==-2)continue;
        if(v<0)v=B.v[0];
        int used=0;
        for(unsigned f=d[v];f;f&=f-1){
          int code=0;
          for(int i=2;i>=0;i--){
            int u=B.v[i],x=countr_zero(u==v?f:unsigned(d[u]));
            code=6*code+state(x>>slots[j][i]&1,pc(x));
          }
          int m=triple(j,code);
          if(m>=0 && (flex || !m))used|=f&-f;
        }
        if(!used)return false;
        if(d[v]!=used){d[v]=used;q|=1ull<<v;}
      }
    }
    return true;
  }
  bool leaf(Box &box){
    V words(n),mask(k);
    for(int i=0;i<n;i++)words[i]=countr_zero(unsigned(box.d[i]));
    for(int j=0;j<k;j++){
      auto&B=g.z[j];
      if(j<kr){
        int f=orient>>j&1;
        for(int a=0;a<B.v.size();a++){
          int u=B.v[a],v=words[u],p=pc(v)&1;
          if(p==(1^g.p[u]^f))mask[j]|=1<<a;
        }
        if(pc(mask[j])>flex)return false;
      }else{
        int code=0;
        for(int a=2;a>=0;a--){
          int x=words[B.v[a]];
          code=6*code+state(x>>slots[j][a]&1,pc(x));
        }
        mask[j]=triple(j,code);assert(mask[j]>=0);
      }
    }
    s.selected={mask,orient,words,{},{}};
    s.relax=true;
    s.lim=any_of(mask.begin(),mask.end(),[](int x){return x!=0;});
    return true;
  }
  bool go(Box box,U64 q){
    if(++visited>limit || !propagate(box,q))return false;
    int v=-1,key=0;
    for(int i=0;i<n;i++){
      int count=pc(box.d[i]);if(count==1)continue;
      int h=20*(9-count);
      for(auto [u,r,pos]:s.adj[i]){
        if(pos<0 && pc(box.d[u])>1)h+=3;
        if(pos>=0 && u>=n+kr)h+=2;
      }
      if(h>key){key=h;v=i;}
    }
    if(v<0)return leaf(box);
    for(int x:{0,7,1,6,2,5,4,3})if(box.d[v]>>x&1){
      Box next=box;next.d[v]=1<<x;
      if(go(next,1ull<<v))return true;
      if(visited>limit)return false;
    }
    return false;
  }
  bool solve(int cost,int maxvis){
    flex=cost;limit=maxvis;
    for(orient=0;orient<(1<<max(0,kr-1));orient++){
      Box box={};bool ok=true;
      for(int i=0;i<n;i++){
        for(int x=0;x<8;x++){
          int p=pc(x)&1;
          bool accept=true;
          for(int a=0;a<3;a++){
            auto [v,r,pos]=s.adj[i][a];int j=v-n;
            if(pos<0||j>=kr)continue;
            if((r^(orient>>j&1))==p && (!flex||(x>>a&1)!=p))accept=false;
          }
          if(accept)box.d[i]|=1<<x;
        }
        if(!box.d[i]){ok=false;break;}
      }
      visited=0;
      if(ok && go(box,(1ull<<n)-1))return true;
    }
    return false;
  }
};
bool tryPlan(Solver&s){
  Find f(s);
  int t=std::max(300,50000>>s.kr);
  return f.solve(0,t)||f.solve(8,t*5);
}
} // namespace arcs
