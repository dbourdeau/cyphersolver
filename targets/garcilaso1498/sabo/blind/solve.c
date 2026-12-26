/* Blind homophonic solver. Alphabet abcdefghilmnopqrstuxz + '#' (whole word / hole). Order 5 interpolated model, Dirichlet homophone prior.
   usage: solve corpus tokens.txt seed restarts iters [wordcost]
   tokens.txt: one token per item; tokens listed after a line "FIX" are always '#'. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define A 23
static const char *AL="abcdefghilmnopqrstuxz#";
#define K 22
#define ORD 5
static unsigned long long rs; static inline double rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)*(1.0/9007199254740992.0);}
static int P[7]; static float *lp; static int *cn[6];
static int idx(int c){switch(c){case'y':case'j':c='i';break;case'v':case'w':c='u';break;case'k':c='c';break;} const char*p=strchr(AL,c);return p&&c?p-AL:-1;}
static void addseq(signed char*s,int n){for(int o=1;o<=ORD;o++)for(int i=o-1;i<n;i++){int h=0;for(int k=i-o+1;k<=i;k++)h=h*K+s[k];cn[o][h]++;}}
int NT,NS;char names[200][16];int fixd[200];int seq[2000];int occ[200][400],nocc[200];
signed char key[200],pt[2004];int kc[K],tc[K];double WC=0;
static double gl[2000];
static inline float g(int i){int h=0;for(int k=i-4;k<=i;k++)h=h*K+(k<0?21:pt[k]);return lp[h];}
static double hom(int c){ if(c==21)return 0; /* tokens tc spread over kc homophones, uniform-ish: multinomial Dirichlet alpha=1 */
  if(!kc[c])return 0; double s=lgamma(kc[c])-lgamma(tc[c]+kc[c]); return s;}
static double homall(){double s=0;for(int c=0;c<21;c++)s+=hom(c);for(int t=0;t<NS;t++)if(key[t]!=21)s+=lgamma(nocc[t]+1);
  for(int c=0;c<21;c++)s-= 0.35*kc[c]*0; return s;}
