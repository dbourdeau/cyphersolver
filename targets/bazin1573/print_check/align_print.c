/* align_print.c: global alignment of the decoded letters with the printed text, with traceback.
   argv: decoded letters ("?" = unread), flags (one per gap, "1" = a cover word stands there), printed letters.
   Output, per decoded letter: index, matched printed index or -1, start and end of the printed letters skipped there. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXS 60
static char C[40000],F[40001],P[40000];
int rd(char*f,char*b){FILE*h=fopen(f,"r");int n=fread(b,1,39999,h);fclose(h);while(n&&b[n-1]=='\n')n--;return n;}
int main(int c,char**v){int m=rd(v[1],C);rd(v[2],F);int n=rd(v[3],P);
 float*a=malloc((n+1)*4),*b=malloc((n+1)*4),*g=malloc((n+1)*4);unsigned char*t=malloc((size_t)(m+1)*(n+1)),*s=calloc((size_t)(m+1)*(n+1),1);
 for(int i=0;i<=m;i++){
  for(int j=0;j<=n;j++){float x=-1e9;int k=0;
   if(!i&&!j){x=0;k=0;}
   if(i&&j){float q=a[j-1]+(C[i-1]=='?'?0:C[i-1]==P[j-1]?2:-1);if(q>x){x=q;k=1;}}
   if(i){float q=a[j]-1;if(q>x){x=q;k=2;}}
   if(j){float q=b[j-1]-1;if(q>x){x=q;k=3;}}
   b[j]=x;t[(size_t)i*(n+1)+j]=k;}
  if(F[i]=='1'){memcpy(g,b,(n+1)*4);
   for(int j=0;j<=n;j++){float x=g[j];int k=0;for(int l=1;l<=MAXS&&l<=j;l++){float q=g[j-l]-0.1f*l;if(q>x+1e-4){x=q;k=l;}}b[j]=x;s[(size_t)i*(n+1)+j]=k;}}
  float*q=a;a=b;b=q;}
 fprintf(stderr,"score %.1f\n",a[n]);
 int i=m,j=n;int*M=malloc((m+1)*4),*S0=malloc((m+1)*4),*S1=malloc((m+1)*4);for(int k=0;k<=m;k++)M[k]=S0[k]=S1[k]=-1;
 while(i||j){size_t z=(size_t)i*(n+1)+j;if(S0[i]<0&&s[z]){S1[i]=j;S0[i]=j-s[z];j-=s[z];z=(size_t)i*(n+1)+j;}
  int k=t[z];if(k==1){M[i-1]=j-1;i--;j--;}else if(k==2)i--;else if(k==3)j--;else break;}
 for(int k=0;k<=m;k++)printf("%d %d %d %d\n",k,k<m?M[k]:-1,S0[k],S1[k]);}
