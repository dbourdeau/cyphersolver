#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static float M[2][40000]; static int G[2][40000];
int isv(char c){return strchr("aeiou",c)!=0;}
int main(int c,char**v){ /* score clear < lines of decoded strings: prints matched/len, len */
 static char cl[40000],l[20000]; FILE*f=fopen(v[1],"r"); int n=fread(cl,1,39990,f); while(n&&cl[n-1]<97)n--;
 while(fgets(l,20000,stdin)){int m=strcspn(l,"\n"); int cur=0; for(int j=0;j<=n;j++){M[0][j]=0;G[0][j]=0;}
  for(int i=1;i<=m;i++){int p=cur;cur^=1; M[cur][0]=-0.5f*i;G[cur][0]=0;
   for(int j=1;j<=n;j++){int e=l[i-1]==cl[j-1]; float b=M[p][j-1]+(e?1:-0.5f);int g=G[p][j-1]+e;
    float x=M[p][j]-0.5f; if(x>b){b=x;g=G[p][j];} x=M[cur][j-1]-(isv(cl[j-1])?0.05f:0.4f); if(x>b){b=x;g=G[cur][j-1];}
    M[cur][j]=b;G[cur][j]=g;}}
  float b=-1e9;int g=0,at=0;for(int j=0;j<=n;j++)if(M[cur][j]>b){b=M[cur][j];g=G[cur][j];at=j;}
  printf("%.4f %d %d\n",m?(float)g/m:0,m,at);} }

