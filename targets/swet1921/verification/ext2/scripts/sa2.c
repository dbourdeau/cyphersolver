// Étape 2 : ordre des paires de colonnes (unités de 2 colonnes adjacentes fixées par l'étape 1).
// usage: sa2 table.f32 digits w restarts iters seed T0 T1 "c0,c1,c2,..."(ordre étape 1, w pair)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static float *TB; static int S,W,LIM; static int dv[4000]; static int lenc[64];
static uint64_t rs; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ur(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static double score(const int*ord){
  int start[64]; int acc=0; for(int k=0;k<W;k++){start[ord[k]]=acc;acc+=lenc[ord[k]];}
  int a=100,b=100; double s=0; int col=0,row=0; int x1=-1;
  for(int i=0;i<LIM;i++){
    int v=dv[start[col]+row]; col++; if(col==W){col=0;row++;}
    if(i&1){ int sg=(x1<0||v<0)?100:x1*10+v; s+=TB[(a*101+b)*101+sg]; a=b;b=sg; } else x1=v;
  }
  return s;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); TB=malloc(101*101*101*4); fread(TB,4,101*101*101,f); fclose(f);
  const char*d=argv[2]; S=strlen(d); for(int i=0;i<S;i++) dv[i]=(d[i]>='0'&&d[i]<='9')?d[i]-'0':-1;
  W=atoi(argv[3]); int R=atoi(argv[4]); long iters=atol(argv[5]); rs=atoll(argv[6])*2654435761ULL+88172645463325252ULL;
  double T0=atof(argv[7]),T1=atof(argv[8]);
  for(int c=0;c<W;c++) lenc[c]=(S-c+W-1)/W; LIM=S-S%2;
  int init[64],n=0; char*p=strdup(argv[9]); for(char*t=strtok(p,",");t;t=strtok(NULL,",")) init[n++]=atoi(t);
  int U=W/2; int g[64]; for(int k=0;k<W;k++) g[init[k]]=k; /* init[k]=grid col of block k -> g[col]=block */ int un[32][2]; for(int k=0;k<U;k++){un[k][0]=g[2*k];un[k][1]=g[2*k+1];}
  int best[64]; double bs=-1e9;
  for(int r=0;r<R;r++){
    int ou[32],fl[32]; for(int k=0;k<U;k++){ou[k]=k;fl[k]=0;}
    for(int i=U-1;i>0;i--){int j=rnd()%(i+1);int t=ou[i];ou[i]=ou[j];ou[j]=t;}
    int ord[64];
    #define BUILD(OU,FL,OUT) for(int k=0;k<U;k++){int u=OU[k]; OUT[un[u][FL[k]]]=2*k; OUT[un[u][1-FL[k]]]=2*k+1;}
    BUILD(ou,fl,ord); double cur=score(ord);
    for(long it=0;it<iters;it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      int tu[32],tf[32]; memcpy(tu,ou,sizeof(int)*U); memcpy(tf,fl,sizeof(int)*U);
      int m=rnd()%4,i=rnd()%U,j=rnd()%U;
      if(m==0){ if(i==j)continue; int t=tu[i];tu[i]=tu[j];tu[j]=t; t=tf[i];tf[i]=tf[j];tf[j]=t; }
      else if(m==1){ if(i==j)continue; int c=tu[i],cf=tf[i]; if(i<j){for(int k=i;k<j;k++){tu[k]=tu[k+1];tf[k]=tf[k+1];}}else{for(int k=i;k>j;k--){tu[k]=tu[k-1];tf[k]=tf[k-1];}} tu[j]=c;tf[j]=cf; }
      else if(m==2){ if(i>j){int t=i;i=j;j=t;} if(i==j)continue; while(i<j){int t=tu[i];tu[i]=tu[j];tu[j]=t; t=tf[i];tf[i]=tf[j];tf[j]=t; i++;j--;} }
      else { tf[i]^=1; }
      int o2[64]; BUILD(tu,tf,o2); double s=score(o2);
      if(s>=cur||ur()<exp((s-cur)/T)){memcpy(ou,tu,sizeof(int)*U);memcpy(fl,tf,sizeof(int)*U);cur=s; if(cur>bs){bs=cur;memcpy(best,o2,sizeof(int)*W);}}
    }
  }
  printf("%d %.4f",W,bs/(LIM/2)); for(int i=0;i<W;i++)printf(" %d",best[i]); printf("\n");
  return 0;
}
