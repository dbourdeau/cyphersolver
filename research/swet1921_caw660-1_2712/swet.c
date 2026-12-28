// eval: swet T.f32 eval  < lines "W o0..oW-1 digits"  -> score ; sa: swet T.f32 sa digits W restarts iters seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static float TB[1030301]; static int dv[4000],S,W;
static uint64_t rs; static inline uint64_t rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ur(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
static double score(const int*ord){ int st[64],acc=0; for(int k=0;k<W;k++){st[ord[k]]=acc;acc+=(S-ord[k]+W-1)/W;}
 int a=100,b=100,x=-1,c=0,r=0; double s=0; int n=S&~1;
 for(int i=0;i<n;i++){int v=dv[st[c]+r]; if(++c==W){c=0;r++;} if(i&1){int g=(x<0||v<0)?100:10*x+v; s+=TB[(a*101+b)*101+g];a=b;b=g;} else x=v;} return s;}
static void load(const char*d){S=strlen(d);for(int i=0;i<S;i++)dv[i]=(d[i]>='0'&&d[i]<='9')?d[i]-'0':-1;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb"); if(fread(TB,4,1030301,f)!=1030301)return 1; fclose(f);
 if(v[2][0]=='e'){int o[64];char d[5000];while(scanf("%d",&W)==1){for(int i=0;i<W;i++)if(scanf("%d",o+i)!=1)return 1;if(scanf("%4999s",d)!=1)return 1;load(d);printf("%.5f\n",score(o)/(S/2));}return 0;}
 load(v[3]);W=atoi(v[4]);int R=atoi(v[5]);long it=atol(v[6]);rs=atoll(v[7])*2654435761ULL+88172645463325252ULL;for(int i=0;i<20;i++)rnd();
 int best[64];double bs=-1e9;int o[64],t[64];
 for(int r=0;r<R;r++){for(int i=0;i<W;i++)o[i]=i;for(int i=W-1;i>0;i--){int j=rnd()%(i+1),q=o[i];o[i]=o[j];o[j]=q;}
  double cur=score(o);
  for(long k=0;k<it;k++){double T=6.0*pow(0.4/6.0,(double)k/it);memcpy(t,o,sizeof o);int m=rnd()%5,i=rnd()%W,j=rnd()%W;if(i==j)continue;
   if(m==0){int q=t[i];t[i]=t[j];t[j]=q;}
   else if(m==4){ // swap two column labels pairs (grid pairs)
     int A=(rnd()%(W/2))*2,B=(rnd()%(W/2))*2;if(A==B)continue;int e=(W&1)?rnd()%2:0;A+=e;B+=e;if(A+1>=W||B+1>=W)continue;for(int q=0;q<W;q++){if(t[q]==A)t[q]=B;else if(t[q]==B)t[q]=A;else if(t[q]==A+1)t[q]=B+1;else if(t[q]==B+1)t[q]=A+1;}}
   else if(m==3){ // move a run of grid columns: relabel
     int L=1+rnd()%6,a=rnd()%(W-L+1),b=rnd()%(W-L+1);if(a==b)continue;int seq[64],n=0,u=0,inv[64];for(int q=0;q<W;q++)if(q<a||q>=a+L){if(n==b)for(int z=0;z<L;z++)seq[n++]=a+z;seq[n++]=q;}if(n<W)for(int z=0;z<L;z++)seq[n++]=a+z;(void)u;for(int q=0;q<W;q++)inv[seq[q]]=q;for(int q=0;q<W;q++)t[q]=inv[t[q]];}
   else {int q=t[i];if(i<j)for(int z=i;z<j;z++)t[z]=t[z+1];else for(int z=i;z>j;z--)t[z]=t[z-1];t[j]=q;}
   double s=score(t);if(s>=cur||ur()<exp((s-cur)/T)){memcpy(o,t,sizeof o);cur=s;if(cur>bs){bs=cur;memcpy(best,o,sizeof o);}}}}
 printf("%.5f %d",bs/(S/2),W);for(int i=0;i<W;i++)printf(" %d",best[i]);puts("");return 0;}
