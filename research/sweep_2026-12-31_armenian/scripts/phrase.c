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
for(int s=0;s+W<=k;s++){int d[65];for(int i=0;i<=W;i++)d[i]=i;int b=99;long at=0;
for(long j=0;j<n;j++){int pr=d[0];uint64_t bit=1ULL<<t[j];for(int i=1;i<=W;i++){int o=d[i];int x=pr+!(m[s+i-1]&bit);if(o+1<x)x=o+1;if(d[i-1]+1<x)x=d[i-1]+1;d[i]=x;pr=o;}
if(d[W]<b){b=d[W];at=j;}}printf("%s %d %d %ld\n",id,s,b,at);}}}
