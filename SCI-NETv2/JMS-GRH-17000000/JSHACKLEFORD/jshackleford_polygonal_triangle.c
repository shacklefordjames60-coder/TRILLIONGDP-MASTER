#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <gmp.h>
#include "large_polygon_bounds.h"
#define B 16384
#define N 9000
static int cd(int a,int b){return a>=0?(a+b-1)/b:a/b;}
static int mx(int a,int b){return a>b?a:b;}
static int m[NB],c[NB];
int main(int argc,char**argv){if(argc!=2)return 2;FILE*f=fopen(argv[1],"r");if(!f)return 2;mpz_t row[N],e,l,u;mpz_inits(e,l,u,NULL);for(int j=0;j<N;j++){mpz_init(row[j]);if(gmp_fscanf(f,"%Zx",row[j])!=1)return 2;}long pos=0,neg=0,unc=0,oldpos=0,oldunc=0,oldneg=0;int first=N;long mins[N];for(int i=0;i<N;i++)mins[i]=999999;
for(int k=0;k<N;k++){
 int h=0;for(int i=0;i<NB;i++){int a=bands[i][1],b=224*(bands[i][0]-13)+bands[i][2]*k;
 if(h&&m[h-1]==a){if(c[h-1]>=b)continue;h--;}
 while(h>=2&&(int64_t)(c[h-2]-c[h-1])*(a-m[h-1]) >= (int64_t)(c[h-1]-b)*(m[h-1]-m[h-2]))h--;
 m[h]=a;c[h]=b;h++;}int p=0;
 for(int j=0;j<N-k;j++){
 while(p+1<h&&m[p+1]*j+c[p+1]>=m[p]*j+c[p])p++;
 int fmax=m[p]*j+c[p]; // cross-check exact envelope at deterministic sampled entries
 if((j*17+k*31)%8191==0){int brute=-2147483647;for(int i=0;i<NB;i++)brute=mx(brute,224*(bands[i][0]-13)+bands[i][1]*j+bands[i][2]*k);if(brute!=fmax)return 5;}
 int contour=cd(fmax,224)+2; // normalized contour length <4
 int residual=RES-13+cd(2*j+225*k,224);int bits=mx(mx(contour,residual),k-B)+2;
 if(B+bits<0)return 2;mpz_set_ui(e,1);mpz_mul_2exp(e,e,B+bits);mpz_sub(l,row[j],e);mpz_add(u,row[j],e);int d=j+k,st=mpz_sgn(l)>0?1:mpz_sgn(u)<0?-1:0;
 if(st==1){pos++;long b=(long)mpz_sizeinbase(l,2)-1-B;if(b<mins[d])mins[d]=b;}else{if(st==-1)neg++;else unc++;if(d<first)first=d;}
 if(d<7500){if(st==1)oldpos++;else if(st==-1)oldneg++;else oldunc++;}
 }for(int j=0;j<N-k-1;j++)mpz_sub(row[j],row[j],row[j+1]);}
 long min=999999;for(int d=0;d<first;d++)if(mins[d]<min)min=mins[d];printf("{\"terms\":%d,\"positive\":%ld,\"negative\":%ld,\"inconclusive\":%ld,\"old_region_positive\":%ld,\"old_region_inconclusive\":%ld,\"old_region_negative\":%ld,\"complete_through\":%d,\"complete_prefix_minimum_lower_exponent\":%ld}\n",N,pos,neg,unc,oldpos,oldunc,oldneg,first-1,min);return 0;}
