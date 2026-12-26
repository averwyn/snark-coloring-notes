#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <vector>
#include <set>
#include <tuple>
#include <fstream>
#include <sstream>
#include <string>
using namespace std;
constexpr int k=5,n=4*k+2;
using U=unsigned int;
struct Mat{
  U w[n]{};
  Mat mul(const Mat&b)const{
    Mat r;for(int i=0;i<n;i++)for(U m=w[i];m;m&=m-1)r.w[i]|=b.w[countr_zero(m)];
    return r;
  }
  Mat transpose()const{
    Mat r;for(int i=0;i<n;i++)for(U m=w[i];m;m&=m-1)r.w[countr_zero(m)]|=1U<<i;return r;
  }
  bool subset(const Mat&r)const{
    for(int i=0;i<n;i++)if(w[i]&~r.w[i])return false;return true;
  }
  bool test(int i,int j)const{return w[i]>>j&1;}
  void add(int i,int j){w[i]|=1u<<j;}
  int size()const{int a=0;for(U s:w)a+=popcount(s);return a;}
};
Mat C;
struct S{int bit,d,a;};
S slot[n];int id[2][4][k]={};
vector<array<int,3>> words;
void init(){
  int j=0;
  for(int b=0;b<=1;b++)for(int d=b;d<=b+2;d++)for(int a=0;a<(d%3?k:1);a++){
    slot[j]={b,d,a};id[b][d][a]=j++;
  }assert(j==n);
  for(int u=0;u<n;u++)for(int v=0;v<n;v++){
    auto [a,x,p]=slot[u];auto [b,y,q]=slot[v];
    if(a==b&&x!=y&&(!(x%3&&y%3)||p+q>=k))C.add(u,v);
  }
  for(int u=0;u<n;u++)for(int v=0;v<n;v++)for(int w=0;w<n;w++){
    auto [a,x,p]=slot[u];auto [b,y,q]=slot[v];auto [c,z,r]=slot[w];
    if(x==y&&y==z&&a+b+c==x&&(!(x%3)||(p+q+r==k-1&&min({p,q,r})==0)))words.push_back({u,v,w});
  }
  assert(words.size()==74);
}
struct Pole{
  Mat inner,outer;
  string name;
  bool tait;
  Pole(const Mat&i,string n,bool t):inner(i),outer(C.mul(i).mul(C)),name(n),tait(t){}
};
vector<Pole> ps;
bool add(Pole&&p){
  for(auto&q:ps)if(p.tait==q.tait&&q.outer.subset(p.outer))return false;
  for(int i=0;i<(int)ps.size();i++)if(p.tait==ps[i].tait&&p.outer.subset(ps[i].outer)){
    ps[i]=ps.back();ps.pop_back();i--;
  }
  ps.push_back(p);return true;
}
Mat join(const Mat&a,const Mat&b){
  Mat z;
  for(auto [x,y,s]:words)for(auto [u,v,t]:words)
    if(a.test(x,u)&&b.test(y,v))z.add(s,t);
  return z;
}
U allow[n][n];
void initX(){
  for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(auto [a,b,c]:words)if(C.test(x,a)&&C.test(y,b))allow[x][y]|=1u<<c;
}
Mat X(const Mat&A){
  Mat r;
  for(auto [x,u,v]:words)for(auto [y,p,q]:words)if(A.test(x,y))
    for(U w=allow[u][p];w;w&=w-1)r.w[countr_zero(w)]|=allow[v][q];
  return r;
}

