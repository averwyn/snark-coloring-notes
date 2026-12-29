#define main corridor_main
#include "Corridor.cpp"
#undef main
T orbit(int i,int j,int k){
  T x;
  for(int b=0;b<8;b++){
    int p[3]={i,j,k};
    for(int a=0;a<3;a++)if((b>>a&1)&&(p[a]==5||p[a]==20))p[a]=flip[p[a]];
    x.set1(p[0],p[1],p[2]);
    x.set1(flip[p[0]],flip[p[1]],flip[p[2]]);
  }
  return x;
}
using Triple=array<int,3>;
void print3(Triple t){cout<<"("<<t[0]<<","<<t[1]<<","<<t[2]<<")";}
int main(){
 init();read_basis();generate();init_rungs();
 vector<R>all;
 for(auto&x:basis)if(x.g==0)all.push_back(x.a);
 vector<T> patterns;
 vector<Triple> labels;
 int high[]={0,5,10,15,21};
 for(int i:high)for(int j:high)for(int k:high){
    Triple t={i,j,k}, b=t;
    for(int &v:b)if(v!=5)v=flip[v];
    if(b<t)continue;
    patterns.push_back(orbit(i,j,k));labels.push_back(t);
 }
 assert(patterns.size()==63);
 Mask invalid[63]={};
 for(int q:{0,2,7}){
    U f=M.r[q]|M.r[flip[q]];
    auto p=extend_legs(A,0,{M*single(f)*M},false);
    auto h=extend_legs(p,1,all,true);
    auto C=extend_legs(h,2,all,true);
    for(auto&x:C)x.w.clear();
    close_under(C,false);
    pool D;for(auto&x:C)place(D,x,0);close_under(D,true);

    int z=0;
    for(auto &L : {&C,&D})for(auto&c:*L){
      Mask bad=0;
      for(int i=0;i<63;i++)if(!c.E.hits(patterns[i]))bad|=1ULL<<i;
      for(Mask v=bad;v;v&=v-1)invalid[countr_zero(v)]|=bad;
      z++;
    }
    cout<<"q "<<q<<" contexts "<<z<<endl;
 }

 int count=0;
 bool found=false;
 for(int i=0;i<63;i++){
   assert(invalid[i]>>i&1);
   for(int j=i+1;j<63;j++)if(!(invalid[i]>>j&1)){
     if(labels[i]==Triple{5,10,10}&&labels[j]==Triple{10,5,5})found=true;
     print3(labels[i]);cout<<" ";print3(labels[j]);cout<<endl;count++;
   }
 }
 assert(found&&count==41);
 cout<<"Sufficient pairs "<<count<<endl;
}
