/* homophonic / simple substitution annealer. usage: solve corpus cipher.txt restarts iters mode seed
 mode: f forward, r fully reversed, l reversed inside each line. '/' = run break */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>
#define A 27
static float *q; /* 26^4 */
static int tok[5000],n,brk[5000]; static int sym[1000],ns,idx[1000];
static int key[1000],best[1000],gb[1000];
static unsigned long long s; static double rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)/9007199254740992.0;}
static double score(){double t=0;for(int i=3;i<n;i++){if(brk[i]||brk[i-1]||brk[i-2])continue;t+=q[((key[tok[i-3]]*26+key[tok[i-2]])*26+key[tok[i-1]])*26+key[tok[i]]];}return t;}
int main(int c,char**v){
 q=calloc(26*26*26*26,4);double uni[26]={0};FILE*f=fopen(v[1],"r");int ch,h=0,k=0;long N=0;
 while((ch=fgetc(f))!=EOF){ch=tolower(ch);if(ch<'a'||ch>'z')continue;uni[ch-'a']++;h=(h%(26*26*26))*26+ch-'a';if(++k>=4){q[h]++;N++;}}fclose(f);
 for(int i=0;i<26*26*26*26;i++)q[i]=log10((q[i]+0.05)/N);
 double tu=0;for(int i=0;i<26;i++)tu+=uni[i];for(int i=1;i<26;i++)uni[i]+=uni[i-1];
 int restarts=atoi(v[3]);long it=atol(v[4]);char m=v[5][0];s=atoll(v[6])*2654435761ULL+88172645463325252ULL;
 for(int i=0;i<1000;i++)idx[i]=-1; int raw[5000],pend=0;char L[4000];f=fopen(v[2],"r");
 while(fgets(L,4000,f)){if(L[0]=='#')continue;int st=n;for(char*p=strtok(L," \t\r\n");p;p=strtok(0," \t\r\n")){if(!isdigit(*p)){pend=1;continue;}raw[n]=atoi(p);brk[n]=pend;pend=0;n++;}
  if(m=='l')for(int a=st,b=n-1;a<b;a++,b--){int t=raw[a];raw[a]=raw[b];raw[b]=t;}}
 if(m=='r'){for(int a=0,b=n-1;a<b;a++,b--){int t=raw[a];raw[a]=raw[b];raw[b]=t;}int nb[5000]={0};for(int i=1;i<n;i++)if(brk[i])nb[n-i]=1;memcpy(brk,nb,sizeof(int)*n);}
 for(int i=0;i<n;i++){if(idx[raw[i]]<0){idx[raw[i]]=ns;sym[ns++]=raw[i];}tok[i]=idx[raw[i]];}
 double G=-1e9;int inj=c>7;
 for(int r=0;r<restarts;r++){
  if(inj){int p[26];for(int i=0;i<26;i++)p[i]=i;for(int i=25;i>0;i--){int j=rnd()*(i+1);int t=p[i];p[i]=p[j];p[j]=t;}for(int i=0;i<ns;i++)key[i]=p[i%26];}
  else for(int i=0;i<ns;i++){double x=rnd()*tu;int j=0;while(j<25&&uni[j]<x)j++;key[i]=j;}
  double cur=score(),B=cur;memcpy(best,key,sizeof key);
  for(long i=0;i<it;i++){double T=6.0*(1-(double)i/it)*(1-(double)i/it)*0.5+0.05;int a=rnd()*ns,b=-1,oa=key[a],ob=0;
   if(inj){int nl=rnd()*26;if(nl==oa)continue;for(int j=0;j<ns;j++)if(key[j]==nl)b=j;if(b>=0){ob=key[b];key[b]=oa;}key[a]=nl;}
   else if(rnd()<0.6){double x=rnd()*tu;int j=0;while(j<25&&uni[j]<x)j++;key[a]=j;}
   else{b=rnd()*ns;ob=key[b];key[a]=ob;key[b]=oa;}
   double z=score();if(z>=cur||rnd()<exp((z-cur)/T)){cur=z;if(z>B){B=z;memcpy(best,key,sizeof key);}}else{if(b>=0)key[b]=ob;key[a]=oa;}}
  if(B>G+1e-6){G=B;memcpy(gb,best,sizeof key);printf("%c r%d %.3f/gram ",m,r,B/(n-3));for(int i=0;i<n;i++){if(brk[i])putchar('/');putchar('a'+gb[tok[i]]);}puts("");fflush(stdout);}
 }
 for(int v1=0;v1<1000;v1++)if(idx[v1]>=0)printf("%d=%c ",v1,'a'+gb[idx[v1]]);puts("");
}
