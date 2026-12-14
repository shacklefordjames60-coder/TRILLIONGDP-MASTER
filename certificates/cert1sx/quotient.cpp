#include <iostream>
#include <vector>
#include <cmath>
#include <cstdint>
using namespace std; using L=int64_t;
L root(L n){L r=sqrtl(n);while((r+1)*(r+1)<=n)++r;while(r*r>n)--r;return r;}
L count(L n){L r=root(n);vector<L> small(r+1),large(r+1); for(L i=1;i<=r;i++){small[i]=i-1;large[i]=n/i-1;}for(L p=2;p<=r;p++){if(small[p]==small[p-1])continue;L prev=small[p-1], lim=min(r,n/(p*p));for(L i=1;i<=lim;i++){L j=i*p;large[i]-=(j<=r?large[j]:small[n/j])-prev;}for(L j=r;j>=p*p;j--)small[j]-=small[j/p]-prev;}return large[1];}
int main(int argc,char**argv){if(argc==2){L n=stoll(argv[1]);cout<<n<<','<<count(n)<<'\n';return 0;}for(L n: {1000000000000LL,2000000000000LL,5000000000000LL,10000000000000LL,15000000000000LL,20000000000000LL})cout<<n<<','<<count(n)<<endl;}
