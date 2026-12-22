/* homophonic annealer with clear words as fixed context and a letter-frequency (KL) penalty.
 usage: solve2 corpus cipher restarts iters lambda seed ; cipher file: numbers, and '/ clear_words' lines */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>
static float*q;static double uni[26];static int kind[4000],val[4000],n,sym[1000],ns,idx[1000],key[1000],cnt[1000],nc,b[1000];
static unsigned long long s;static double R(){s^=s<<13;s^=s>>7;s^=s<<17;return(s>>11)/9007199254740992.0;}
static double lam;
static double score(){double t=0;int h=0;for(int i=0;i<n;i++){int c=kind[i]?val[i]:key[val[i]];h=(h%456976)*26+c;if(i>3)t+=q[h];}
 double o[26]={0};for(int i=0;i<ns;i++)o[key[i]]+=cnt[i];double k=0;for(int i=0;i<26;i++)if(o[i]>0)k+=o[i]/nc*log10(o[i]/nc/uni[i]);return t-lam*nc*k;}
int main(int c,char**v){q=calloc(11881376,4);FILE*f=fopen(v[1],"r");int ch,h=0,k=0;double N=0;while((ch=fgetc(f))!=EOF){if(ch<'a'||ch>'z')continue;uni[ch-97]++;h=(h%456976)*26+ch-97;if(++k>4){q[h]++;N++;}}
 /* 5-gram log10 P(c|4) with crude backoff */
 double*q4=calloc(456976,8),*q3=calloc(17576*26,8);for(int i=0;i<11881376;i++)q4[i/26]+=q[i];double*t4=calloc(456976,8),*t3=calloc(17576,8),*t2b=calloc(17576,8);
 for(int i=0;i<11881376;i++)t4[i%456976]+=q[i];for(int i=0;i<456976;i++){t3[i/26]+=t4[i];}
 double*tri=calloc(17576,8),*bi=calloc(676,8);for(int i=0;i<456976;i++)tri[i%17576]+=t4[i];for(int i=0;i<17576;i++)bi[i/26]+=tri[i];
 for(int i=0;i<11881376;i++){int l=i%26;double p1=uni[l]/k;double p3=(tri[i%17576]+5*p1)/(bi[(i%17576)/26]+5);double p4=(t4[i%456976]+5*p3)/(t3[(i%456976)/26]+5);double p5=(q[i]+3*p4)/(q4[i/26]+3);q[i]=log10(p5);}
 for(int i=0;i<26;i++)uni[i]=(uni[i]+1)/k;for(int i=0;i<1000;i++)idx[i]=-1;f=fopen(v[2],"r");char L[4000];
 while(fgets(L,4000,f)){if(*L=='#')continue;if(*L=='/'){for(char*p=L;*p;p++)if(isalpha(*p)){kind[n]=1;val[n++]=tolower(*p)-97;}continue;}
  for(char*p=strtok(L," \n");p;p=strtok(0," \n")){int x=atoi(p);if(idx[x]<0){idx[x]=ns;sym[ns++]=x;}val[n]=idx[x];cnt[idx[x]]++;nc++;n++;}}
 int rs=atoi(v[3]);long it=atol(v[4]);lam=atof(v[5]);s=atoll(v[6])*2654435761ULL+12345;double G=-1e9;
 for(int r=0;r<rs;r++){for(int i=0;i<ns;i++){double x=R();int j=0;while(j<25&&x>uni[j])x-=uni[j++];key[i]=j;}double cur=score();
  for(long i=0;i<it;i++){double T=4*pow(.04,(double)i/it);int a=R()*ns,e=-1,oa=key[a],oe=0;if(R()<.6){if(R()<.5){double x=R();int j=0;while(j<25&&x>uni[j])x-=uni[j++];key[a]=j;}else key[a]=R()*26;}else{e=R()*ns;oe=key[e];key[a]=oe;key[e]=oa;}
   double w=score();if(w>=cur||R()<exp((w-cur)/T))cur=w;else{if(e>=0)key[e]=oe;key[a]=oa;}
   if(cur>G+1e-6){G=cur;memcpy(b,key,sizeof b);}}}
 printf("%.2f ",G);for(int i=0;i<n;i++)putchar(kind[i]?toupper(val[i]+97):97+b[val[i]]);puts("");for(int x=0;x<1000;x++)if(idx[x]>=0)printf("%d%c ",x,97+b[idx[x]]);puts("");}
