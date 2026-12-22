// score = sum log P4(plain) + sum_signs n log(n/n_letter)  (homophonic likelihood)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int N,S,L,seq[5000],key[200],best[200],cnt[200],occ[200][3000],no[200]; float*lm; unsigned long long r;
static double U(){r^=r<<13;r^=r>>7;r^=r<<17;return (r>>11)/9007199254740992.0;}
static int stamp[5000],st;
static double g(int i){int a=key[seq[i]],b=key[seq[i-1]],c=key[seq[i-2]],d=key[seq[i-3]];return lm[((d*N+c)*N+b)*N+a];}
static double loc(int s,int s2){double t=0;st++;for(int q=0;q<2;q++){int x=q?s2:s;if(x<0)continue;for(int j=0;j<no[x];j++)for(int i=occ[x][j];i<occ[x][j]+4&&i<L;i++)if(i>=3&&stamp[i]!=st){stamp[i]=st;t+=g(i);}}return t;}
static double em(int*ln){double t=0;for(int a=0;a<N-1;a++)if(ln[a])t-=ln[a]*log(ln[a]);return t;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fread(&N,4,1,f);size_t M=(size_t)N*N*N*N;lm=malloc(M*4);fread(lm,4,M,f);fclose(f);
 f=fopen(v[2],"r");fscanf(f,"%d %d",&S,&L);for(int i=0;i<L;i++){fscanf(f,"%d",seq+i);if(seq[i]<S){cnt[seq[i]]++;}occ[seq[i]][no[seq[i]]++]=i;}
 r=88172645463325252ULL^(atoll(v[3])*2654435761ULL);for(int i=0;i<20;i++)U();int R=atoi(v[4]);double gb=-1e18;
 double C=0;for(int s=0;s<S;s++)if(cnt[s])C+=cnt[s]*log(cnt[s]);
 for(int q=0;q<R;q++){int ln[64]={0};key[S]=N-1;for(int s=0;s<S;s++){key[s]=U()*(N-1);ln[key[s]]+=cnt[s];}
  double cur=0;for(int i=3;i<L;i++)cur+=g(i);double E=em(ln);int IT=400000;
  for(int it=0;it<IT;it++){double T=6.0*pow(0.03,(double)it/IT);int s=U()*S,s2=-1,o=key[s],n;double a,b;
   if(U()<.5){s2=U()*S;if(key[s2]==o)continue;n=key[s2];}else{n=U()*(N-1);if(n==o)continue;}
   a=loc(s,s2);key[s]=n;ln[o]-=cnt[s];ln[n]+=cnt[s];if(s2>=0){key[s2]=o;ln[n]-=cnt[s2];ln[o]+=cnt[s2];}
   b=loc(s,s2);double E2=em(ln),d=b-a+E2-E;
   if(d>=0||U()<exp(d/T)){cur+=b-a;E=E2;if(cur+E>gb+1e-9){gb=cur+E;memcpy(best,key,sizeof key);}}
   else{key[s]=o;ln[n]-=cnt[s];ln[o]+=cnt[s];if(s2>=0){key[s2]=n;ln[o]-=cnt[s2];ln[n]+=cnt[s2];}}}}
 printf("best %.4f",(gb+C)/L);for(int s=0;s<S;s++)printf(" %d",best[s]);puts("");}
