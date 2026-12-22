// anneal LM(N^4 floats) cipher(ints, N-1=space fixed) nsym seed restarts -> best key; 4-gram score, many-to-one allowed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s; static double rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)/9007199254740992.0;}
int N,L,S;float*lm;int*c;int key[64];int cnt[64];int*pos[64];
static inline float g(int i){return lm[((key[c[i-3]]*N+key[c[i-2]])*N+key[c[i-1]])*N+key[c[i]]];}
static int*mark;static int st=0;
static double local(int a,int b){double t=0;st++;for(int q=0;q<2;q++){int y=q?b:a;if(y<0)continue;for(int k=0;k<cnt[y];k++){int p=pos[y][k];for(int i=p;i<p+4&&i<L;i++)if(i>=3&&mark[i]!=st){mark[i]=st;t+=g(i);}}}return t;}
int main(int v,char**a){FILE*f=fopen(a[1],"rb");fread(&N,4,1,f);lm=malloc(sizeof(float)*N*N*N*N);fread(lm,4,(size_t)N*N*N*N,f);fclose(f);
 f=fopen(a[2],"r");fscanf(f,"%d %d",&S,&L);c=malloc(4*L);for(int i=0;i<L;i++){fscanf(f,"%d",c+i);cnt[c[i]]++;}fclose(f);mark=calloc(L+8,4);
 for(int y=0;y<=S;y++){pos[y]=malloc(4*(cnt[y]+1));int k=0;for(int i=0;i<L;i++)if(c[i]==y)pos[y][k++]=i;}
 s=atoll(a[3])*88172645463325252ULL+1;int R=atoi(a[4]);double best=-1e18;
 for(int r=0;r<R;r++){for(int y=0;y<S;y++)key[y]=rnd()*(N-1);key[S]=N-1;double sc=0;for(int i=3;i<L;i++)sc+=g(i);
  int IT=60000;for(int it=0;it<IT;it++){double T=12.0*pow(0.02,(double)it/IT);int x=rnd()*S,y=-1,o=key[x],o2=0;
   if(rnd()<0.5){y=rnd()*S;if(y==x||key[y]==key[x])continue;o2=key[y];double b=local(x,y);key[x]=o2;key[y]=o;double n=local(x,y);if(n>=b||rnd()<exp((n-b)/T))sc+=n-b;else{key[x]=o;key[y]=o2;}}
   else{int nk=rnd()*(N-1);if(nk==o)continue;double b=local(x,-1);key[x]=nk;double n=local(x,-1);if(n>=b||rnd()<exp((n-b)/T))sc+=n-b;else key[x]=o;}}
  if(sc>best+1e-6){best=sc;printf("%d %.2f",r,sc/(L-3));for(int y=0;y<S;y++)printf(" %d",key[y]);printf("\n");fflush(stdout);}}
}
