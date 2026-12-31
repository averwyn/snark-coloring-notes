// SPDX-License-Identifier: MIT
namespace replay {
// Check every generator used to identify children. All nonterminals
// are fixed, the new pin labels are fixed and the mask plays no role.
// The other endpoint signature of a terminal is only a suggestion.
struct Group {
  struct Pair {int a,b;bool flip;};
  struct Part {Pair p[6];int count;};
  Part sets[6];
  int size=0;
  V rest;
  unordered_set<U> done;
  Group(const State&g,const V&list,const int cap[]){
     if(list.size()<5)return;
     int id[D]={};
     for(auto [a,b]:g.e){
        if(a<D && b==(a^1))continue;
        if(a<D)id[a]=b<D?-1:b+1;
        if(b<D)id[b]=a<D?-1:a+1;
     }
     for(auto [v,w]:g.flex){
        if(v<D)id[v]=-1;
        if(w<D)id[w]=-1;
     }
     for(int j=0;j<g.z.size();j++){
        auto& b=g.z[j];
        for(int a=0;a<b.v.size();a++)if(b.v[a]<D){
           id[b.v[a]]=90+2*j+(a==b.branch);
        }
     }
     bool eligible[D]={},use=false;
     for(int i=0;i<D;i+=2){
        int a=i,b=i+1;
        if(!cap[a] || !cap[b] || id[a]<0 || id[b]<0)continue;
        if(id[a]>id[b])swap(a,b);
        eligible[a]=eligible[b]=true;
        int j=0;
        for(;j<size;j++){
          auto rep=sets[j].p[0];
          if(g.p[a]==g.p[rep.a] && id[rep.a]==id[a] && id[rep.b]==id[b])break;
        }
        if(j==size){sets[size++].count=0;}
        auto &z=sets[j];z.p[z.count++]={a,b,id[a]==id[b]};
        use|=z.count>1 || id[a]==id[b];
     }
     if(!use){size=0;return;}
     for(int i:list)if(i>=D || !eligible[i])rest.push_back(i);
     auto verify=[&](int a,int b,int c=-1,int d=-1){
       auto image=[&](int v){
         if(v==a)return b;if(v==b)return a;if(v==c)return d;if(v==d)return c;
         return v;
       };
       for(int v:{a,b,c,d})if(v>=0){
         int x=image(v);
         assert(g.p[v]==g.p[x] && cap[v]==cap[x]);
         assert(image(v^1)==(x^1));
       }
       for(auto [x,y]:g.e)if(image(x)!=x || image(y)!=y)assert(adjacent(g,image(x),image(y)));
       for(auto [x,y]:g.flex)assert(x==image(x) && y==image(y));
       for(auto &w:g.z){
          if(w.branch>=0)assert(image(w.v[w.branch])==w.v[w.branch]);
          for(int v:{a,b,c,d})if(v>=0)assert(count(w.v.begin(),w.v.end(),v)==count(w.v.begin(),w.v.end(),image(v)));
       }
     };
     for(int j=0;j<size;j++){
        auto &z=sets[j];
        for(int k=0;k<z.count;k++){
          auto [a,b,flip]=z.p[k];
          if(flip)verify(a,b);
          if(k>0)verify(a,z.p[0].a,b,z.p[0].b);
        }
     }
  }
  bool redundant(int sigma,const int choose[]){
    if(!size)return false;
    U word=sigma;
    for(int v:rest)word=4*word+choose[v];
    for(int i=0;i<size;i++){
      auto &z=sets[i];
      int code[6];
      for(int j=0;j<z.count;j++){
         auto t=z.p[j];
         int a=choose[t.a],b=choose[t.b];
         if(t.flip && a>b)swap(a,b);
         code[j]=a*3+b;
      }
      sort(code,code+z.count);
      for(int j=0;j<z.count;j++)word=word*9+code[j];
    }
    return !done.insert(word).second;
  }
};
}

