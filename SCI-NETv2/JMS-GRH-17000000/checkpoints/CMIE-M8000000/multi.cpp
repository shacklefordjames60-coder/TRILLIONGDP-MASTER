// Reuse direct moment coefficients across degrees; exact interval signs.
#define main original_main
#include "direct.cpp"
#undef main
#include <memory>
vector<I> raw(const vector<Row>& a,int j,int n,int d){
 const auto &u=a[j][0],&v=a[j+1][0]; Z pn=1,pd=1,base=u.m*(2L*n+1);long E=u.e-v.e;vector<I> c(d+1);c[0]={S,S};
 for(int k=1;k<=d;k++){pn*=base;pd*=v.m*(2L*(n+k-1)+1);const auto &l=a[j+k][0],&h=a[j+k][1];
 c[k].l=rounded(pn*l.m,pd*a[j][1].m,B+k*E+l.e-a[j][1].e,false);
 c[k].h=rounded(pn*h.m,pd*u.m,B+k*E+h.e-u.e,true);}
 return c;
}
vector<I> shift(const vector<I>& c,int d){vector<I> z(d+1);for(int k=0;k<=d;k++){Z l=binom(d,k)*c[k].l,h=binom(d,k)*c[k].h;for(int j=0;j<=k;j++){long b=binom(k,j);if((k-j)%2){z[j].l-=b*h;z[j].h-=b*l;}else{z[j].l+=b*l;z[j].h+=b*h;}}}return z;}
double guess(const vector<Row>& a,int j,int n){auto u=a[j][0],v=a[j+1][0],w=a[j+2][0];double p=ldexp(u.m.get_d()*w.m.get_d()/(v.m.get_d()*v.m.get_d()),u.e+w.e-2*v.e)*(2.*n+1)/(2.*n+3);return sqrt(max(0.,1-p));}
int main(int argc,char**argv){
 if(argc!=9)return 1;
 auto A=readgrid(argv[1]),C=readgrid(argv[2]);int offset=stoi(argv[3]),start=stoi(argv[4]),end=stoi(argv[5]),boundary=stoi(argv[6]),D=stoi(argv[7]);string prefix=argv[8];bool replay=prefix[0]=='@';if(replay)prefix.erase(0,1);
 if(start<offset||end<start||D<2||D>18||A.size()!=C.size()||end>=offset+(int)A.size()-1)return 2;
 int limit=offset+A.size()-1;vector<vector<double>> xs(D+1);vector<ifstream> in(D+1);vector<ofstream> out(D+1);vector<int> pass(D+1),fail(D+1);
 for(int d=2;d<=D;d++){
  string path=prefix+"-d"+to_string(d)+".txt";
  if(replay){in[d].open(path);if(!in[d])return 3;}else{ifstream f("points"+to_string(d)+".txt");xs[d].resize(d+1);for(auto &v:xs[d])if(!(f>>v))return 4;out[d].open(path);if(!out[d])return 5;}
 }
 for(int n=start;n<=end;n++){
  int j=n-offset,hi=min(D,limit-n),lo=max(2,boundary+1-n);if(lo>hi)continue;
  auto a=raw(A,j,n,hi),b=raw(C,j,n,hi);double s=replay?0:guess(A,j,n);
  for(int d=lo;d<=hi;d++){
   vector<long> w(d+1);bool good=false;
   if(replay){int i;string token;if(!(in[d]>>i>>token)||i!=n)return 6;if(token=="FAIL"){fail[d]++;continue;}w[0]=stol(token);for(int k=1;k<=d;k++)if(!(in[d]>>w[k]))return 7;}
   else {for(int k=0;k<=d;k++)w[k]=lround(xs[d][k]*s*T);w.back()=min(w.back(),T);}
   good=verify(shift(a,d),w)&&verify(shift(b,d),w);
   if(replay&&!good){cerr<<"bad replay "<<d<<' '<<n<<'\n';return 8;}
   if(!replay){out[d]<<n;if(good)for(auto x:w)out[d]<<' '<<x;else out[d]<<" FAIL";out[d]<<'\n';}
   if(good)pass[d]++;else fail[d]++;
  }
 }
 for(int d=2;d<=D;d++){if(replay){string extra;if(in[d]>>extra)return 9;}int first=max(start,boundary+1-d),last=min(end,limit-d);if(pass[d]+fail[d]!=max(0,last-first+1))return 10;cout<<d<<' '<<first<<' '<<last<<' '<<pass[d]<<' '<<fail[d]<<'\n';}
}
