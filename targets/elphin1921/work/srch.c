// srch MODE(m|p) keysfile textfile(one line, | separates messages) nshuf seed  : m = 26-letter map, p = 25-letter Playfair square
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
static float *T; static char (*K)[27]; static long nk; static int L; static signed char tx[4096]; static int seg[4096]; static int mode;
static const char*A25="ABCDEFGHIKLMNOPQRSTUVWXYZ";
static double sc(const char*key,const signed char*c,signed char*o){
  if(mode=='m'){for(int i=0;i<L;i++)o[i]=c[i]<0?-1:key[c[i]]-'A';}
  else{int pos[26];for(int i=0;i<25;i++)pos[key[i]-'A']=i;pos[9]=pos[8];
    for(int i=0;i<L;){ if(i+1>=L||seg[i+1]!=seg[i]){o[i]=-1;i++;continue;}
      int a=c[i],b=c[i+1]; if(a<0||b<0){o[i]=o[i+1]=-1;i+=2;continue;}
      int p=pos[a],q=pos[b],ra=p/5,ca=p%5,rb=q/5,cb=q%5,x,y;
      if(ra==rb){x=ra*5+(ca+4)%5;y=rb*5+(cb+4)%5;}else if(ca==cb){x=((ra+4)%5)*5+ca;y=((rb+4)%5)*5+cb;}else{x=ra*5+cb;y=rb*5+ca;}
      o[i]=key[x]-'A';o[i+1]=key[y]-'A';i+=2;}}
  double s=0;int n=0;for(int i=0;i+3<L;i++){if(seg[i]!=seg[i+3])continue;if(o[i]<0||o[i+1]<0||o[i+2]<0||o[i+3]<0)continue;
    s+=T[((o[i]*26+o[i+1])*26+o[i+2])*26+o[i+3]];n++;} return n?s/n:-99;}
typedef struct{int id,nsh,nt,seed;}Job; static double res[100000]; static long resk[100000];
static void*w(void*v){Job*j=v;for(int s=j->id;s<j->nsh;s+=j->nt){signed char c[4096],o[4096];memcpy(c,tx,L);unsigned long long r=(unsigned long long)(j->seed+s)*6364136223846793005ULL+1442695040888963407ULL;
   int ix[4096],n=0;for(int i=0;i<L;i++)if(c[i]>=0)ix[n++]=i;
   for(int i=n-1;i>0;i--){r^=r<<13;r^=r>>7;r^=r<<17;int q=r%(i+1);signed char t=c[ix[i]];c[ix[i]]=c[ix[q]];c[ix[q]]=t;}
   double b=-99;long bk=0;for(long k=0;k<nk;k++){double x=sc(K[k],c,o);if(x>b){b=x;bk=k;}}res[s]=b;resk[s]=bk;}return 0;}
int main(int ac,char**av){mode=av[1][0];T=malloc(26*26*26*26*4);FILE*f=fopen("quad.bin","rb");fread(T,4,456976,f);fclose(f);
 f=fopen(av[2],"r");K=malloc(4000000L*27);char l[256];while(fgets(l,256,f)){l[strcspn(l,"\t\n")]=0;strncpy(K[nk++],l,26);}fclose(f);
 f=fopen(av[3],"r");char b[8192];fgets(b,8192,f);int g=0;for(char*p=b;*p&&*p!='\n';p++){if(*p=='|'){g++;continue;}tx[L]=*p=='?'?-1:*p-'A';seg[L++]=g;}
 int ns=atoi(av[4]),sd=atoi(av[5]);
 int top=8;double bs[8];long bk[8];for(int i=0;i<top;i++)bs[i]=-99;signed char o[4096];
 for(long k=0;k<nk;k++){double x=sc(K[k],tx,o);if(x>bs[top-1]){int i=top-1;while(i>0&&bs[i-1]<x){bs[i]=bs[i-1];bk[i]=bk[i-1];i--;}bs[i]=x;bk[i]=k;}}
 for(int i=0;i<top;i++){sc(K[bk[i]],tx,o);printf("T %.3f %ld ",bs[i],bk[i]);for(int q=0;q<L;q++){if(q&&seg[q]!=seg[q-1])putchar('|');putchar(o[q]<0?'?':o[q]+'A');}putchar('\n');}
 int nt=12;pthread_t t[12];Job j[12];for(int i=0;i<nt;i++){j[i]=(Job){i,ns,nt,sd};pthread_create(t+i,0,w,j+i);}for(int i=0;i<nt;i++)pthread_join(t[i],0);
 double m=-99,mean=0;int ge=0;for(int i=0;i<ns;i++){if(res[i]>m)m=res[i];mean+=res[i];if(res[i]>=bs[0])ge++;}
 if(ns)printf("CONTROLS n=%d best %.3f mean %.3f at-or-above-target %d margin %.3f\n",ns,m,mean/ns,ge,bs[0]-m);}