#ifdef NDEBUG
#error Assertions are necessary.
#endif
struct Seed{
    int m;
    U adj[20]={};
    int deg[20]={},nb[20][3]={},pos[20][3]={};
    vector<pair<int,int>> edges;
    explicit Seed(const string&w){
        m=int(w.at(0))-63;
        assert(m>=4 && m<=18 && m%2==0);
        assert(int(w.size())==1+(m*(m-1)/2+5)/6);
        for(auto c:w)assert(63<=c&&c<=126);
        int bit=0;
        for(int i=1;i<m;i++)for(int j=0;j<i;j++,bit++){
            if((w[1+bit/6]-63)&(32>>(bit%6))){
                int a=deg[i]++,b=deg[j]++;
                assert(a<3&&b<3);
                nb[i][a]=j;nb[j][b]=i;pos[i][a]=b;pos[j][b]=a;
                adj[i]|=1u<<j;adj[j]|=1u<<i;
                edges.emplace_back(i,j);
            }
        }
        for(int i=0;i<m;i++)assert(deg[i]==(i<2?2:3));
        for(auto [i,j]:edges)assert(!(adj[i]&adj[j]));
        // Connected after deleting any internal edge and adding
        // a virtual connection of the two terminals.
        auto connected=[&](){
            U seen=1u,queue=1u;
            while(queue){
                int v=countr_zero(queue);queue&=queue-1;
                queue|=adj[v]&~seen;seen|=adj[v];
            }
            return seen==(1u<<m)-1;
        };
        assert(connected());
        for(auto [i,j]:edges){
            adj[i]^=1u<<j;adj[j]^=1u<<i;
            U a=adj[0],b=adj[1];adj[0]|=2;adj[1]|=1;
            assert(connected());
            adj[0]=a;adj[1]=b;
            adj[i]^=1u<<j;adj[j]^=1u<<i;
        }
    }
    int taken[20]={};
    bool tait(unsigned at=0){
        if(at==edges.size())return true;
        auto [u,v]=edges[at];
        for(int j=1;j<=4;j*=2){
            if((taken[u]|taken[v])&j)continue;
            taken[u]|=j;taken[v]|=j;
            bool ok=tait(at+1);
            taken[u]^=j;taken[v]^=j;
            if(ok)return true;
            if(at==0)break;
        }
        return false;
    }
    Mat r;
    using D=array<unsigned,20>;
    static int wt(int x){return popcount(unsigned(x));}
    void search(D dom,U active){
        while(active){
            int v=countr_zero(active);active&=active-1;
            for(int i=0;i<deg[v];i++){
                int u=nb[v][i],j=pos[v][i];U allowed=0;
                for(U a=dom[v];a;a&=a-1){
                    int x=countr_zero(a);
                    for(U b=dom[u]&~allowed;b;b&=b-1){
                        int y=countr_zero(b);
                        if(wt(x)!=wt(y)&&((x>>i)&1)==((y>>j)&1))allowed|=1u<<y;
                    }
                }
                if(!allowed)return;
                if(dom[u]!=allowed)dom[u]=allowed,active|=1u<<u;
            }
        }
        int best=-1,minimum=9;U mixed=0;
        for(int i=0;i<m;i++){
            int cnt=popcount(dom[i]);
            if(cnt>1&&cnt<minimum)best=i,minimum=cnt;
            if(!(dom[i]&129))mixed|=1u<<i;
        }
        int label[20]={},lim[20]={};
        U left=mixed;
        while(left){
            int start=countr_zero(left);U part=1u<<start,todo=part;
            int twice=0;
            while(todo){
                int v=countr_zero(todo);todo&=todo-1;
                U z=adj[v]&mixed;int d=popcount(z);
                if(d>2)return;
                twice+=d;
                todo|=z&~part;part|=z;
            }
            int size=popcount(part);
            if(size>k||twice!=2*(size-1))return;
            left^=part;
            for(U q=part;q;q&=q-1){
                int i=countr_zero(q);
                if(popcount(adj[i]&mixed)<=1)lim[i]=k-size;
                label[i]=1+start;
            }
        }
        if(best>=0){
            for(U a=dom[best];a;a&=a-1){
                dom[best]=a&-a;search(dom,1u<<best);
            }
            return;
        }
        auto at=[&](int v,int budget,int flip){
            int x=countr_zero(dom[v])^flip;
            return id[x>>2][wt(x)][budget];
        };
        for(int flip:{0,7}){
            if(label[0]&&label[0]==label[1]&&lim[0]&&lim[1]){
                assert(lim[0]==lim[1]);
                for(int h=0;h<=lim[0];h++)r.add(at(0,h,flip),at(1,lim[1]-h,flip));
            }else r.add(at(0,lim[0],flip),at(1,lim[1],flip));
        }
    }
    Mat matrix(){
        D base;base.fill(255);base[0]=15;search(base,(1u<<m)-1);
        return r;
    }
};
bool covered(const Mat& outer,bool proper){
    for(auto&p:ps)if(p.tait==proper&&p.outer.subset(outer))return true;
    return false;
}
int main(int argc,char**argv){
  assert(argc==2);
  init();initX();
  ifstream in(argv[1]);assert(in);
  string line;int count=0;
  vector<Pole> base;
  while(getline(in,line)){
    istringstream s(line);string name;int t,h;
    assert(s>>t>>name>>h);
    auto at=name.size()-2;
    assert(name[at]==':'&&(name.back()=='1'||name.back()=='0'));
    Seed f(name.substr(0,at));
    assert(t==int(f.tait()));
    Mat r=f.matrix();
    if(name.back()=='1')r=r.transpose();
    base.emplace_back(r,name,bool(t));
    base.emplace_back(r.transpose(),name+"*",bool(t));
    add({r,name,bool(t)});
    add({r.transpose(),name+"*",bool(t)});
    ++count;
  }
  assert(count==109);
  cerr<<"seed "<<ps.size()<<endl;
  set<pair<string,string>> seen;
  for(int rep=0;rep<20;rep++){
    auto p=ps;int inc=0;
    for(auto&a:p){
      inc+=add({X(a.outer),"X("+a.name+")",a.tait});
      inc+=add({join(a.outer,C),"D("+a.name+")",a.tait});
      for(auto&b:p){
        if(!seen.emplace(a.name,b.name).second)continue;
        auto z=a.inner.mul(C).mul(b.inner);
        if(!(a.tait&&b.tait)){
          bool ok=false;
          for(int j=0;j<n;j++)if((z.w[j]&C.w[j]))ok=true;
          if(!ok){cerr<<"BAD "<<a.name<<" "<<b.name<<endl;return 2;}
        }
        inc+=add({z,"S("+a.name+","+b.name+")",a.tait&&b.tait});
        if(a.name<=b.name)inc+=add({join(a.outer,b.outer),"P("+a.name+","+b.name+")",a.tait&&b.tait});
      }
    }
    cerr<<"round "<<rep+1<<" new "<<inc<<" total "<<ps.size()<<endl;
    if(!inc)break;
  }
  assert(ps.size()==77);
  for(auto&a:base)assert(covered(a.outer,a.tait));
  for(auto&a:ps){
    assert(covered(a.outer.transpose(),a.tait));
    assert(covered(C.mul(X(a.outer)).mul(C),a.tait));
    assert(covered(C.mul(join(a.outer,C)).mul(C),a.tait));
    for(auto&b:ps){
      auto s=a.inner.mul(C).mul(b.inner);
      bool flag=a.tait&&b.tait;
      if(!flag){
        bool closes=false;
        for(int i=0;i<n;i++)if(s.w[i]&C.w[i])closes=true;
        assert(closes);
      }
      assert(covered(C.mul(s).mul(C),flag));
      assert(covered(C.mul(join(a.outer,b.outer)).mul(C),flag));
    }
  }
  cerr<<"All seed, serial, parallel, square, direct-parallel, reverse and two-pole ring checks passed."<<endl;
  for(auto&a:ps){
    cout<<a.tait<<" "<<a.name<<" "<<a.outer.size();for(U z:a.outer.w)cout<<" "<<z;cout<<endl;
  }
}
