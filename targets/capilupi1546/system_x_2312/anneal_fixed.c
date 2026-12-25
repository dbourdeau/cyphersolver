// recuit : codes 1-2 chiffres, plus longue correspondance. usage: solve lm.bin in.txt seed iters restarts
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define A 23
#define NS 16
static float *lm; // A^4 log p(d|abc)
static int t[4000],n; // symboles 0..15, -1 coupure
typedef struct{signed char s[NS]; signed char p[10][10];}K; // p=-1 pas de code ; valeur 0..20, 21=nul
static unsigned long long r; static double U(){r^=r<<13;r^=r>>7;r^=r<<17;return (r>>11)/9007199254740992.0;}
static double PC=4.0; static double uni[A];
static int np_(K*k){int c=0;for(int i=0;i<10;i++)for(int j=0;j<10;j++)c+=k->p[i][j]>=0;return c;}
static int F[64][2],nf; static void fix(K*k){for(int i=0;i<nf;i++){int a=F[i][0];if(a<100)k->s[a]=F[i][1];else k->p[(a-100)/10][(a-100)%10]=F[i][1];}}
static double score(K*k){fix(k);
  int cs[NS]={0},cp[10][10]={{0}}; int h[A+1]={0};
  for(int i=0;i<NS;i++)if(k->s[i]>=0&&i<14)h[(int)k->s[i]]++;
  for(int i=0;i<10;i++)for(int j=0;j<10;j++)if(k->p[i][j]>=0)h[(int)k->p[i][j]]++;
  double lh[A+1];for(int i=0;i<=A;i++)lh[i]=h[i]?log(h[i]):0;
  double S=0;int a=21,b=21,c=21; // 21 = bord
  for(int i=0;i<n;){int x=t[i];
    if(x<0){a=b=c=21;i++;continue;}
    int v; if(x<10&&i+1<n&&t[i+1]>=0&&t[i+1]<10&&k->p[x][t[i+1]]>=0){v=k->p[x][t[i+1]];i+=2;}else{v=k->s[x];i++;}
    S-=lh[v];
    if(v==21){S-=3.0;continue;}
    S+=lm[((a*A+b)*A+c)*A+v];a=b;b=c;c=v;}
  return S-PC*np_(k);}
static void show(K*k,double s){printf("S %.2f np %d\nKEY",s,np_(k));
 for(int i=0;i<14;i++)printf(" s%d=%c",i,k->s[i]==21?'_':"abcdefghilmnopqrstuxz"[(int)k->s[i]]);
 for(int i=0;i<10;i++)for(int j=0;j<10;j++)if(k->p[i][j]>=0)printf(" %d%d=%c",i,j,k->p[i][j]==21?'_':"abcdefghilmnopqrstuxz"[(int)k->p[i][j]]);
 printf("\nTXT ");for(int i=0;i<n;){int x=t[i];if(x<0){putchar('|');i++;continue;}int v;if(x<10&&i+1<n&&t[i+1]>=0&&t[i+1]<10&&k->p[x][t[i+1]]>=0){v=k->p[x][t[i+1]];i+=2;}else{v=k->s[x];i++;}
  if(v!=21)putchar("abcdefghilmnopqrstuxz"[v]);}
 puts("");}
int main(int c,char**v){
 lm=malloc(sizeof(float)*A*A*A*A);FILE*f=fopen(v[1],"rb");if(fread(lm,4,A*A*A*A,f)!=A*A*A*A)return 1;fclose(f);
 f=fopen(v[2],"r");while(n<4000&&fscanf(f,"%d",&t[n])==1)n++;fclose(f);
 r=88172645463325252ULL^(atoll(v[3])*0x9E3779B97F4A7C15ULL);long it=atol(v[4]);int rs=atoi(v[5]);
 for(int i=6;i<c;i++){char*q=v[i];char*e=strchr(q,'=');int L=e[1]=='_'?21:(e[1]=='-'?-1:(int)(strchr("abcdefghilmnopqrstuxz",e[1])-"abcdefghilmnopqrstuxz"));int a=q[0]=='s'?atoi(q+1):100+atoi(q);F[nf][0]=a;F[nf++][1]=L;}
 K best;double bs=-1e18;
 for(int R=0;R<rs;R++){K k;memset(&k,-1,sizeof k);for(int i=0;i<NS;i++)k.s[i]=(int)(U()*21);
  for(int q=0;q<14;q++)k.p[(int)(U()*10)][(int)(U()*10)]=(int)(U()*21);
  double s=score(&k);K kb=k;double sb=s;
  for(long i=0;i<it;i++){double T=12.0*pow(0.6/12.0,(double)i/it);K q=k;double u=U();
   int L=U()<0.03?21:(int)(U()*21);
   if(u<0.25)q.s[(int)(U()*14)]=L;
   else if(u<0.5){int x=U()*10,y=U()*10;q.p[x][y]=L;}
   else if(u<0.68){int x=U()*10,y=U()*10,z=0;while(q.p[x][y]<0&&z++<60){x=U()*10;y=U()*10;}q.p[x][y]=-1;}
   else if(u<0.8){int x=U()*14,y=U()*14;signed char z=q.s[x];q.s[x]=q.s[y];q.s[y]=z;}
   else{ // echange entre deux codes quelconques, ou déplacement d'une paire
    signed char*P[120];int m=0;for(int x=0;x<14;x++)P[m++]=&q.s[x];for(int x=0;x<100;x++)if(((signed char*)q.p)[x]>=0)P[m++]=&((signed char*)q.p)[x];
    if(u<0.92){int x=U()*m,y=U()*m;signed char z=*P[x];*P[x]=*P[y];*P[y]=z;}
    else if(m>14){int x=14+(int)(U()*(m-14));signed char z=*P[x];int e=U()*100;if(((signed char*)q.p)[e]<0){*P[x]=-1;((signed char*)q.p)[e]=z;}}}
   double e=score(&q);if(e>=s||U()<exp((e-s)/T)){k=q;s=e;if(s>sb){sb=s;kb=k;}}}
  printf("R%d %.2f\n",R,sb);fflush(stdout);if(sb>bs){bs=sb;best=kb;}}
 show(&best,bs);}
