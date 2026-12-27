#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static float*Q;static uint64_t S;static inline uint32_t rn(){S^=S<<13;S^=S>>7;S^=S<<17;return S>>32;}static inline double ru(){return rn()/4294967296.;}
static int W[900][5],nW,ow[31][200],no[31],sq[8][400],ln[8],ns;static double KW;
static double fr[26]={8,1,3,3.5,16,1,1,1,7.5,.5,.1,5.5,3,7,5.5,3,.8,6.5,8,7,6,1.5,.1,.4,.3,.2};
static inline double w1(int w,const int*k){int h=0;for(int j=0;j<5;j++){int v=W[w][j];h=h*26+(v<100?v:k[v-100]);}return Q[h];}
static double keylm(const int*k){double t=0;for(int i=5;i<=30;i++){int h=0;for(int j=i-4;j<=i;j++)h=h*26+k[j];t+=Q[h];}return t;}
static double full(const int*k){double s=0;for(int w=0;w<nW;w++)s+=w1(w,k);return s+KW*keylm(k);}
static int rl(){double u=ru()*97;for(int i=0;i<26;i++){u-=fr[i];if(u<0)return i;}return 4;}
/* text part nparts nsurnames top */
static char fn[400][32],st[16000][32],sn[60000][16];static float sp[60000];static uint8_t*bl;static inline uint32_t H(uint64_t c){return (c*11400714819323198485ULL)>>35;}
typedef struct{float s;char k[32];char d[72];}R;static int cmp(const void*a,const void*b){float x=((R*)a)->s,y=((R*)b)->s;return x<y?1:x>y?-1:0;}
int main(int c,char**v){KW=0; Q=malloc(11881376*4);FILE*f=fopen("p5.bin","rb");fread(Q,4,11881376,f);fclose(f);f=fopen(v[1],"r");char b[4000];
 while(fgets(b,4000,f)){char*p=b;int in=0,n=0;while(*p&&*p!='\n'){if(*p=='['){in=1;p++;}else if(*p==']'){in=0;p++;}else if(*p==' ')p++;else if(in)sq[ns][n++]=100+strtol(p,&p,10);else sq[ns][n++]=*p++-97;}ln[ns++]=n;}
 for(int a=0;a<ns;a++)for(int i=0;i+4<ln[a];i++){int any=0;for(int j=0;j<5;j++)any|=sq[a][i+j]>=100;if(!any)continue;memcpy(W[nW],sq[a]+i,20);for(int j=0;j<5;j++)if(sq[a][i+j]>=100){int q=sq[a][i+j]-100;if(!no[q]||ow[q][no[q]-1]!=nW)ow[q][no[q]++]=nW;}nW++;}

 int part=atoi(v[2]),np=atoi(v[3]),mx=atoi(v[4]),top=atoi(v[5]),nf=0,nt=0,n=0;f=fopen("fn2.lst","r");while(fscanf(f,"%31s",fn[nf])==1)nf++;fclose(f);f=fopen("st2.lst","r");while(fscanf(f,"%31s",st[nt])==1)nt++;fclose(f);f=fopen("sn.lst","r");while(n<mx&&fscanf(f,"%15s %f",sn[n],&sp[n])==2)n++;fclose(f);
 bl=calloc(1<<26,1);char w[32];f=fopen("w7.lst","r");while(fscanf(f,"%31s",w)==1){uint64_t h=0;for(int i=0;i<7;i++)h=h*26+w[i]-97;uint32_t z=H(h);bl[z>>3]|=1<<(z&7);}fclose(f);
 static int sl[16000];static int by[40][16000],nb[40];for(int i=0;i<nt;i++){sl[i]=strlen(st[i]);by[sl[i]][nb[sl[i]]++]=i;}
 static R T[4100];int nT=0;long cnt=0,sur=0;float cut=-1e9;static const int o[7]={15,7,29,11,9,13,8};
 for(int q=part;q<n;q+=np){int ls=strlen(sn[q]);for(int a=0;a<nf;a++){int lf=strlen(fn[a]),L=lf+ls;char key[96];memcpy(key+1,fn[a],lf);memcpy(key+1+lf,sn[q],ls);
  for(int e=30;e<=34;e++){int l=e-L;if(l<3||l>26)continue;for(int z=0;z<nb[l];z++){char*s=st[by[l][z]];cnt++;uint64_t h=0;for(int i=0;i<7;i++){int p=o[i];h=h*26+(p<=L?key[p]:s[p-L-1])-97;}uint32_t y=H(h);if(!(bl[y>>3]>>(y&7)&1))continue;sur++;
   int k[31];for(int i=1;i<=30;i++)k[i]=(i<=L?key[i]:s[i-L-1])-97;double t=sp[q]*.7;for(int u=0;u<nW;u++){t+=w1(u,k);if((u&31)==31&&t<cut-0)break;}if(t<=cut)continue;
   R*x=&T[nT++];x->s=t;for(int i=1;i<=30;i++)x->k[i]=97+k[i];x->k[31]=0;snprintf(x->d,72,"%s+%s+%s",fn[a],sn[q],s);if(nT>=4000){qsort(T,nT,sizeof(R),cmp);nT=1000;cut=T[999].s;}}}}}
 qsort(T,nT,sizeof(R),cmp);for(int i=0;i<top&&i<nT;i++){printf("%.1f %s ",T[i].s,T[i].d);for(int a=0;a<ns;a++){for(int j=0;j<ln[a];j++){int x=sq[a][j];if(x>=100)putchar(T[i].k[x-100]-32);else if(j&&sq[a][j-1]>=100)putchar('.');}putchar('/');}puts("");}fprintf(stderr,"tested %ld word-ok %ld\n",cnt,sur);}