static double full(){double s=0;for(int i=0;i<NT;i++)s+=g(i);s+=homall();for(int t=0;t<NS;t++)if(!fixd[t]&&key[t]==21)s-=WC*nocc[t];return s;}
int main(int ac,char**av){rs=88172645463325252ULL^(strtoull(av[3],0,10)*0x9E3779B97F4A7C15ULL);for(int i=0;i<20;i++)rnd();
 int R=atoi(av[4]);long IT=atol(av[5]);if(ac>6)WC=atof(av[6]);
 P[0]=1;for(int i=1;i<7;i++)P[i]=P[i-1]*K;for(int o=1;o<=ORD;o++)cn[o]=calloc(P[o],4);
 /* corpus: three passes, each replacing words with '#' at rate 0,12,25 per cent */
 FILE*f=fopen(av[1],"r");static char w[200];static signed char s[4000000];
 unsigned long long keep=rs;rs=12345678912345ULL;
 for(int pass=0;pass<3;pass++){rewind(f);int n=0;int prev=0;while(fscanf(f,"%199s",w)==1){double r=rnd();if(r<(pass==0?0.03:pass==1?0.18:0.3)){s[n++]=21;continue;}for(char*c=w;*c;c++){int x=idx(*c);if(x>=0)s[n++]=x;}}addseq(s,n);}
 rs=keep;lp=malloc(sizeof(float)*P[5]);
 float*pr=malloc(sizeof(float)*K),*nx;double tot=0;for(int i=0;i<K;i++)tot+=cn[1][i];for(int i=0;i<K;i++)pr[i]=(cn[1][i]+1)/(tot+K);
 for(int o=2;o<=ORD;o++){nx=malloc(sizeof(float)*P[o]);for(int h=0;h<P[o-1];h++){int T=0,D=0;for(int c=0;c<K;c++){int v=cn[o][h*K+c];v=(v+2)/3;/*three passes*/T+=v;D+=v>0;}
   int lo=h%P[o-2];double lam=T?(double)T/(T+1.5*D):0;for(int c=0;c<K;c++){int v=(cn[o][h*K+c]+2)/3;nx[h*K+c]=(T?lam*v/T:0)+(1-lam)*pr[lo*K+c];}}free(pr);pr=nx;}
 for(int i=0;i<P[5];i++)lp[i]=log(pr[i]);
 f=fopen(av[2],"r");int fx=0;while(fscanf(f,"%199s",w)==1){if(!strcmp(w,"FIX")){fx=1;continue;}int t;for(t=0;t<NS;t++)if(!strcmp(names[t],w))break;if(fx){if(t<NS)fixd[t]=1;continue;}if(t==NS)strcpy(names[NS++],w);occ[t][nocc[t]++]=NT;seq[NT++]=t;}
 if(ac>7){/* evaluation only: score a given key file, sign<TAB>letter */char l[300],a[100],b[100];memset(key,21,200);FILE*q=fopen(av[7],"r");while(fgets(l,300,q))if(l[0]!='!'&&sscanf(l,"%99[^\t]\t%99[^\t\n]",a,b)==2&&strlen(b)==1)for(int t=0;t<NS;t++)if(!strcmp(names[t],a)&&!fixd[t])key[t]=idx(b[0]);
  for(int t=0;t<NS;t++){kc[key[t]]++;tc[key[t]]+=nocc[t];for(int j=0;j<nocc[t];j++)pt[occ[t][j]]=key[t];}printf("EVAL %.1f\n",full());return 0;}
 double best=-1e18;signed char bk[200];int nf=0,fr[200];for(int t=0;t<NS;t++)if(!fixd[t])fr[nf++]=t;
 for(int r=0;r<R;r++){memset(kc,0,sizeof kc);memset(tc,0,sizeof tc);
  for(int t=0;t<NS;t++){double u=rnd();int c=0;if(fixd[t])c=21;else{for(c=0;c<20;c++){u-=exp(0)*cn[1][c]/tot;if(u<0)break;}}key[t]=c;kc[c]++;tc[c]+=nocc[t];for(int j=0;j<nocc[t];j++)pt[occ[t][j]]=c;}
  double cur=full(),lb=cur;signed char lk[200];memcpy(lk,key,200);
  static int st[2000],ck=0;
  for(long it=0;it<IT;it++){double T=6.0*pow(0.6/6.0,(double)it/IT);
   int a=fr[(int)(rnd()*nf)],b=-1;int ca=key[a],nb,cb=0;if(rnd()<0.35){b=fr[(int)(rnd()*nf)];if(key[b]==ca)continue;nb=key[b];cb=nb;}else{nb=(int)(rnd()*K);if(nb==ca)continue;}
   ck++;static int L[2000];int nl=0;
   for(int z=0;z<2;z++){int t=z?b:a;if(t<0)break;for(int j=0;j<nocc[t];j++)for(int i=occ[t][j];i<occ[t][j]+5&&i<NT;i++)if(st[i]!=ck){st[i]=ck;L[nl++]=i;}}
   double o=0,n=0;for(int j=0;j<nl;j++)o+=g(L[j]);
   o+=hom(ca)+hom(nb)+(ca!=21?lgamma(nocc[a]+1):-WC*nocc[a])+(b>=0?(cb!=21?lgamma(nocc[b]+1):-WC*nocc[b]):0);
   #define SET(t,c) {int q=key[t];kc[q]--;tc[q]-=nocc[t];key[t]=c;kc[c]++;tc[c]+=nocc[t];for(int j=0;j<nocc[t];j++)pt[occ[t][j]]=c;}
   SET(a,nb);if(b>=0)SET(b,ca);
   for(int j=0;j<nl;j++)n+=g(L[j]);
   n+=hom(ca)+hom(nb)+(nb!=21?lgamma(nocc[a]+1):-WC*nocc[a])+(b>=0?(ca!=21?lgamma(nocc[b]+1):-WC*nocc[b]):0);
   if(n>=o||rnd()<exp((n-o)/T)){cur+=n-o;if(cur>lb){lb=cur;memcpy(lk,key,200);}}else{SET(a,ca);if(b>=0)SET(b,cb);}}
  printf("R%d %.1f ",r,lb);for(int i=0;i<NT;i++)putchar(AL[lk[seq[i]]]);puts("");if(lb>best){best=lb;memcpy(bk,lk,200);}}
 printf("BEST %.1f\nKEY ",best);for(int t=0;t<NS;t++)printf("%s=%c ",names[t],AL[bk[t]]);puts("");}
