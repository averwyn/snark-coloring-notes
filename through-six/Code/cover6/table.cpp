// SPDX-License-Identifier: MIT
#include "local.hpp"
int main(){
  initrules();
  for(int s=0;s<2;s++)for(int code=0;code<216;code++)cout<<s<<" "<<code<<" "<<trirow[s][code]<<" "<<leafrow[s][code]<<"\n";
}
