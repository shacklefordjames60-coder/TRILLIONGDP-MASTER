/* MPFR public ABI subset, for Linux LP64 MPFR 4.x. No fast-math. */
#include <stdio.h>
#include <stdlib.h>
#include <gmp.h>
typedef long mpfr_prec_t; typedef long mpfr_exp_t;
typedef struct {mpfr_prec_t _mpfr_prec; int _mpfr_sign; mpfr_exp_t _mpfr_exp; mp_limb_t *_mpfr_d;} M;
typedef M *P; typedef const M *CP;
extern void mpfr_init2(P,long); extern void mpfr_clear(P);
extern int mpfr_set_ui(P,unsigned long,int); extern int mpfr_set_str(P,const char*,int,int);
extern int mpfr_mul_2si(P,CP,long,int); extern int mpfr_mul(P,CP,CP,int); extern int mpfr_add(P,CP,CP,int);
extern char *mpfr_get_str(char*,long*,int,size_t,CP,int); extern void mpfr_free_str(char*);
extern int mpfr_number_p(CP); extern int mpfr_pow_ui(P,CP,unsigned long,int);
#define DN 3
#define UP 2
#define PREC 256
static void readval(P a){char s[512]; long e; if(scanf("%511s %ld",s,&e)!=2)exit(2); if(mpfr_set_str(a,s,10,0)!=0)exit(3); mpfr_mul_2si(a,a,e,0);}
static void output(CP a){long e; char *s=mpfr_get_str(NULL,&e,2,PREC,a,0); if(!s || !mpfr_number_p(a))exit(4); printf("%s %ld",s,e-PREC);mpfr_free_str(s);}
int main(void){int N,R,B,start;if(scanf("%d %d %d %d",&N,&R,&B,&start)!=4||N<0||N>200000||R<1||B<1||start<0||start>1000000)return 1;M *lo=calloc(N+1,sizeof(M)),*hi=calloc(N+1,sizeof(M)),*bd=calloc(N+1,sizeof(M));if(!lo||!hi||!bd)return 5;M a,b,c,d,tmp;mpfr_init2(&tmp,PREC);mpfr_init2(&a,PREC);mpfr_init2(&b,PREC);mpfr_init2(&c,PREC);mpfr_init2(&d,PREC);for(int k=0;k<=N;k++){mpfr_init2(lo+k,PREC);mpfr_init2(hi+k,PREC);mpfr_init2(bd+k,PREC);mpfr_set_ui(lo+k,0,0);mpfr_set_ui(hi+k,0,0);mpfr_set_ui(bd+k,0,0);}for(int j=0;j<R;j++){readval(&a);readval(&b);readval(&c);readval(&d);mpfr_pow_ui(&tmp,&c,start,DN);mpfr_mul(&a,&a,&tmp,DN);mpfr_pow_ui(&tmp,&d,start,UP);mpfr_mul(&b,&b,&tmp,UP);for(int k=0;k<=N;k++){mpfr_add(lo+k,lo+k,&a,DN);mpfr_add(hi+k,hi+k,&b,UP);mpfr_mul(&a,&a,&c,DN);mpfr_mul(&b,&b,&d,UP);}}for(int j=0;j<B;j++){readval(&a);readval(&c);mpfr_pow_ui(&tmp,&c,start,UP);mpfr_mul(&a,&a,&tmp,UP);for(int k=0;k<=N;k++){mpfr_add(bd+k,bd+k,&a,UP);mpfr_mul(&a,&a,&c,UP);}}for(int k=0;k<=N;k++){output(lo+k);printf(" ");output(hi+k);printf(" ");output(bd+k);puts("");mpfr_clear(lo+k);mpfr_clear(hi+k);mpfr_clear(bd+k);}return 0;}
