// SPDX-License-Identifier: MIT
// Affine variations of a fixed plan. All coordinates describe changes (not bits).
#include <bitset>
using Shift = bitset<192>;

struct Variations {
  // One incidence for each of the three places at a visible vertex.
  // delta[v] is the change at the last occurrence of v on the target piece.
  // pairChange[v] is the change of their sum. An unpinned pair may be permuted.
  Shift delta[N], pin[N],pairChange[N];
  bool reversible[N]={};
  bool useful=false;
  Variations()=default;
  static Shift unit(int k){
    assert(k>=0 && k<192);
    Shift v; v.set(k);return v;
  }
  void build(const State&g,const Plan&sol,int target){
    Shift pivot[192]{};
    const int n=g.cnt(), m=g.z.size();
    assert(n<=62 && target>=0 && target<m && g.z[target].v.size()>=4);
    auto constrain=[&](Shift v){
      while(v.any()){
        int a=v._Find_first();
        if(pivot[a].none()){pivot[a]=v;return;}
        v^=pivot[a];
      }
    };
    int at[N]={};
    bool frozen[N]={}; int count[N]={}, orig[N]={};
    auto next=[&](int v){
      int pos=at[v]++;
      assert(pos<3);return 3*v+pos;
    };
    for(int v=0;v<n;v++)constrain(unit(3*v)^unit(3*v+1)^unit(3*v+2));
    for(auto [a,b]:g.e){
      int x=next(a),y=next(b);
      constrain(unit(x)^unit(y));
      if(!((pc(sol.words[a])^pc(sol.words[b]))&1)){
        constrain(unit(x));
        constrain(unit(3*a+(x+1)%3)^unit(3*b+(y+1)%3));
      }
    }
    for(auto [a,b]:g.flex){
      next(a);next(b);
      frozen[a]=frozen[b]=true;
    }
    for(int j=0;j<m;j++){
      auto &w=g.z[j].v;
      Shift sum;
      for(int i=0;i<w.size();i++){
        int v=w[i],a=next(v);
        sum^=unit(a);
        if(j==target){
          orig[v]^=sol.boundary[j][i];
          count[v]++;assert(count[v]<=2);
          pairChange[v]^=unit(a);
          delta[v]=unit(a);
          if((sol.masks[j]>>i)&1){
            constrain(unit(a));
            pin[v]=unit(3*v+(a+1)%3);
          }
        }else if(w.size()==3 || (sol.masks[j]>>i&1))frozen[v]=true;
        else if(sol.masks[j])constrain(unit(a));
      }
      constrain(sum);
    }
    for(int v=0;v<n;v++){
      assert(at[v]==3);
      if(frozen[v])for(int k=0;k<3;k++)constrain(unit(3*v+k));
    }
    auto normal=[&](Shift v){
      for(auto i=v._Find_first();i<v.size();i=v._Find_next(i))
        if(pivot[i].any())v^=pivot[i];
      return v;
    };
    for(int i=0;i<n;i++){
      delta[i]=normal(delta[i]);
      pin[i]=normal(pin[i]);
      pairChange[i]=normal(pairChange[i]);
      reversible[i]=count[i]==2 && (orig[i] || pairChange[i].any());
      useful|=delta[i].any()||pin[i].any()||reversible[i];
    }
  }
};

