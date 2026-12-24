#include <string.h>
#include <stdlib.h>
/* meme calcul que pose() de mesure2.py : seq de k valeurs, chacune dans la fenetre [a,b) */
int pose(const char*T,int L,int k,const char**v,const int*a,const int*b){
 int*d=calloc(L+1,sizeof(int)),*e=malloc((L+1)*sizeof(int));
 for(int s=0;s<k;s++){int n=strlen(v[s]);memcpy(e,d,(L+1)*sizeof(int));
  for(int i=a[s];i+n<=b[s];i++) if(!memcmp(T+i,v[s],n)&&d[i]+1>e[i+n]) e[i+n]=d[i]+1;
  for(int p=1;p<=L;p++) if(e[p-1]>e[p]) e[p]=e[p-1];
  int*t=d;d=e;e=t;}
 int r=d[L];free(d);free(e);return r;}
