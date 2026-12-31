// SPDX-License-Identifier: MIT
namespace replay {
using Patterns=vector<V>;
using Family=vector<Patterns>;
// Enumerate all partitions by brute force in lexicographic order. A
// closure pairs as many opposite positions as possible and then uses
// triples. The additional inequality is on two different closure edges.
Family families(const State &g,const Block &b) {
    int n=b.v.size();
    assert(3<=n && n<=6);
    V x,y;
    for(int i=0;i<n;i++)(g.p[b.v[i]]?x:y).push_back(i);
    if(y.size()>x.size())x.swap(y);
    set<Patterns> seen;
    Family result;
    int bound=1;
    for(int i=0;i<n;i++)bound*=3;
    do{
      Patterns list;
      for(int code=0;code<bound;code++){
        int p=code,top=-1;
        V a(n);bool ok=true;
        for(int&v:a){
          v=p%3;p/=3;
          if(v>top+1)ok=false;
          top=max(top,v);
        }
        if(!ok)continue;
        for(int i=0;i<y.size();i++)if(a[x[i]]!=a[y[i]])ok=false;
        for(int i=y.size();i<x.size();i+=3){
          int sum=0;for(int j=0;j<3;j++)sum|=1<<a[x[i+j]];
          if(sum!=7)ok=false;
        }
        if(ok)list.push_back(move(a));
      }
      for(int j=1;j<x.size();j++)for(int h=0;h<j;h++){
         Patterns r;
         for(auto&t:list)if(t[x[j]]!=t[x[h]])r.push_back(t);
         sort(r.begin(),r.end());assert(!r.empty());
         if(seen.insert(r).second)result.push_back(r);
      }
    }while(next_permutation(x.begin(),x.end()));
    return result;
}
bool coloring(const State&g,const Patterns&rows){
  // An edge or a link has one variable. Each distinct digit of a word
  // has its own variable. All distinct digits in one word must differ.
  vector<V> at(g.cnt());
  vector<V> conflict;
  int n=0;
  for(const Edges* e:{&g.e,&g.flex})for(auto [a,b]:*e){
     at[a].push_back(n);at[b].push_back(n++);
  }
  for(int j=0;j<rows.size();j++){
    auto &r=rows[j];V digit;
    for(int i=0;i<r.size();i++){
      if(r[i]>=digit.size()){assert(r[i]==digit.size());digit.push_back(n++);}
      at[g.z[j].v[i]].push_back(digit[r[i]]);
    }
    at.push_back(digit);
  }
  conflict.resize(n);
  for(auto &line:at)for(int i=0;i<line.size();i++)for(int j=0;j<i;j++){
      int a=line[i],b=line[j];
      if(a==b)return false;
      conflict[a].push_back(b);conflict[b].push_back(a);
  }
  V color(n);
  for(int j=0;j<3;j++)color[at[0][j]]=1<<j;
  auto f=[&](auto &&rec)->bool{
     int v=-1,opt=0,best=0;
     for(int i=0;i<n;i++){
        int allow=7;
        for(int u:conflict[i])allow&=~color[u];
        if(!allow || (color[i] && !(color[i]&allow)))return false;
        if(!color[i]){
           int score=500-100*popcount(unsigned(allow))+conflict[i].size();
           if(score>best)v=i,opt=allow,best=score;
        }
     }
     if(v<0)return true;
     for(int c:{1,2,4})if(c&opt){
        color[v]=c;
        if(rec(rec))return true;
        color[v]=0;
     }
     return false;
  };
  if(!f(f))return false;
  for(auto &line:at){
    int used=0;
    for(int i:line){assert(color[i]>0 && !(used&color[i]));used|=color[i];}
  }
  return true;
}
bool taut(const State&g){
  int budget=g.e.size()+g.flex.size();
  for(auto &b:g.z){
    if(b.v.size()>6)return false;
    budget+=b.v.size();
  }
  if(budget>64)return false;
  vector<Family> fam;
  long long n=1;
  for(auto &b:g.z){
     fam.push_back(families(g,b));n=min<long long>(5000,n*fam.back().size());
  }
  Patterns w;
  map<Patterns,bool> seen;
  V pick(fam.size());
  auto test=[&](auto&&rec,int j)->bool{
    if(j==fam.size()){
       auto [it,add]=seen.emplace(w,false);
       if(add)it->second=coloring(g,w);
       return it->second;
    }
    for(auto &row:fam[j][pick[j]]){
       w.push_back(row);
       bool good=rec(rec,j+1);
       w.pop_back();
       if(!good)return false;
    }
    return true;
  };
  for(int i=0;i<n;i++){
     int d=i;
     for(int j=0;j<pick.size();j++)pick[j]=d%fam[j].size(),d/=fam[j].size();
     if(test(test,0))return true;
  }
  return false;
}
}

