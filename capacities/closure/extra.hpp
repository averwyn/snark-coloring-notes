#include "frames.hpp"
struct ParseChild{
 string s;
 int j=0;
 void eat(char x){assert(j<s.size()&&s[j]==x);j++;}
 Pole parse(){
   if(s[j+1]=='('){
     char t=s[j++];eat('(');auto q=parse();
     if(t=='S'){
       eat(',');auto h=parse();eat(')');
       return {q.inner.mul(C).mul(h.inner),s,q.tait&&h.tait};
     }
     eat(')');
     if(t=='D')return {join(q.outer,C),s,q.tait};
     assert(t=='X');return {X(q.outer),s,q.tait};
   }
   auto k=s.find(':',j);
   assert(k!=string::npos);
   Seed g(s.substr(j,k-j));assert(g.m<=18);
   j=k+1;eat('0');
   return {g.matrix(),s,g.tait()};
 }
};
Pole framed(const string& label){
 assert(label[0]=='['&&label.back()==')');
 auto q=label.find("](");
 assert(q!=string::npos);
 string code=label.substr(1,q-1);
 ParseChild p{label.substr(q+2,label.size()-q-3)};
 Pole h=p.parse();
 assert(p.j==p.s.size());
 int m=code[0]-63;
 assert(m>=4&&m<=14&&m%2==0&&code.size()==1+(m*(m-1)/2+5)/6);
 unsigned a[24]={};
 int bit=0;
 for(int i=1;i<m;i++)for(int j=0;j<i;j++,bit++)if((code[bit/6+1]-63)&(32>>(bit%6))){
   a[i]|=1u<<j;a[j]|=1u<<i;
 }
 for(int i=0;i<m;i++){
   assert(popcount(a[i])==(i<4?2:3));
   for(int j=0;j<i;j++)if(a[i]>>j&1)assert(!(a[i]&a[j]));
 }
 for(int i=-1;i<m;i++)for(int v=0;v<=(i<0?0:i-1);v++){
   if(i>=0&&!(a[i]>>v&1))continue;
   unsigned todo=1,seen=1;
   while(todo){
     int u=countr_zero(todo);todo&=todo-1;unsigned t=a[u];
     if(i>=0){
       if(u==i)t^=1u<<v;
       if(u==v)t^=1u<<i;
       if(u<4)t|=1u<<(u^1);
     }
     todo|=t&~seen;seen|=t;
   }
   assert(popcount(seen)==m);
 }
 frames::Fragment g(m,a);
 int b=g.deg[2]++,c=g.deg[3]++;
 g.nbr[2][b]=3;g.nbr[3][c]=2;
 g.rev[2][b]=c;g.rev[3][c]=b;
 bool t=g.tait();
 g.deg[2]--;g.deg[3]--;
 g.enumerate_fast(t);
 frames::Frame f(g.rel,label,t);
 Mat r;
 for(auto [i,j,x,y]:f.trials)if(h.outer.test(frames::id(i),frames::id(j))){
    r.add(frames::id(x),frames::id(y));
    auto a=slot[frames::id(x)],b=slot[frames::id(y)];
    r.add(id[1-a.bit][3-a.d][a.a],id[1-b.bit][3-b.d][b.a]);
 }
 return {r,label,t&&h.tait};
}
void augment(const char*path){
 ifstream in(path);assert(in);
 int b,t;string w;
 int found=0;
 while(in>>b>>w>>t){
    Mat E;for(auto&x:E.w)assert(in>>x);
    assert(t==E.size());if(w[0]!='[')continue;
    auto v=framed(w);found++;
    assert(v.tait==b&&E.subset(v.outer)&&v.outer.subset(E));
    cerr<<"verified frame "<<v.name<<" "<<t<<endl;
    add({v.inner.transpose(),"R("+w+")",v.tait});
    add(move(v));
 }
 assert(found==5);
}
