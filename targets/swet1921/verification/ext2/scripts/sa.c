// Recuit simulé de l'ordre des colonnes (SWET). usage: sa table.f32 digits w frac restarts iters seed [T0 T1]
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
  int a=100,b=100; double s=0; int p=0,np=LIM/2; int col=0,row=0; int x1=-1;
  for(int i=0;i<LIM;i++){
    int v=dv[start[col]+row]; col++; if(col==W){col=0;row++;}
    if(i&1){ int sg=(x1<0||v<0)?100:x1*10+v; s+=TB[(a*101+b)*101+sg]; a=b;b=sg; } else x1=v;
  }
  return s;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); TB=malloc(101*101*101*4); fread(TB,4,101*101*101,f); fclose(f);
  const char*d=argv[2]; S=strlen(d); for(int i=0;i<S;i++) dv[i]=(d[i]>='0'&&d[i]<='9')?d[i]-'0':-1;
  W=atoi(argv[3]); double frac=atof(argv[4]); int R=atoi(argv[5]); long iters=atol(argv[6]); rs=atoll(argv[7])*2654435761ULL+88172645463325252ULL;
  double T0=argc>8?atof(argv[8]):2.5, T1=argc>9?atof(argv[9]):0.08;
  int rows=(S+W-1)/W; for(int c=0;c<W;c++) lenc[c]=(S-c+W-1)/W;
  LIM=(int)(frac*S); LIM-=LIM%2; if(LIM<2)LIM=2;
  int best[64]; double bs=-1e9; int ord[64],trial[64];
  for(int r=0;r<R;r++){
    for(int i=0;i<W;i++) ord[i]=i; for(int i=W-1;i>0;i--){int j=rnd()%(i+1);int t=ord[i];ord[i]=ord[j];ord[j]=t;}
    double cur=score(ord);
    for(long it=0;it<iters;it++){
      double T=T0*pow(T1/T0,(double)it/iters);
      memcpy(trial,ord,sizeof(int)*W);
      int m=rnd()%5; int i=rnd()%W,j=rnd()%W; if(i==j)continue;
      if(m==0){int t=trial[i];trial[i]=trial[j];trial[j]=t;}
      else if(m==1){int c=trial[i]; if(i<j){for(int k=i;k<j;k++)trial[k]=trial[k+1];}else{for(int k=i;k>j;k--)trial[k]=trial[k-1];} trial[j]=c;}
      else if(m==2){if(i>j){int t=i;i=j;j=t;} while(i<j){int t=trial[i];trial[i]=trial[j];trial[j]=t;i++;j--;}}
      else { /* block move: cut L columns at i, reinsert at j */
        int L=2+rnd()%4; if(i+L>W) L=W-i; if(L<2) continue; int blk[8]; for(int k=0;k<L;k++)blk[k]=trial[i+k];
        int rest[64],nr=0; for(int k=0;k<W;k++) if(k<i||k>=i+L) rest[nr++]=trial[k];
        int pos=j; if(pos>nr)pos=nr; int q=0; for(int k=0;k<pos;k++)trial[q++]=rest[k]; for(int k=0;k<L;k++)trial[q++]=blk[k]; for(int k=pos;k<nr;k++)trial[q++]=rest[k];
        if(m==4 && L>=2){ int a2=0,b2=L-1; /* reversed block variant */ int base=pos; while(a2<b2){int t=trial[base+a2];trial[base+a2]=trial[base+b2];trial[base+b2]=t;a2++;b2--;} }
      }
      double s=score(trial);
      if(s>=cur||ur()<exp((s-cur)/T)){memcpy(ord,trial,sizeof(int)*W);cur=s;
        if(cur>bs){bs=cur;memcpy(best,ord,sizeof(int)*W);}}
    }
  }
  printf("%d %.4f",W,bs/(LIM/2)); for(int i=0;i<W;i++)printf(" %d",best[i]); printf("\n");
  return 0;
}
