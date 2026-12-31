// SPDX-License-Identifier: MIT
namespace replay {
// Compute (bit, forbidden exterior sum) lists directly on the four
// representatives from SmallPorts. No formula for either table is assumed.
struct Relations {
  bool link[3][36]={};
  bool tri[2][216]={},arm[2][3][216]={};
  // In p, repetitions mean several missing incidences at one vertex.
  static void tabulate(const vector<E>& e,const V&p,bool* row){
    int n=0;
    for(auto [u,v]:e)n=max(n,max(u,v)+1);
    V size(n);
    for(auto [u,v]:e){size[u]++;size[v]++;}
    for(int u:p)size[u]++;
    for(int d:size)assert(d==3);
    const int t=p.size();
    V s(n);
    for(int w=0;w<(1<<e.size());++w){
      fill(s.begin(),s.end(),0);
      int h=0;
      for(auto [u,v]:e){
        int b=w>>(h++)&1;
        s[u]+=b;s[v]+=b;
      }
      for(int x=0;x<(1<<t);x++){
        for(int j=0;j<t;j++)s[p[j]]+=x>>j&1;
        bool ok=true;
        for(auto [u,v]:e)ok &= s[u]!=s[v];
        if(ok){
          auto go=[&](auto&&rec,int j,int code)->void{
            if(j<0){row[code]=true;return;}
            int bit=x>>j&1;
            for(int r=0;r<3;r++)if(bit+r!=s[p[j]])rec(rec,j-1,6*code+3*bit+r);
          };
          go(go,t-1,0);
        }
        for(int j=0;j<t;j++)s[p[j]]-=x>>j&1;
      }
    }
  }
  void init(){
    vector<E> a,b,c,d;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
      if(i||j)b.emplace_back(i,3+j);
      if(j<2)c.emplace_back(i,3+j);
    }
    for(int i=0;i<4;i++)for(int j=0;j<3;j++)if(i!=j)d.emplace_back(i,4+j);
    a=b;a.insert(a.end(),{{0,6},{6,7},{7,3}});
    tabulate(a,{6,7},link[1]);tabulate(b,{0,3},link[2]);
    for(int i=0;i<36;i++)link[0][i]=link[1][i]&&link[2][i];
    tabulate(c,{0,1,2},tri[0]);tabulate(d,{0,1,2},tri[1]);
    for(int s=0;s<2;s++)for(int i=0;i<3;i++){
      auto edges=s?b:a;
      int v=s?6:8;edges.emplace_back(v,s?0:6);
      V pos(3,v);
      pos[i]=s?3:7;
      tabulate(edges,pos,arm[s][i]);
    }
  }
} rel;

bool adjacent(const State&g,int u,int v){
   for(auto [x,y]:g.e)if((u==x && v==y)||(u==y && v==x))return true;
   return false;
}
// Check ALL incidence bits, recompute forced contacts and any remaining
// shared-contact obligations, independently of the advice masks.
void validate(const State&g,Plan&r){
   const int n=g.p.size(),m=g.z.size();
   assert(r.words.size()==n && r.orient>=0 && r.masks.size()==m);
   auto hint=r.masks;
   r.boundary.assign(m,{});
   r.forced.assign(m,{});
   int d[64]={},next[64]={};
   for(int i=0;i<n;i++){
     int s=r.words.at(i);
     assert((s&7)==s);
     d[i]=(s&1)+(s>>1&1)+(s>>2&1);
   }
   auto bit=[&](int v){
      assert(next[v]<3);
      return r.words[v]>>(next[v]++)&1;
   };
   for(auto [v,w]:g.e){
      int a=bit(v),b=bit(w);
      assert(a==b && d[v]!=d[w]);
   }
   for(int j=0;j<g.flex.size();j++){
      auto [v,w]=g.flex[j];
      int c=bit(v),t=bit(w),z=g.type[j];
      assert(z>=0 && z<=2);
      assert(rel.link[z][(c*2+d[v])+6*(t*2+d[w])]);
   }
   for(int j=0;j<m;j++){
     const Block&B=g.z[j];
     const V &p=B.v;
     int t=p.size();
     int target=B.bit,flip=(r.orient>>j)&1,mask=0;
     if(t==3){
        int mult=1,a=0,s=B.bit^(g.p[p[0]]^1);
        for(int v:p){a+=mult*(bit(v)*2+d[v]);mult*=6;}
        if(B.branch<0){
           assert(rel.tri[s][a]);
           for(int h=0;h<3;h++){
             int u=p[(h+1)%3],v=p[(h+2)%3],w=p[h];
             if(u==v||adjacent(g,u,v))continue;
             // Unless w also meets u or v, the hidden two-position
             // piece behind a shared contact can be reduced to an edge.
             if(w!=v && w!=u && !adjacent(g,w,u) && !adjacent(g,w,v))continue;
             if(!rel.arm[s][h][a])mask|=1<<h;
           }
        }else{
           assert(B.branch<3);
           assert(rel.arm[s][B.branch][a]);
        }
     }else{
        assert(t>=4 && t<=24 && B.branch<0);
        for(int h=0;h<t;h++){
          int v=p[h],c=bit(v),par=(g.p[v]^1)^flip;
          r.boundary[j].push_back(c);
          target^=c^flip;
          int required=-1;
          if(d[v]%2==par){
             int opt=0;
             for(int x:{0,1})for(int y:{0,1})if((c+x+y)%2==par && c+x+y!=d[v]){
                assert(x==y);required=x;++opt;
             }
             assert(opt==1);
             mask|=1<<h;
          }
          r.forced[j].push_back(required);
        }
        assert(target==0 && popcount(unsigned(mask))<=8);
     }
     assert(hint[j]==mask);
     r.masks[j]=mask;
   }
   for(int v=0;v<n;v++)assert(next[v]==3);
}
}

