// homophonic substitution solver, char 5-gram (interpolated), SA. usage: solve corpus tokens seed0 restarts iters
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#define A 21
static const char*AL="abcdefghilmnopqrstuxz";
static int m[256];static float*P[6];static int pw[6];
static int n,tok[4000],nt,types[256],idx[1200],cnt[256];static char fx[4000];
static int R,IT,HP=1;static double LG[4000];
static void lm(const char*f){FILE*F=fopen(f,"rb");static unsigned char b[6000000];int z=fread(b,1,6000000,F);fclose(F);memset(m,-1,sizeof m);
 for(int i=0;i<A;i++){m[(int)AL[i]]=i;}m['j']=m['y']=m['i'];m['v']=m['u'];
 int*s=malloc(4*z),L=0;for(int i=0;i<z;i++){int c=b[i];if(c>='A'&&c<='Z')c+=32;if(c==0xC3){int d=b[++i];c=(d>=0xA0&&d<=0xA5)?'a':(d>=0xA8&&d<=0xAB)?'e':(d>=0xAC&&d<=0xAF)?'i':(d>=0xB2&&d<=0xB6)?'o':(d>=0xB9&&d<=0xBC)?'u':0;}if(c<128&&m[c]>=0)s[L++]=m[c];}
 pw[0]=1;for(int k=1;k<6;k++)pw[k]=pw[k-1]*A;
 for(int k=1;k<=5;k++){int*C=calloc(pw[k],4);for(int i=0;i+k<=L;i++){int h=0;for(int j=0;j<k;j++)h=h*A+s[i+j];C[h]++;}
  P[k]=malloc(4L*pw[k]);for(int h=0;h<pw[k];h+=A){int t=0,u=0;for(int a=0;a<A;a++){t+=C[h+a];u+=C[h+a]>0;}for(int a=0;a<A;a++){double lo=k==1?1.0/A:P[k-1][(h+a)%pw[k-1]];P[k][h+a]=t?(C[h+a]+u*lo)/(t+u):lo;}}free(C);}
 for(int k=1;k<=5;k++)for(int h=0;h<pw[k];h++)P[k][h]=logf(P[k][h]);free(s);}
static double score(int*key,int*cn){int h=0,l=0,since=99;double s=0;int c=0;for(int i=0;i<n;i++){if(tok[i]==-1){h=0;l=0;since=99;continue;}int x;if(fx[i]){x=tok[i];since++;}else{x=key[tok[i]];since=0;}if(l<5)l++;h=(h%pw[4])*A+x;if(since<5){s+=P[l][h%pw[l]];c++;}}if(cn)*cn=c;if(HP){int H[A]={0},N[A]={0};for(int i=0;i<nt;i++){H[key[i]]++;N[key[i]]+=cnt[i];}for(int a=0;a<A;a++)if(H[a])s+=LG[H[a]]-LG[N[a]+H[a]];}return s;}
typedef struct{unsigned long long s;double b;int k[256];}Th;
static unsigned rnd(Th*t){t->s^=t->s<<13;t->s^=t->s>>7;t->s^=t->s<<17;return(t->s>>16)&0x7fffffff;}
static void*run(void*v){Th*t=v;t->b=-1e9;int k[256];for(int r=0;r<R;r++){for(int i=0;i<nt;i++)k[i]=rnd(t)%A;double s=score(k,0);for(int i=0;i<IT;i++){double T=6*pow(0.05,(double)i/IT);int a=rnd(t)%nt,b=rnd(t)%nt,oa=k[a],ob=k[b];if(rnd(t)%3)k[a]=rnd(t)%A;else{k[a]=ob;k[b]=oa;}double q=score(k,0);if(q>=s||exp((q-s)/T)>(rnd(t)%1000000)/1e6)s=q;else{k[a]=oa;k[b]=ob;if(a==b)k[a]=oa;}if(s>t->b+1e-6){t->b=s;memcpy(t->k,k,sizeof k);}}}return 0;}
int main(int c,char**v){for(int i=1;i<4000;i++)LG[i]=lgamma(i);if(!strcmp(v[3],"key"))HP=0;lm(v[1]);FILE*f=fopen(v[2],"r");char w[64];memset(idx,-1,sizeof idx);
 while(fscanf(f,"%63s",w)==1){if(w[0]=='|')tok[n++]=-1;else if(w[0]>='a'&&w[0]<='z'){for(char*p=w;*p;p++){fx[n]=1;tok[n++]=m[(int)*p];}}else{int x=atoi(w);if(idx[x]<0){idx[x]=nt;types[nt++]=x;}cnt[idx[x]]++;tok[n++]=idx[x];}}
 if(!strcmp(v[3],"key")){ // apply: solve corpus tokens key keyfile nperm seed
  FILE*g=fopen(v[4],"r");int K[1200];memset(K,-1,sizeof K);int a;char l;while(fscanf(g,"%d %c",&a,&l)==2)K[a]=m[(int)l];
  int k[256],kn[256],q=0,miss=0;for(int i=0;i<nt;i++){k[i]=K[types[i]];if(k[i]<0){miss+=cnt[i];}else kn[q++]=i;}
  int o=0;for(int i=0;i<n;i++)if(!fx[i]&&tok[i]>=0&&k[tok[i]]<0)tok[i]=-1; // unknown code = break
  int cn;double s=score(k,&cn);Th t={.s=88172645463325252ULL^(atoll(v[6])*2654435761ULL)};int N=atoi(v[5]);double mx=-1e9,sm=0,s2=0;int ge=0;
  // control: permute the letters among ALL codes of the key file
  int all[1200],na=0;for(int i=0;i<1200;i++)if(K[i]>=0)all[na++]=i;
  for(int r=0;r<N;r++){int pe[1200];for(int i=0;i<na;i++)pe[i]=K[all[i]];for(int i=na-1;i>0;i--){int j=rnd(&t)%(i+1),z=pe[i];pe[i]=pe[j];pe[j]=z;}int K2[1200];for(int i=0;i<na;i++)K2[all[i]]=pe[i];int k2[256];for(int i=0;i<nt;i++)k2[i]=k[i]<0?0:K2[types[i]];double x=score(k2,0);if(x>mx)mx=x;if(x>=s)ge++;sm+=x;s2+=x*x;}
  printf("score %.2f per %.4f n %d missing_tokens %d | perm N %d mean %.2f sd %.2f max %.2f ge %d\n",s,s/cn,cn,miss,N,sm/N,sqrt(s2/N-sm*sm/N/N),mx,ge);return 0;}
 R=atoi(v[4]);IT=atoi(v[5]);pthread_t p[10];static Th t[10];for(int i=0;i<10;i++){t[i].s=88172645463325252ULL^((atoll(v[3])*10+i+1)*2654435761ULL);pthread_create(p+i,0,run,t+i);}int b=0;for(int i=0;i<10;i++){pthread_join(p[i],0);if(t[i].b>t[b].b)b=i;}
 int cn;score(t[b].k,&cn);printf("best %.2f per %.4f cn %d types %d | threads",t[b].b,t[b].b/cn,cn,nt);for(int i=0;i<10;i++)printf(" %.1f",t[i].b);puts("");
 int st=0;for(int i=0;i<n;i++){if(tok[i]<0){printf(" | ");continue;}if(fx[i]!=st){putchar(fx[i]?'{':'}');st=fx[i];}putchar(AL[fx[i]?tok[i]:t[b].k[tok[i]]]);}puts("");
 printf("KEY");for(int i=0;i<nt;i++)printf(" %d%c",types[i],AL[t[b].k[i]]);puts("");}
