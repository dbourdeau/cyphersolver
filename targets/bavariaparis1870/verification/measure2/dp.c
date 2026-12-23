/* stdin: n L S ; clair (L codes) ; puis S suites de n jetons (-1 = libre, -2 = nulle, sinon indice de valeur) ; table des valeurs d'abord */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 4000
int main(){int nv;if(scanf("%d",&nv)!=1)return 1;static int vl[200],vs[200][12];for(int i=0;i<nv;i++){scanf("%d",&vl[i]);for(int j=0;j<vl[i];j++)scanf("%d",&vs[i][j]);}
int n,L,S;scanf("%d %d %d",&n,&L,&S);static int c[MX];for(int i=0;i<L;i++)scanf("%d",&c[i]);
static unsigned char ok[200][MX];for(int v=0;v<nv;v++)for(int j=0;j<=L;j++){int g=j>=vl[v];for(int q=0;g&&q<vl[v];q++)g=c[j-vl[v]+q]==vs[v][q];ok[v][j]=g;}
static short a[MX],b[MX];
for(int s=0;s<S;s++){for(int j=0;j<=L;j++)a[j]=-9999;a[0]=0;
 for(int i=0;i<n;i++){int t;scanf("%d",&t);if(t==-2)continue;
  memcpy(b,a,sizeof(short)*(L+1));
  for(int d=1;d<=5;d++)for(int j=d;j<=L;j++){short x=a[j-d];if(x>b[j])b[j]=x;}
  if(t>=0)for(int j=vl[t];j<=L;j++)if(ok[t][j]&&a[j-vl[t]]+1>b[j])b[j]=a[j-vl[t]]+1;
  memcpy(a,b,sizeof(short)*(L+1));}
 printf("%d\n",a[L]);}
return 0;}
