// Implementation-diverse verifier: direct original-coordinate rational signs.
// No imports of previous direct.cpp or multi.cpp. GMP remains a shared backend.
#include <gmpxx.h>
#include <vector>
#include <array>
#include <fstream>
#include <iostream>
#include <string>
#include <stdexcept>
#include <algorithm>
#include <limits>
using Z=mpz_class;
using namespace std;
constexpr unsigned bits=384, wb=32; constexpr long T=1L<<wb;
struct Dy{Z m;long e;};struct Box{Z l,h;};using Row=array<Dy,2>;
long choose(int n,int k){long v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
vector<Row> grid(string p){ifstream f(p);int n;if(!(f>>n)||n<3||n>200000)throw runtime_error("bad grid size");vector<Row>a(n);for(auto&r:a){for(auto&e:r)if(!(f>>e.m>>e.e)||e.m<=0||e.e< -20000000||e.e>20000000)throw runtime_error("bad endpoint");Z x=r[0].m,y=r[1].m;long e=r[0].e-r[1].e;if(e>=0)x<<=e;else y<<=-e;if(x>y)throw runtime_error("reversed interval");}string t;if(f>>t)throw runtime_error("trailing grid data");return a;}
Z floorceil(Z a,Z b,long e,bool hi){if(e>=0)a<<=e;else b<<=-e;Z v;if(hi)mpz_cdiv_q(v.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());else mpz_fdiv_q(v.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return v;}
// Use gamma_(n+k)/gamma_n times a positive rational normalization pivot.
// Endpoint ratio powers are calculated exactly before the single outward rounding.
vector<Box> raw(const vector<Row>&J,int j,long n,int d){vector<Box>a(d+1);a[0].l=a[0].h=Z(1)<<bits;Z num=1,den=1;auto u=J[j][0],v=J[j+1][0];long de=u.e-v.e;for(int k=1;k<=d;k++){num*=u.m*(2*n+1);den*=v.m*(2*(n+k)-1);a[k].l=floorceil(num*J[j+k][0].m,den*J[j][1].m,bits+k*de+J[j+k][0].e-J[j][1].e,false);a[k].h=floorceil(num*J[j+k][1].m,den*u.m,bits+k*de+J[j+k][1].e-u.e,true);if(a[k].l<=0||a[k].h<a[k].l)throw runtime_error("bad coefficient");}return a;}
// Scale to one exact common denominator: 2^(bits+wb*d).
// Negative z=(w-T)/T reverses interval endpoints at each multiplication.
// No intermediate rounding and no binomial coordinate transformation.
bool signs(const vector<Box>&a,int d,const vector<long>&w){if(w.size()!=size_t(d+1)||w.back()>T||w.front()<-(1L<<61))return false;vector<Box>c(d+1);for(int k=0;k<=d;k++){c[k].l=a[k].l*choose(d,k);c[k].h=a[k].h*choose(d,k);c[k].l<<=wb*(d-k);c[k].h<<=wb*(d-k);}Z lo,hi,t;for(int i=0;i<=d;i++){if(i&&w[i]<=w[i-1])return false;long x=w[i]-T;lo=c[d].l;hi=c[d].h;for(int k=d-1;k>=0;k--){mpz_mul_si(t.get_mpz_t(),hi.get_mpz_t(),x);t+=c[k].l;mpz_mul_si(hi.get_mpz_t(),lo.get_mpz_t(),x);hi+=c[k].h;lo.swap(t);}if((d-i)%2?hi>=0:lo<=0)return false;}return true;}
struct Task{int d,l,h;string path;ifstream in;long good=0,bad=0;};
int main(int argc,char**argv){try{if(argc!=5)return 1;auto A=grid(argv[1]),B=grid(argv[2]);int offset=stoi(argv[3]);if(A.size()!=B.size()||offset<0)return 2;ifstream job(argv[4]);vector<Task>tasks;int d,l,h;string path;int L=2147483647,H=-1,D=0;while(job>>d>>l>>h>>path){if(d<2||d>18||l<offset||h<l||h+d-offset>=int(A.size()))return 3;Task t;t.d=d;t.l=l;t.h=h;t.path=path;t.in.open(path);if(!t.in)return 4;L=min(L,l);H=max(H,h);D=max(D,d);tasks.push_back(move(t));}if(tasks.empty())return 5;
 for(int n=L;n<=H;n++){int maxd=0;for(auto&t:tasks)if(t.l<=n&&n<=t.h)maxd=max(maxd,t.d);if(!maxd)continue;auto a=raw(A,n-offset,n,maxd),b=raw(B,n-offset,n,maxd);for(auto&t:tasks){if(n<t.l||n>t.h)continue;int idx;string v;if(!(t.in>>idx>>v)||idx!=n)return 6;if(v=="FAIL"){t.bad++;continue;}vector<long>w(t.d+1);w[0]=stol(v);for(int i=1;i<=t.d;i++)if(!(t.in>>w[i]))return 7;if(!signs(a,t.d,w)||!signs(b,t.d,w)){cerr<<"REJECT "<<t.d<<' '<<n<<'\n';return 8;}t.good++;}}
 for(auto&t:tasks){string v;if(t.in>>v)return 9;if(t.good+t.bad!=t.h-t.l+1)return 10;cout<<t.d<<' '<<t.l<<' '<<t.h<<' '<<t.good<<' '<<t.bad<<'\n';}return 0;
 }catch(exception&e){cerr<<e.what()<<'\n';return 11;}}
