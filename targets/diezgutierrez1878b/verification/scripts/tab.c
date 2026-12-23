/* table model: letter = alphabet[row(tens)*10 + col(units)]; idea and layouts after another agent's tab.c. usage: tab corpus cipher swap restarts iters seed */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>
static const char*LAY[]={"abcdefghij.klLmnNopqrRstuvxyz.","abcdefghijklLmnNopqrRstuvxyz..","abcdefghijklLmnNopqr.stuvxyz..","abcdefghijklLmnNopqrstuvxyz...","abcdefghijklmnNopqrstuvxyz....","abcdefghijlLmnNopqrstuvxyz....","abcdefghijlmnNopqrstuvxyz.....","abcCdefghijklLmnNopqrRstuvxyz.","abcCdefghijklLmnNopqrstuvxyz..","abcCdefghijlLmnNopqrstuvxyz...","abcCdefghijlLmnNopqrRstuvxyz..","abcdefghijklmnopqrstuvwxyz....","abcdefghijklmnopqrstuvxyz.....","abcdefghijlmnopqrstuvxyz......","abcdefghijklmnNopqrstuvwxyz...","abcdefghijklLmnNopqrRstuvwxyz."};
#define NL 16
static float*q;static int tok[3000],br[3000],n,sw;static unsigned long long s;
static unsigned rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>20;}
static double sc(const char*l,int*pm,int*ro){int h=0,k=0;double t=0;for(int i=0;i<n;i++){int a=tok[i]/10,b=tok[i]%10;if(sw){int z=a;a=b;b=z;}char c=l[ro[a]*10+pm[b]];int x=c=='.'?22:(c|32)-97;if(br[i])k=0;h=(h%17576)*26+x;if(++k>3)t+=q[h];}return t;}
int main(int c,char**v){q=calloc(456976,4);FILE*f=fopen(v[1],"r");int ch,h=0,k=0;double N=0;while((ch=fgetc(f))!=EOF){if(ch<'a'||ch>'z')continue;h=(h%17576)*26+ch-97;if(++k>3){q[h]++;N++;}}
 for(int i=0;i<456976;i++)q[i]=log10((q[i]+.05)/N);f=fopen(v[2],"r");char L[4000];int pb=0;while(fgets(L,4000,f)){if(*L=='#')continue;for(char*p=strtok(L," \n");p;p=strtok(0," \n")){if(!isdigit(*p)){pb=1;continue;}tok[n]=atoi(p);br[n]=pb;pb=0;n++;}}
 sw=atoi(v[3]);int R=atoi(v[4]),IT=atoi(v[5]);s=atoll(v[6])*2654435761ULL+99991;double G=-1e9;int gq=0,gp[10],gr[10];
 for(int r=0;r<R;r++)for(int z=0;z<NL;z++){int p[10],o[10],P[10],O[10];for(int i=0;i<10;i++){p[i]=i;o[i]=rn()%3;}for(int i=9;i;i--){int j=rn()%(i+1),t=p[i];p[i]=p[j];p[j]=t;}double cur=sc(LAY[z],p,o);
  for(int i=0;i<IT;i++){double T=6*pow(.03,(double)i/IT);memcpy(P,p,40);memcpy(O,o,40);int x=rn()%10,y=rn()%10,m=rn()%5;if(m<3){int t=p[x];p[x]=p[y];p[y]=t;}else if(m==3){int t=o[x];o[x]=o[y];o[y]=t;}else o[x]=rn()%3;
   double w=sc(LAY[z],p,o);if(w>=cur||exp((w-cur)/T)>(rn()%1000000)/1e6)cur=w;else{memcpy(p,P,40);memcpy(o,O,40);}
   if(cur>G+1e-6){G=cur;gq=z;memcpy(gp,p,40);memcpy(gr,o,40);}}}
 printf("sw%d %.3f/gram %s cols:",sw,G/(n-3),LAY[gq]);for(int i=0;i<10;i++)printf("%d ",gp[i]);printf(" rows:");for(int i=0;i<10;i++)printf("%d",gr[i]);puts("");for(int i=0;i<n;i++){int a=tok[i]/10,b=tok[i]%10;if(sw){int t=a;a=b;b=t;}if(br[i])putchar('/');putchar(LAY[gq][gr[a]*10+gp[b]]);}puts("");}
