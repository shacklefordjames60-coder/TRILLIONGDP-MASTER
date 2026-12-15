#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <ctime>
using U=uint64_t;
U root(U x){U s=std::sqrt((long double)x);while((s+1)<=x/(s+1)) ++s;while(s>x/s)--s;return s;}
std::vector<unsigned> primes(unsigned n){std::vector<bool> v(n+1);std::vector<unsigned> r;for(unsigned i=2;i<=n;i++)if(!v[i]){r.push_back(i);if(i<=n/i)for(unsigned j=i*i;j<=n;j+=i)v[j]=true;}return r;}
U odd_count(U a,U b,const std::vector<unsigned>&p){
 U lo=(a+1)|1ULL;if(lo<3)lo=3;if(lo>b)return a<2&&b>=2;
 std::vector<unsigned char> comp((b-lo)/2+1,0);
 for(U q:p){if(q==2)continue;if(q>b/q)break;U m=std::max(q*q,((lo+q-1)/q)*q);if(!(m&1))m+=q;for(;m<=b;m+=2*q)comp[(m-lo)/2]=1;}
 return std::count(comp.begin(),comp.end(),0)+(a<2&&b>=2);
}
// Quotient-domain Eratosthenes: pi(x) from distinct floor(x/i) states.
U quotient(U x){
 U m=root(x);std::vector<U> l(m+1),h(m+1);
 for(U i=1;i<=m;i++){l[i]=i-1;h[i]=x/i-1;}
 for(U p=2;p<=m;p++) if(l[p]>l[p-1]){
 U sp=l[p-1],sq=p*p,mx=std::min(m,x/sq);
 for(U i=1;i<=mx;i++){U q=(x/i)/p;h[i]-=(q<=m?l[q]:h[i*p])-sp;}
 if(sq<=m)for(U i=m;;i--){l[i]-=l[i/p]-sp;if(i==sq)break;}
 }
 return h[1];
}
int main(int argc,char**argv){
 if(argc==3&&std::string(argv[1])=="count"){U x=std::stoull(argv[2]); if(x<2)return 0;std::cout<<quotient(x)<<"\n";return 0;}
 if(argc!=5)return 2;
 U a=std::stoull(argv[1]), b=std::stoull(argv[2]), block=std::stoull(argv[3]);std::time_t deadline=std::stoll(argv[4]);
 if(!block||b<=a||b>10000000000000ULL)return 2;
 auto p=primes(root(b));
 while(a<b&&std::time(nullptr)<deadline&&!std::ifstream("STOP")){
 U n=std::min(a+block,b), count=odd_count(a,n,p);
 std::cout<<a<<","<<n<<","<<count<<"\n"<<std::flush;if(!std::cout)return 3;a=n;
 }
}
