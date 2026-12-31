/* Fuzzy phrase search: each cipher letter is a set of allowed plain letters (36-bit mask).
   stdin: lines "id m1 m2 ..." (hex masks). argv1: corpus as bytes 0-35. For every window of W letters (argv2) prints the
   lowest number of misfits (substitution, one-letter insertion or deletion = 1 each) over the corpus, and where. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fseek(f,0,2);long n=ftell(f);rewind(f);unsigned char*t=malloc(n);if(fread(t,1,n,f)!=n)return 1;
int W=atoi(v[2]);static char L[1<<16];while(fgets(L,sizeof L,stdin)){char*p=strtok(L," \n");char id[64];strncpy(id,p,63);id[63]=0;uint64_t m[256];int k=0;
while((p=strtok(0," \n")))m[k++]=strtoull(p,0,16);
for(int s=0;s+W<=k;s++){ /* Myers 1999 bit-parallel edit distance, W<=60 */
uint64_t E[36]={0},P=~0ULL,M=0,top=1ULL<<(W-1);for(int a=0;a<36;a++)for(int i=0;i<W;i++)if(m[s+i]>>a&1)E[a]|=1ULL<<i;
int sc=W,b=99;long at=0;for(long j=0;j<n;j++){uint64_t e=E[t[j]],X=e|M,D=(((e&P)+P)^P)|e,H=M|~(D|P),N=P&D;
if(H&top)sc++;if(N&top)sc--;H<<=1;N<<=1;P=N|~(X|H);M=H&X;if(sc<b){b=sc;at=j;}}printf("%s %d %d %ld\n",id,s,b,at);}}}
