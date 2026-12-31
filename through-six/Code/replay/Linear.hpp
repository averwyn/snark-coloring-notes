// SPDX-License-Identifier: MIT
namespace replay {
// Build *explicit solutions* of the allowed-variation equations. Identical
// coordinates are first merged. Ray[i] evaluates the change of incidence
// i on all basis solutions at once. Any nonzero result suffices.
using Bits=bitset<192>;
struct Freedom {
  Bits wire[64],together[64],force[64];
  bool swapOK[64]={};
  void build(const State&g,const Plan&plan,int word){
    const int n=g.cnt(),zero=3*n;
    assert(n<=62);
    int parent[192],cursor[64]={},which[64]={},out[64]={};
    int incoming[64]={},count[64]={};
    iota(parent,parent+zero+1,0);
    auto root=[&](int v){
        while(parent[v]!=v){parent[v]=parent[parent[v]];v=parent[v];}
        return v;
    };
    auto eq=[&](int u,int v){parent[root(u)]=root(v);};
    auto fix=[&](int v){for(int i=0;i<3;i++)eq(3*v+i,zero);};
    auto pos=[&](int v){assert(cursor[v]<3);return 3*v+cursor[v]++;};
    auto other=[](int a,int offset){return a/3*3+(a%3+offset)%3;};
    V flat;
    for(auto [a,b]:g.e){
      int x=pos(a),y=pos(b);
      eq(x,y);
      if(popcount(unsigned(plan.words[a]^plan.words[b]))%2==0){
         eq(x,zero);
         eq(other(x,1),other(y,1));
         eq(other(x,1),other(x,2));eq(other(y,1),other(y,2));
      }
    }
    for(auto [a,b]:g.flex){
       pos(a);pos(b);fix(a);fix(b);
    }
    V bound{0};
    for(int j=0;j<g.z.size();j++){
       auto &b=g.z[j];
       for(int a=0;a<b.v.size();a++){
          int v=b.v[a],x=pos(v);flat.push_back(x);
          if(j==word){
             count[v]++;out[v]=x;incoming[v]+=plan.boundary[j][a];
             if(plan.masks[j]>>a&1){
               eq(x,zero);
               eq(other(x,1),other(x,2));
               which[v]=other(x,1);
             }
          }else if(b.v.size()==3 || ((plan.masks[j]>>a)&1))fix(v);
          else if(plan.masks[j])eq(x,zero);
       }
       bound.push_back(flat.size());
    }
    int col[192]={};int cols=0;
    for(int i=0;i<=zero;i++)if(i==root(i) && i!=root(zero))col[i]=++cols;
    for(int i=0;i<=zero;i++)col[i]=col[root(i)];
    Bits a[192];
    auto equation=[&](Bits row){
       row.reset(0);
       while(row.any()){
          int k=row._Find_first();
          if(a[k].none()){
             row.reset(k);a[k]=row;
             // bit zero records even a pivot with no free coefficients.
             a[k].set(0);return;
          }
          row.reset(k);row^=a[k];row.reset(0);
       }
    };
    for(int v=0;v<n;v++){
       assert(cursor[v]==3);Bits t;
       for(int i=0;i<3;i++)t.flip(col[3*v+i]);
       equation(t);
    }
    for(int j=1;j<bound.size();j++){
       Bits t;
       for(int h=bound[j-1];h<bound[j];h++)t.flip(col[flat[h]]);
       equation(t);
    }
    Bits ray[192];
    for(int k=cols;k>0;k--){
       if(!a[k][0])ray[k].set(k);
       else for(auto x=a[k]._Find_next(0);x<192;x=a[k]._Find_next(x)){
          assert(x>k);
          ray[k]^=ray[x];
       }
    }
    for(int v=0;v<n;v++){
       if(!count[v])continue;
       assert(count[v]<=2);
       wire[v]=ray[col[out[v]]];
       force[v]=ray[col[which[v]]];
       together[v]=wire[v];
       if(count[v]==2){
          assert(out[v]%3>=1);
          together[v]^=ray[col[out[v]-1]];
          swapOK[v]=incoming[v]==1||together[v].any();
       }
    }
    // Verify every direction used, against the original incidences.
    auto R=[&](int i)->const Bits&{return ray[col[i]];};
    for(int v=0;v<n;v++)assert((R(3*v)^R(3*v+1)^R(3*v+2)).none());
    for(int j=1;j<bound.size();j++){
       Bits t;
       for(int h=bound[j-1];h<bound[j];h++)t^=R(flat[h]);
       assert(t.none());
    }
  }
};
}

