// SPDX-License-Identifier: MIT
namespace replay {
struct Verifier {
  unordered_set<string> certified;
  long long calls=0,words=0,hits=0,colors=0,exposures=0,arms=0,hard=0;
  int height=0,explicitMax=0;
  string why;
  bool split(const State&base,const V&old,const V&extra,int sigma,int depth,
             int word=-1,const Plan*plan=nullptr,int subset=0,const Freedom*space=nullptr){
    // count choices at each distinct old label; assign pins once to
    // each of the two shores, with their own new exterior labels.
    int cap[64]={},ones[64]={},take[64]={};
    V domain;
    for(int v:old)if(cap[v]++==0)domain.push_back(v);
    int top=old.size(),k=extra.size(),par=0;
    Bits delta;
    if(plan){
       int r=0,u=0;
       for(int h=0;h<plan->boundary[word].size();h++){
          if((subset>>h)&1){
             int f=plan->forced[word][h];assert(f>=0);par^=f;
             int v=base.e[base.e.size()-k+u].first;
             if(space)delta^=space->force[v];
             ++u;
          }else ones[old.at(r++)]+=plan->boundary[word][h];
       }
       assert(u==k && r==top);
    }
    int diff=0;
    for(int v:extra)diff+=1-2*base.p[v];
    Group twins(base,domain,cap);
    auto enumerate=[&](auto&&self,int i,int card,int bal)->bool{
      if(card>top/2)return true;
      if(i<domain.size()){
         int v=domain[i];
         assert(1<=cap[v] && cap[v]<=2);
         for(int a=0;a<=cap[v];a++){
            take[v]=a;
            if(!self(self,i+1,card+a,bal+a*(1-2*base.p[v])))return false;
         }
         return true;
      }
      if(bal%3!=0 || (k<=2 && card==0))return true;
      if(card*2==top){
         for(int v:domain)if(take[v]!=cap[v]-take[v]){
            if(take[v]>cap[v]-take[v])return true;
            break;
         }
      }
      int allowed=3;
      if(plan){
         int a=par;
         bool variable=false;
         Bits r=delta;
         for(int v:domain){
            if(!take[v])continue;
            if(take[v]==cap[v]){
               a^=ones[v]%2;
               if(space)r^=space->together[v];
            }else{
               assert(take[v]==1 && cap[v]==2);
               if(ones[v]==1)variable=true;
               if(ones[v]==2)a^=1;
               if(space){
                 if(space->swapOK[v])return true;
                 r^=space->wire[v];
               }
            }
         }
         if(space && r.any())return true;
         if(!variable){
           int forbidden=a^((card+k)%2*(plan->orient>>word&1));
           allowed^=1<<forbidden;
         }
      }
      for(int s:{0,1})if(((allowed>>s)&1) && !twins.redundant(s,take)){
         State next=base;
         Block x{extra,s},y{extra,sigma^s};
         for(int v:domain)for(int r=0;r<cap[v];r++)(r<take[v]?x:y).v.push_back(v);
         next.z.push_back(move(x));next.z.push_back(move(y));
         if(!prove(move(next),depth+1))return false;
      }
      return true;
    };
    return enumerate(enumerate,0,0,diff);
  }
  static V omit(const V&old,unsigned remove){
     V t;
     for(int h=0;h<old.size();h++)if(!(remove>>h&1))t.push_back(old[h]);
     return t;
  }
  bool arbitrary(const State&g,int word,int h,int depth){
     ++exposures;
     auto& b=g.z.at(word);auto&p=b.v;
     int ext=p.at(h);
     assert(p.size()>3);
     State f=g;f.z.erase(f.z.begin()+word);
     int a=f.add(1-g.p[ext]);f.edge(ext,a);
     int sig=b.bit^f.p[a];
     V rem=omit(p,1u<<h);
     auto connected=[&](int i){
        State t=f;V w=rem;
        if(i<0)w.push_back(a);
        else{
           t.edge(a,w[i]);w.erase(w.begin()+i);
        }
        w.push_back(a);
        t.z.push_back({w,sig});
        return prove(move(t),depth+1);
     };
     if(!connected(-1))return false;
     U seen=0;
     for(int i=0;i<rem.size();i++){
        int v=rem[i];if(g.p[v]!=g.p[ext] || ext==v || ((seen>>v)&1))continue;
        seen|=U(1)<<v;
        if(!connected(i))return false;
     }
     return split(f,rem,{a},sig,depth);
  }
  bool sensitive(const State&g,const Plan&plan,bool relaxed,int word,int depth){
     const Block&b=g.z[word];
     auto&p=b.v;int t=p.size(),pins=plan.masks[word],num=popcount(unsigned(pins));
     if(t==3){
        assert(b.branch<0);
        for(int i=0;i<3;i++)if(pins>>i&1){
           ++arms;State f=g;f.z[word].branch=i;
           if(!prove(move(f),depth+1))return false;
        }
        return true;
     }
     const V&x=plan.boundary[word],&c=plan.forced[word];
     int sides=0;bool values[2]={};
     for(int i=0;i<t;i++)if(pins>>i&1){
        sides|=1<<g.p[p[i]];values[c[i]]=true;
     }
     if(sides==3 && !relaxed)assert(num==2 && values[0]!=values[1]);
     bool freePair=relaxed && sides==3;
     Freedom vary;vary.build(g,plan,word);
     State base=g;base.z.erase(base.z.begin()+word);
     U labels=0;
     for(int h=0;h<t;h++)if(pins>>h&1){
        int v=p[h];
        if(labels>>v&1)continue;
        labels|=U(1)<<v;
        for(int i=0;i<t;i++){
          int u=p[i];
          if(u==v || g.p[v]!=g.p[u])continue;
          if(c[h]==x[i] && (c[i]<0 || c[i]==x[h]))continue;
          if(num==1 && (vary.swapOK[u] || vary.wire[u]!=vary.force[v]))continue;
          State f=base;int a=f.add(1-f.p[u]);f.edge(v,a);f.edge(u,a);
          auto r=omit(p,(1u<<h)+(1u<<i));
          r.push_back(a);f.z.push_back({move(r),b.bit^f.p[a]});
          if(!prove(move(f),depth+1))return false;
        }
        State f=base;int a=f.add(1-g.p[v]);f.edge(v,a);
        if(!split(f,omit(p,1u<<h),{a},b.bit^f.p[a],depth,word,
                  freePair?nullptr:&plan,1<<h,num==1?&vary:nullptr))return false;
     }
     for(int mode:{2,3}){
       for(int set=pins;set;set=(set-1)&pins){
         int k=popcount(unsigned(set));
         if(k<2 || (mode==2)!=(k==2))continue;
         State f=base;
         V rest=omit(p,set),add,idx;
         int s=b.bit;
         for(int i=0;i<t;i++)if((set>>i)&1){
            int u=p[i],a=f.add(1-f.p[u]);
            f.edge(u,a);add.push_back(a);s^=f.p[a];idx.push_back(i);
         }
         if(k==2 && freePair && f.p[add[0]]!=f.p[add[1]]){
            int i=idx[0],j=idx[1];
            bool adjustable=c[i]==c[j] || vary.force[p[i]]!=vary.force[p[j]];
            if(num!=2 || !adjustable){
               State d=f;d.edge(add[0],add[1]);
               V r=rest;r.insert(r.end(),add.begin(),add.end());
               d.z.push_back({move(r),s});
               if(!prove(move(d),depth+1))return false;
            }
         }
         if(!split(f,rest,add,s,depth,word,&plan,set,k==num?&vary:nullptr))return false;
       }
     }
     return true;
  }
  bool prove(State g,int depth=0){
     height=max(height,depth);
     if(depth>=72 || g.cnt()>62 || g.z.size()>18){why="size";return false;}
     if(!depth&&isSquareCover(g)){++colors;return true;}
     ++calls;if(ceiling && calls>ceiling){why="budget";return false;}
     if(!normal(g,depth))return true;
     explicitMax=max(explicitMax,g.cnt());
     if(g.cnt()>62){why="size";return false;}
     Plan p;bool relaxed=false;
     if(!advise(g,p,relaxed)){
        if(bridge(g)){++hard;return true;}
        if(taut(g)){++colors;return true;}
        why="no-plan";return false;
     }
     ++words;validate(g,p);
     if(all_of(p.masks.begin(),p.masks.end(),[](int x){return x==0;}))return true;
     string key=memoKey(g);
     if(certified.contains(key)){++hits;return true;}
     int r=suggest(g,p,depth);
     if(r>=0){
        if(!arbitrary(g,r/32,r%32,depth))return false;
     }else{
        for(int j=0;j<g.z.size();j++)if(p.masks[j] && !sensitive(g,p,relaxed,j,depth))return false;
     }
     certified.insert(move(key));return true;
  }
};
}

