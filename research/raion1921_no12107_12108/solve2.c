// columnar annealer with up to E edits. usage: solve2 lm5 wmin wmax restarts steps seed shuf E < text
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static float*L;static int N,E;static uint64_t S;
static inline uint32_t rnd(){S^=S<<13;S^=S>>7;S^=S<<17;return S>>32;}
static inline double ur(){return rnd()/4294967296.0;}
typedef struct{int o[64];int p[3],t[3];}K; // t: 0 none, 1 insert unknown before p, 2 delete p
static int build(const int*ct,const K*k,int w,int*g){int b[700],n=0;
  for(int i=0;i<=N;i++){int del=0;for(int e=0;e<E;e++)if(k->t[e]&&k->p[e]==i){if(k->t[e]==1)b[n++]=-1;else del=1;}if(i<N&&!del)b[n++]=ct[i];}
  int H=n/w,r=n%w,p=0;for(int j=0;j<w;j++){int c=k->o[j],l=H+(c<r);for(int q=0;q<l;q++)g[c+q*w]=b[p++];}return n;}
#define UNK -1.25
static double ev(const int*ct,const K*k,int w){int g[700],n=build(ct,k,w,g);double t=0;long h=0;int v=0;
  for(int i=0;i<n;i++){if(g[i]<0){v=0;h=0;t+=UNK;continue;}h=(h*26+g[i])%11881376;v++;t+=v>=5?L[h]:UNK;}
  return t/n;}
static void mut(const K*c,K*n,int w){*n=*c;int mv=rnd()%(E?5:4);
  if(mv==0){int i=rnd()%w,j=rnd()%w,x=n->o[i];n->o[i]=n->o[j];n->o[j]=x;}
  else if(mv==1){int i=rnd()%w,j=rnd()%w,x=n->o[i];if(i<j)memmove(n->o+i,n->o+i+1,(j-i)*4);else memmove(n->o+j+1,n->o+j,(i-j)*4);n->o[j]=x;}
  else if(mv==2){int d=rnd()%2?1:w-1;for(int i=0;i<w;i++)n->o[i]=(c->o[i]+d)%w;}
  else if(mv==3){int a=rnd()%w,l=1+rnd()%(w/2),iv[64],q[64],z=0,run[64],rest[64],nr=0;for(int i=0;i<w;i++)iv[c->o[i]]=i;
    for(int i=0;i<l;i++)run[i]=iv[(a+i)%w];for(int i=l;i<w;i++)rest[nr++]=iv[(a+i)%w];int to=rnd()%nr;
    for(int i=0;i<nr;i++){if(i==to)for(int u=0;u<l;u++)q[z++]=run[u];q[z++]=rest[i];}int d=rnd()%w;for(int i=0;i<w;i++)n->o[q[i]]=(i+d)%w;}
  else{int e=rnd()%E;int m=rnd()%3;if(m==0){n->t[e]=rnd()%3;n->p[e]=rnd()%N;}else if(m==1){n->p[e]=rnd()%N;}else{int x=n->p[e]+(int)(rnd()%21)-10;if(x>=0&&x<N)n->p[e]=x;}}}
int main(int a,char**v){L=malloc(11881376*4);FILE*f=fopen(v[1],"rb");if(fread(L,4,11881376,f)!=11881376)return 2;
  int w0=atoi(v[2]),w1=atoi(v[3]),R=atoi(v[4]),T=atoi(v[5]);S=88172645463325252ULL^((uint64_t)atoi(v[6])*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();
  int sh=atoi(v[7]);E=atoi(v[8]);char s[600];if(scanf("%599s",s)!=1)return 3;N=strlen(s);int ct[600];
  for(int i=0;i<N;i++)ct[i]=s[i]=='?'?-1:s[i]-'a';
  if(sh)for(int i=N-1;i>0;i--){int j=rnd()%(i+1),t=ct[i];ct[i]=ct[j];ct[j]=t;}
  for(int w=w0;w<=w1;w++){double best=-99;K bk;
    for(int r=0;r<R;r++){K c,n,l;memset(&c,0,sizeof c);for(int i=0;i<w;i++)c.o[i]=i;for(int i=w-1;i>0;i--){int j=rnd()%(i+1),t=c.o[i];c.o[i]=c.o[j];c.o[j]=t;}
      double x=ev(ct,&c,w),lb=x;l=c;
      for(int k=0;k<T;k++){double t=0.09*pow(0.03,(double)k/T);mut(&c,&n,w);double y=ev(ct,&n,w);if(y>=x||ur()<exp((y-x)/t)){x=y;c=n;if(x>lb){lb=x;l=c;}}}
      if(lb>best){best=lb;bk=l;}}
    int g[700],n=build(ct,&bk,w,g);printf("%.4f\t%d\t%d\t",best,w,sh);for(int i=0;i<n;i++)putchar(g[i]<0?'?':'a'+g[i]);putchar('\t');
    for(int i=0;i<w;i++)printf("%d ",bk.o[i]);putchar('\t');for(int e=0;e<E;e++)printf("%d@%d ",bk.t[e],bk.p[e]);putchar('\n');fflush(stdout);}
}
