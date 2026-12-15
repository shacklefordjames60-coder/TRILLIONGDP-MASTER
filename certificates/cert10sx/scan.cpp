#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
using namespace std; using L=int64_t; using I=__int128_t;
constexpr L S=1000000000000LL, STEP=1000000, START=41000000000LL, END=42000000000LL; constexpr int J=16,G=16384,C=4;
void ck(bool b){if(!b){cerr<<"CHECK FAILED\n";exit(1);}}
string dec(I x){if(!x)return "0";bool neg=x<0;if(neg)x=-x;string s;while(x){s+=char('0'+x%10);x/=10;}if(neg)s+='-';reverse(s.begin(),s.end());return s;}
using P=pair<L,L>; I ceildiv(I x,I y){return (x+y-1)/y;}
P unit(L a,L b){ck(b<=a&&a<=2*b);I lo=I(S)*(a-b)/(a+b),hi=ceildiv(I(S)*(a-b),a+b);I l2=lo*lo/S,h2=ceildiv(hi*hi,S),l=0,u=0;for(int j=0;j<J;j++){l+=2*lo/(2*j+1);u+=ceildiv(2*hi,2*j+1);lo=lo*l2/S;hi=ceildiv(hi*h2,S);}return {L(l),L(u+1)};}
array<P,G> anchor; P ln2;
P lg(L p){int k=63-__builtin_clzll(p);L b=L(1)<<k,a=p*G;L j=a/b-G;L d=(G+j)*b;L l=I(2)*S*(a-d)/(a+d);return {k*ln2.first+anchor[j].first+l,k*ln2.second+anchor[j].second+l+2};}
struct Env{I lo=0,hi=0,mn=0,mx=0; void observe(I x){mn=min(mn,lo-x);mx=max(mx,hi-x);}void add(L l,L u,int v=1){if(v>0){lo+=l;hi+=u;}if(v<0){lo-=u;hi-=l;}}};
int main(int argc,char**argv){ck(argc==3);L begin=stoll(argv[1]),end=stoll(argv[2]);ck(begin>=START&&end<=END&&begin<end&&begin%STEP==0&&end%STEP==0);I pow3=1;for(int i=0;i<2*J+1;i++)pow3*=3;ck(I(18)*S<8*(2*J+1)*pow3);ck(I(2)*S< I(3)*(2*G)*(2*G)*(2*G)-3*(2*G));ln2=unit(2,1);for(int j=0;j<G;j++)anchor[j]=unit(G+j,G);
 int limit=204939;ck(L(limit)*limit<=END&&L(limit+1)*(limit+1)>END);vector<uint8_t> small(limit+1,1);small[0]=small[1]=0;for(int p=2;L(p)*p<=limit;p++)if(small[p])for(int n=p*p;n<=limit;n+=p)small[n]=0;vector<int> base,base2;for(int p=2;p<=limit;p++){bool ok=true;for(int q:base){if(L(q)*q>p)break;if(p%q==0){ok=false;break;}}if(ok)base.push_back(p);if(small[p])base2.push_back(p);ck(ok==bool(small[p]));}
 vector<pair<L,int>> powers;for(int p:base)for(L q=L(p)*p;q<=END;){if(q>begin&&q<=end)powers.emplace_back(q,p);if(q>END/p)break;q*=p;}sort(powers.begin(),powers.end());size_t ip=0;const int mod[C]={3,4,8,8};const int tab[C][8]={{0,1,-1},{0,1,0,-1},{0,1,0,-1,0,-1,0,1},{0,1,0,1,0,-1,0,-1}};for(int c=0;c<C;c++)for(int a=0;a<mod[c];a++)for(int b=0;b<mod[c];b++)ck(tab[c][a*b%mod[c]]==tab[c][a]*tab[c][b]);
 for(L a=begin;a<end;a+=STEP){L b=a+STEP,odd=a+1;vector<uint8_t> g(STEP/2,1);for(int p:base2){if(p==2)continue;if(L(p)*p>b)break;L start=max(L(p)*p,((odd+p-1)/p)*p);if(!(start&1))start+=p;for(L n=(start-odd)/2;n<STEP/2;n+=p)g[n]=0;}
 // Independently implemented full-coordinate sieve at every 100th block and first/last block of invocation.
 if(a%100000000==0||a==begin||b==end){vector<uint8_t> f(STEP,1);for(int p:base){if(L(p)*p>b)break;L start=max(L(p)*p,((a+p)/p)*p);for(L n=start;n<=b;n+=p)f[n-a-1]=0;}for(L i=0;i<STEP;i++)ck(bool(f[i])==(!(i&1)&&bool(g[i/2])));}
 Env ps,th;array<Env,C> ch{};L pc=0,hc=0;
 auto event=[&](L q,L p,bool prime){auto [l,u]=lg(p);I x=I(q-a)*S;ps.observe(x);th.observe(x);ps.add(l,u);if(prime){++pc;th.add(l,u);}else ++hc;ps.observe(x);th.observe(x);for(int c=0;c<C;c++){ch[c].add(l,u,tab[c][q%mod[c]]);ch[c].observe(0);}if(prime&&pc==1)cout<<"log,"<<p<<','<<l<<','<<u<<'\n';};
 for(L i=0;i<STEP/2;i++){if(!g[i])continue;L q=odd+2*i;while(ip<powers.size()&&powers[ip].first<q){ck(powers[ip].first>a);event(powers[ip].first,powers[ip].second,false);++ip;}ck(ip==powers.size()||powers[ip].first!=q);event(q,q,true);}
 while(ip<powers.size()&&powers[ip].first<=b){ck(powers[ip].first>a);event(powers[ip].first,powers[ip].second,false);++ip;}
 ps.observe(I(STEP)*S);th.observe(I(STEP)*S);cout<<"block,"<<a<<','<<b<<','<<pc<<','<<hc;auto emit=[&](Env e){cout<<','<<dec(e.lo)<<','<<dec(e.hi)<<','<<dec(e.mn)<<','<<dec(e.mx);};emit(ps);emit(th);for(auto e:ch)emit(e);cout<<'\n';cout.flush();}
 ck(ip==powers.size());cerr<<"completed "<<begin<<" "<<end<<"\n";}
