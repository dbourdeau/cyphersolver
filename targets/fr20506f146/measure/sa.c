#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define N 24
static float lp[N*N*N*N];int n,m,t[4000],key[80],nul[80];
static unsigned long long s_=88172645463325252ULL;static inline unsigned r(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_>>11;}
static double U(){return (r()&0xffffff)/16777216.0;}
double pen,KW=2;int fx[80];static double l1[N];
double sc(){static int b[4000];int k=0;for(int i=0;i<n;i++){int v=key[t[i]];if(v<N)b[k++]=v;}double z=0;for(int i=3;i<k;i++)z+=lp[((b[i-3]*N+b[i-2])*N+b[i-1])*N+b[i]];int c[N]={0};for(int i=0;i<k;i++)c[b[i]]++;for(int i=0;i<N;i++)if(c[i])z-=KW*c[i]*(log((double)c[i]/k)-l1[i]);return z-pen*(n-k);}
int main(int c,char**v){ // lm toks restarts seed iters nullpen
 FILE*f=fopen(v[1],"rb");fread(lp,4,N*N*N*N,f);fclose(f);f=fopen(v[7],"r");for(int i=0;i<N;i++)fscanf(f,"%lf",l1+i);fclose(f);if(c>8)KW=atof(v[8]);f=fopen(v[2],"r");fscanf(f,"%d%d",&n,&m);for(int i=0;i<n;i++)fscanf(f,"%d",t+i);
 for(int i=0;i<80;i++)fx[i]=-1;for(int i=9;i+1<c;i+=2)fx[atoi(v[i])]=atoi(v[i+1]);int R=atoi(v[3]);s_^=atoll(v[4])*7919777;for(int i=0;i<20;i++)r();long I=atol(v[5]);pen=atof(v[6]);
 for(int q=0;q<R;q++){for(int i=0;i<m;i++)key[i]=fx[i]>=0?fx[i]:r()%20;double s=sc(),B=-1e18;int bk[80];
  for(long i=0;i<I;i++){double T=12.0*pow(0.04,(double)i/I);int a=r()%m;if(fx[a]>=0)continue;int o=key[a],b=-1,ob=0;
   if(r()%2){b=r()%m;if(fx[b]>=0)continue;ob=key[b];key[a]=ob;key[b]=o;}else key[a]=r()%(pen<50?N+1:N);
   double x=sc();if(x>=s||U()<exp((x-s)/T)){s=x;if(s>B){B=s;memcpy(bk,key,sizeof bk);}}else{key[a]=o;if(b>=0){key[b]=ob;key[a]=o;}}}
  printf("%.1f",B);for(int i=0;i<m;i++)printf(" %d",bk[i]);puts("");fflush(stdout);}
}
