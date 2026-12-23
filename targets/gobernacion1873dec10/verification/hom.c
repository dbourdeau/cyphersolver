// homophonic solver: input file tokens: numbers 0-99, or letters word (fixed), usage: hom lm file starts iters cap seed shuffle
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <ctype.h>
#include <pthread.h>
static float*L;int n,tok[2000],R,CAP,SH;long IT;int ns,sym[100],val[100],fixv[100];int occ[100][200],no[100];double T0=6,T1=.6;
static double F[26]={.125,.012,.045,.055,.135,.007,.010,.007,.066,.005,.0005,.055,.030,.072,.090,.027,.010,.066,.077,.045,.040,.010,.0003,.002,.009,.004};
typedef struct{unsigned long long s;int id;}Th;typedef struct{double s;int k[100];}Res;static Res*res;static int nextr;static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER;
static inline unsigned rnd(unsigned long long*s){*s^=*s<<13;*s^=*s>>7;*s^=*s<<17;return *s>>20;}
static inline double sc(int*x,int m){double s=0;for(int i=4;i<m;i++)s+=L[(((x[i-4]*26+x[i-3])*26+x[i-2])*26+x[i-1])*26+x[i]];return s;}
void*run(void*a){Th*t=a;for(;;){pthread_mutex_lock(&mu);int r=nextr++;pthread_mutex_unlock(&mu);if(r>=R)return 0;
 unsigned long long s=t->s+r*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd(&s);int tk[2000];memcpy(tk,tok,sizeof tok);
 int oc[100][200],nn[100]={0};
 if(SH){int ix[2000],m=0;for(int i=0;i<n;i++)if(tk[i]<100)ix[m++]=i;for(int i=m-1;i>0;i--){int j=rnd(&s)%(i+1),z=tk[ix[i]];tk[ix[i]]=tk[ix[j]];tk[ix[j]]=z;}}
 for(int i=0;i<n;i++)if(tk[i]<100)oc[tk[i]][nn[tk[i]]++]=i;
 int k[100],u[26]={0},x[2000];for(int i=0;i<ns;i++){int l=fixv[i];if(l<0){do{l=rnd(&s)%26;}while(u[l]>=CAP||F[l]<.001);}k[i]=l;u[l]++;}
 for(int i=0;i<n;i++)x[i]=tk[i]<100?k[tk[i]]:tk[i]-1000;
 double cur=sc(x,n),best=cur;int bk[100];memcpy(bk,k,sizeof k);
 #define LOC(w) ({double S=0;int last=-1;for(int q=0;q<nc;q++){int p=ch[q];int a0=p<4?4:p,b0=p+4>=n?n-1:p+4;if(a0<=last)a0=last+1;for(int i=a0;i<=b0;i++)S+=L[(((x[i-4]*26+x[i-3])*26+x[i-2])*26+x[i-1])*26+x[i]];if(b0>last)last=b0;}S;})
 for(long it=0;it<IT;it++){double T=T0*pow(T1/T0,(double)it/IT);int i=rnd(&s)%ns;if(fixv[i]>=0)continue;int j=-1,o=k[i],nl;
  if(rnd(&s)%3==0){j=rnd(&s)%ns;if(fixv[j]>=0||k[j]==o)continue;nl=k[j];}else{nl=rnd(&s)%26;if(nl==o||u[nl]>=CAP)continue;}
  int ch[400],nc=0;if(j<0){for(int q=0;q<nn[i];q++)ch[nc++]=oc[i][q];}else{int a=0,b=0;while(a<nn[i]||b<nn[j]){if(b>=nn[j]||(a<nn[i]&&oc[i][a]<oc[j][b]))ch[nc++]=oc[i][a++];else ch[nc++]=oc[j][b++];}}
  double s0=LOC(0);for(int q=0;q<nn[i];q++)x[oc[i][q]]=nl;if(j>=0)for(int q=0;q<nn[j];q++)x[oc[j][q]]=o;
  double d=LOC(0)-s0;
  if(d>=0||exp(d/T)>(rnd(&s)%1000000)/1e6){cur+=d;k[i]=nl;if(j>=0)k[j]=o;else{u[o]--;u[nl]++;}if(cur>best+1e-6){best=cur;memcpy(bk,k,sizeof k);}}
  else{for(int q=0;q<nn[i];q++)x[oc[i][q]]=o;if(j>=0)for(int q=0;q<nn[j];q++)x[oc[j][q]]=nl;}}
 res[r].s=best;memcpy(res[r].k,bk,sizeof bk);}}
int cmp(const void*a,const void*b){double d=((Res*)b)->s-((Res*)a)->s;return d>0?1:d<0?-1:0;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");long z=11881376L;L=malloc(z*4);fread(L,4,z,f);fclose(f);
 R=atoi(v[3]);IT=atol(v[4]);CAP=atoi(v[5]);unsigned long long seed=atoll(v[6]);SH=atoi(v[7]);if(c>8)T0=atof(v[8]);if(c>9)T1=atof(v[9]);
 memset(sym,-1,sizeof sym);memset(fixv,-1,sizeof fixv);f=fopen(v[2],"r");char w[300];
 while(fscanf(f,"%299s",w)==1){if(isdigit(w[0])){int q=atoi(w);char*e=strchr(w,'=');if(sym[q]<0){val[ns]=q;sym[q]=ns++;}if(e){fixv[sym[q]]=e[1]-97;}else tok[n++]=sym[q];}else for(char*p=w;*p;p++)tok[n++]=1000+*p-97;}
 res=calloc(R,sizeof(Res));pthread_t p[12];Th t[12];for(int i=0;i<11;i++){t[i].s=seed*7919+88172645463325252ULL;pthread_create(p+i,0,run,t+i);}for(int i=0;i<11;i++)pthread_join(p[i],0);
 qsort(res,R,sizeof(Res),cmp);printf("n=%d ns=%d\n",n,ns);int sh=R<12?R:12;if(SH){for(int i=0;i<R;i++)printf("%.1f ",res[i].s);puts("");return 0;}
 for(int r=0;r<sh;r++){printf("%.1f ",res[r].s);int pc=0;for(int i=0;i<n;i++){int cl=tok[i]>=1000;if(cl!=pc)putchar(cl?'[':']');pc=cl;putchar(97+(cl?tok[i]-1000:res[r].k[tok[i]]));}puts("");}
 printf("KEY");for(int i=0;i<ns;i++)printf(" %02d=%c",val[i],97+res[0].k[i]);puts("");}
