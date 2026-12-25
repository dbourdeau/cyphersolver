/* align: stdin = clear line, then n, then per group a type: "P" (punct), "?" (none) or "=value". free start/end if argv[1]==1.
   out: cost, then per group "from len" (-1 0 outside). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 12
static char c[20000]; static char v[4000][40];
int main(int ac,char**av){int fr=atoi(av[1]);int n;if(scanf("%19999s %d",c,&n)!=2)return 1;int m=strlen(c);
for(int i=0;i<n;i++)if(scanf("%39s",v[i])!=1)return 1;
float*D=malloc(sizeof(float)*(n+1)*(m+1));signed char*B=malloc((size_t)(n+1)*(m+1));
#define d(i,j) D[(size_t)(i)*(m+1)+(j)]
#define b(i,j) B[(size_t)(i)*(m+1)+(j)]
for(int i=0;i<=n;i++)for(int j=0;j<=m;j++){d(i,j)=1e9;b(i,j)=-1;}
d(0,0)=0;
for(int i=0;i<n;i++){ if(fr){ if(d(i,0)>0){d(i,0)=0;b(i,0)=-1;} }
 for(int j=0;j<=m;j++){float x=d(i,j);if(x>=1e8)continue;
  float co[MX+1];int L=m-j<MX?m-j:MX;
  if(v[i][0]=='P'){for(int k=0;k<=L;k++)co[k]=k?1e9:0;}
  else if(v[i][0]=='?'){for(int k=0;k<=L;k++)co[k]=k==0?1.5:k<=8?1:1e9;}
  else{char*w=v[i]+1;int l=strlen(w);int r[40];for(int a=0;a<=l;a++)r[a]=a;co[0]=l;
   for(int k=1;k<=L;k++){int p=r[0];r[0]=k;for(int a=1;a<=l;a++){int t=r[a];int q=p+(w[a-1]!=c[j+k-1]);if(r[a]+1<q)q=r[a]+1;if(r[a-1]+1<q)q=r[a-1]+1;p=t;r[a]=q;}co[k]=r[l];}}
  for(int k=0;k<=L;k++)if(x+co[k]<d(i+1,j+k)){d(i+1,j+k)=x+co[k];b(i+1,j+k)=k;}
 }}
int e=n;if(fr)for(int i=0;i<=n;i++)if(d(i,m)<d(e,m))e=i;
int*s=malloc(4*n),*l=malloc(4*n);for(int i=0;i<n;i++){s[i]=-1;l[i]=0;}
printf("%g\n",d(e,m));int i=e,j=m;while(i>0&&b(i,j)>=0){int k=b(i,j);j-=k;i--;s[i]=j;l[i]=k;}
for(i=0;i<n;i++)printf("%d %d\n",s[i],l[i]);return 0;}
