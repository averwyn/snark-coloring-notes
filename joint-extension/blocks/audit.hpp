// Cross-check the complete set of labelled kernels. The root is fixed at 0
// and its two distinct neighbours at 1 and 2. No discovery-order pruning.
#pragma once
#include <array>
#include <cstdint>
#include <numeric>
#include <set>
namespace audit {
using Key=std::uint64_t;
using Mat=std::array<std::array<int,9>,9>;
static std::set<Key> orbit;
static std::set<Key> seen;
static int classes=0;
static Key pack(const Mat &a,int n) {
  Key x=0;  // 36 ternary digits fit in uint64_t.
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
    assert(0<=a[i][j]&&a[i][j]<=2);
    x=3*x+a[i][j];
  }
  return x;
}
static bool passes_cuts(const Mat &a,int n) {
  // Enumerate every cut with 0 on the outside.
  for(int mask=2;mask<(1<<n);mask+=2) {
    int cross=0;
    for(int i=1;i<n&&cross<2;i++)if((mask>>i)&1)
      for(int j=0;j<n;j++)if(!((mask>>j)&1))cross+=a[i][j];
    if(cross<2)return false;
  }
  return true;
}
static void record(int n, int g[][9], long long tested) {
  Mat a{};
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=g[i][j];
  assert(a[0][1]==1 && a[0][2]==1 && passes_cuts(a,n));
  // Inclusion-exclusion on the triangles of the underlying simple graph.
  // A single edge has 3 choices, 1 of them direct. A parallel pair
  // has 5 unordered choices, 2 of them containing a direct edge.
  std::vector<unsigned> triangles;
  int nonzero=0, doubled=0;
  int idx[9][9]{};
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i][j]) {
    idx[i][j]=1<<nonzero++;
    if(a[i][j]==2)doubled|=idx[i][j];
  }
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)
    if(a[i][j]&&a[j][k]&&a[i][k])
      triangles.push_back(idx[i][j]|idx[j][k]|idx[i][k]);
  long long count=0;
  for(unsigned m=0;m<(1u<<triangles.size());m++){
    unsigned forced=0;
    for(unsigned i=0;i<triangles.size();i++)if((m>>i)&1)forced|=triangles[i];
    long long prod=(std::popcount(m)%2)?-1:1;
    for(int bit=1;bit<(1<<nonzero);bit*=2)
      prod*=((doubled&bit)?((forced&bit)?2:5):((forced&bit)?1:3));
    count+=prod;
  }
  if(!doubled && triangles.empty())--count;
  assert(count==tested);
  if(!orbit.contains(pack(a,n)))++classes;
  std::array<int,9> p{};
  std::iota(p.begin(),p.end(),0);
  for(int r=0;r<2;r++){
    do {
      Mat b{};
      for(int i=0;i<n;i++)for(int j=0;j<n;j++)b[i][j]=a[p[i]][p[j]];
      orbit.insert(pack(b,n));
    } while(std::next_permutation(p.begin()+3,p.begin()+n));
    std::swap(p[1],p[2]);
  }
}
static void compare(int n) {
  Mat a{};
  a[0][1]=a[1][0]=a[0][2]=a[2][0]=1;
  int left[9]={0,2,2,3,3,3,3,3,3};
  // Fill the upper triangle by entry multiplicities, using only residual
  // degrees. No choice depends on the ordering used by the main search.
  auto gen=[&](auto&& self,int i,int j)->void{
    if(i==n){
      if(passes_cuts(a,n))seen.insert(pack(a,n));
      return;
    }
    if(!left[i]){self(self,i+1,i+2);return;}
    if(j>=n)return;
    int lim=std::min({2,left[i],left[j]});
    for(int mult=0;mult<=lim;mult++){
      a[i][j]=a[j][i]=mult;
      left[i]-=mult;left[j]-=mult;
      self(self,i,j+1);
      left[j]+=mult;left[i]+=mult;
    }
    a[i][j]=a[j][i]=0;
  };
  gen(gen,1,2);
  assert(seen==orbit && !seen.empty());
  std::cout<<"Cross-check b="<<n-1<<" rooted isomorphism classes "<<classes
           <<", labelled with root neighbours fixed "<<seen.size()<<std::endl;
  orbit.clear();seen.clear();classes=0;
}
}
