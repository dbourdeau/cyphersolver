/* aligne.c : global alignment of decoded cipher strings with one clear string. stdin: clear; kinds (S sign, K code, C clear word), then one string per line.
   match +3, other letter -2, gap -2, '.' and '*' score 0 against any letter; band of 900. Ties: diagonal, then skip cipher, then skip clear.
   stdout, per string: number of S letters set against the same letter; then, if argv[1] is "map", the position in the clear of every cipher letter (-1 = none). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 20000
#define BD 900
static char c[MX],k[MX],s[MX]; static int pr[MX+1],cu[MX+1]; static unsigned char *tb; static int mp[MX];
static int rd(char*b){ if(!fgets(b,MX,stdin)) return -1; b[strcspn(b,"\n")]=0; return (int)strlen(b);}
int main(int ac,char**av){ int M=rd(c),N=rd(k),n; tb=malloc((size_t)(N+1)*(M+1)); const int I=-1000000;
 while((n=rd(s))>0){ if(n!=N){fprintf(stderr,"length\n");return 1;}
  for(int j=0;j<=M;j++) pr[j]=j<=BD?-2*j:I; for(int j=0;j<=M;j++) tb[j]=2;
  for(int i=1;i<=N;i++){ int ce=(int)((long)i*M/N),lo=ce-BD<0?0:ce-BD,hi=ce+BD>M?M:ce+BD; for(int j=0;j<=M;j++) cu[j]=I; unsigned char*t=tb+(size_t)i*(M+1);
   for(int j=lo;j<=hi;j++){ int b=I,w=1,x; if(j){ char q=s[i-1]; x=pr[j-1]+(q=='.'||q=='*'?0:q==c[j-1]?3:-2); b=x;w=0;} x=pr[j]-2; if(x>b){b=x;w=1;} if(j&&cu[j-1]-2>b){b=cu[j-1]-2;w=2;} cu[j]=b;t[j]=w;}
   memcpy(pr,cu,sizeof(int)*(M+1)); }
  int i=N,j=M,h=0; while(i>0||j>0){ int w=i==0?2:tb[(size_t)i*(M+1)+j]; if(w==0){i--;j--;mp[i]=j; if(k[i]=='S'&&s[i]==c[j])h++;} else if(w==1){i--;mp[i]=-1;} else j--; }
  printf("%d",h); if(ac>1) for(i=0;i<N;i++) printf(" %d",mp[i]); printf("\n"); }
 return 0; }
