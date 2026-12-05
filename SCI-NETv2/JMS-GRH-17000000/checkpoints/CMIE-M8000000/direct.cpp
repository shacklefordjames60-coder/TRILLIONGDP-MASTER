// Exact integer interval coefficient and Horner verifier, GMP.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cmath>
#include <fstream>
#include <array>
#include <algorithm>
using namespace std;
using Z=mpz_class;
const int B=384,W=32;
const Z S=Z(1)<<B;
const long T=1L<<W;
struct End{Z m; long e;};
struct I{Z l,h;};
using Row=array<End,2>;
long binom(int d,int k){long x=1;for(int i=1;i<=k;i++)x=x*(d-i+1)/i;return x;}
vector<Row> readgrid(const char* path){ifstream f(path);int n;if(!(f>>n)||n<3||n>1000000)throw runtime_error("grid count");vector<Row> a(n);for(auto &r:a){for(auto &v:r)if(!(f>>v.m>>v.e)||v.m<=0||v.e< -10000000||v.e>10000000)throw runtime_error("grid");Z l=r[0].m,h=r[1].m;if(r[0].e>r[1].e)l<<=r[0].e-r[1].e;else h<<=r[1].e-r[0].e;if(l>h)throw runtime_error("interval ordering");}string extra;if(f>>extra)throw runtime_error("trailing data");return a;}
Z rounded(Z a,Z b,long e,bool up){if(e>=0)a<<=e;else b<<=-e;Z z;if(up)mpz_cdiv_q(z.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());else mpz_fdiv_q(z.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return z;}
vector<I> coeff(const vector<Row>& a,int n,int d){
 // Choose a positive rational pivot using lower endpoints:
 // actual r=(8/(2n+1))*J_(n+1).lower/J_n.lower.
 // gamma_(n+k)/(gamma_n*r^k)=(J_(n+k)/J_n)*(J_n.lower/J_(n+1).lower)^k*(2n+1)^k/prod(2n+2i+1).
 const auto &u=a[n][0],&v=a[n+1][0]; Z pn=1,pd=1, base=u.m*(2L*n+1);long E=u.e-v.e;vector<I> c(d+1),z(d+1);c[0]={S,S};
 for(int k=1;k<=d;k++){pn*=base;pd*=v.m*(2L*(n+k-1)+1);const auto &l=a[n+k][0],&h=a[n+k][1];long b=binom(d,k);
 c[k].l=rounded(pn*l.m*b,pd*a[n][1].m,B+k*E+l.e-a[n][1].e,false);
 c[k].h=rounded(pn*h.m*b,pd*u.m,B+k*E+h.e-u.e,true);}
 for(int j=0;j<=d;j++)for(int k=j;k<=d;k++){long b=binom(k,j);if((k-j)%2){z[j].l-=b*c[k].h;z[j].h-=b*c[k].l;}else{z[j].l+=b*c[k].l;z[j].h+=b*c[k].h;}}
 return z;
}
int sign(const vector<I>&c,long x){Z a=0,b=0,p,q;for(int j=(int)c.size()-1;j>=0;j--){p=(x<0?b:a)*x;q=(x<0?a:b)*x;mpz_fdiv_q_2exp(a.get_mpz_t(),p.get_mpz_t(),W);mpz_cdiv_q_2exp(b.get_mpz_t(),q.get_mpz_t(),W);a+=c[j].l;b+=c[j].h;}return a>0?1:b<0?-1:0;}
bool verify(const vector<I>&c,const vector<long>&w){int d=c.size()-1;if(w.size()!=c.size()||w.back()>T||c.back().l<=0)return false;for(int i=0;i<=d;i++){if(i&&w[i]<=w[i-1])return false;if(sign(c,w[i])!=((d-i)%2?-1:1))return false;}return true;}
double gap(const vector<Row>& a,int n){auto u=a[n][0],v=a[n+1][0],w=a[n+2][0];double p=ldexp(u.m.get_d()*w.m.get_d()/(v.m.get_d()*v.m.get_d()),u.e+w.e-2*v.e)*(2.*n+1)/(2.*n+3);return sqrt(max(0.,1-p));}
int main(int argc,char**argv){
 if(argc!=6&&argc!=7)return 1;
 auto A=readgrid(argv[1]),C=readgrid(argv[2]);int d=stoi(argv[3]),start=stoi(argv[4]),end=stoi(argv[5]);
 if(d<2||d>30||start<0||end<start||end+d>=int(min(A.size(),C.size())))return 2;
 if(argc==7){ // Replay exact saved witnesses; no floating-point proposal.
  ifstream f(argv[6]);int passed=0,skipped=0;
  for(int n=start;n<=end;n++){int i;string token;if(!(f>>i>>token)||i!=n)return 4;
   if(token=="FAIL"){skipped++;continue;}
   vector<long> w(d+1);w[0]=stol(token);for(int j=1;j<=d;j++)if(!(f>>w[j]))return 5;
   if(!verify(coeff(A,n,d),w)||!verify(coeff(C,n,d),w)){cerr<<"replay failure at "<<d<<","<<n<<"\n";return 6;}passed++;
  }
  string extra;if(f>>extra)return 7;cout<<d<<" "<<start<<" "<<end<<" "<<passed<<" "<<skipped<<"\n";return 0;
 }
 vector<double> xs(d+1);for(auto &x:xs)if(!(cin>>x))return 3;int passed=0;
 for(int n=start;n<=end;n++){auto a=coeff(A,n,d),b=coeff(C,n,d);double s=gap(A,n);vector<long> w;for(auto x:xs)w.push_back(lround(x*s*T));w.back()=min(w.back(),T);
  if(verify(a,w)&&verify(b,w)){cout<<n;for(auto x:w)cout<<' '<<x;cout<<'\n';passed++;}else cout<<n<<" FAIL\n";}
 cerr<<"degree "<<d<<" "<<start<<".."<<end<<" pass "<<passed<<"/"<<end-start+1<<"\n";
}
