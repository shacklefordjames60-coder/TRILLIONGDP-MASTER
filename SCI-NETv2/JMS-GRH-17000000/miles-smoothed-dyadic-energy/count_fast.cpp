#include <bits/stdc++.h>
using namespace std; using L=long long;
const int N=15000000,A=100,X=100000;
vector<int> p,pi(N+1); int f[A][X]; unordered_map<L,L> cache;
L root(L n,int k){L r=(L)powl(n,1.0L/k); auto pow=[&](L a){__int128 z=1;for(int i=0;i<k;i++)z*=a;return z;};while(pow(r)>n)--r;while(pow(r+1)<=n)++r;return r;}
L phi(L x,int s){if(!s)return x;if(s<A&&x<X)return f[s][x];if(s>0&&x<p[s-1])return 1;if(x<=N&&x<1LL*p[s-1]*p[s-1])return pi[x]-s+1;return phi(x,s-1)-phi(x/p[s-1],s-1);}
L count(L x){if(x<=N)return pi[x];if(auto it=cache.find(x);it!=cache.end())return it->second;L a=count(root(x,4)),b=count(root(x,2)),c=count(root(x,3));L sum=phi(x,a)+(b+a-2)*(b-a+1)/2;for(L i=a;i<b;i++){L w=x/p[i];sum-=count(w);if(i<c){L lim=count(root(w,2));for(L j=i;j<lim;j++)sum-=count(w/p[j])-j;}}return cache[x]=sum;}
int main(int argc,char**argv){vector<bool> prime(N+1,true);prime[0]=prime[1]=false;for(int i=2;i<=N;i++){if(prime[i]){p.push_back(i);if((L)i*i<=N)for(int j=i*i;j<=N;j+=i)prime[j]=false;}pi[i]=pi[i-1]+prime[i];}for(int x=0;x<X;x++)f[0][x]=x;for(int s=1;s<A;s++)for(int x=0;x<X;x++)f[s][x]=f[s-1][x]-f[s-1][x/p[s-1]];for(int i=1;i<argc;i++){L x=stoll(argv[i]);if(x<0||x>1LL*N*N)return 2;cout<<x<<','<<count(x)<<endl;} }
