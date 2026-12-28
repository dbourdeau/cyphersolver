// Homophonic annealer with incremental 4-gram scoring. usage: homo2 model.bin runs.txt restarts iters seed [fixed.txt]
// env T0 (start temp per gram-sum), prints best key and text
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static float *M; static int K,N,nr,sym[20000],runid[20000],valid[20000];
static int *aff[200], naff[200]; static int key[200],best[200],gbest[200],fixedk[200];
static int cnt[200], lc[26]; static double pu[26], LAM; static int NT;
static double klterm(){ double t=0; for(int l=0;l<26;l++) if(lc[l]) t+=lc[l]*log(pu[l]*NT/lc[l]); return LAM*t; }
static unsigned long long rs; static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double g(int i){ return M[((key[sym[i]]*26+key[sym[i+1]])*26+key[sym[i+2]])*26+key[sym[i+3]]]; }
static double partial(int s){ double t=0; for(int j=0;j<naff[s];j++) t+=g(aff[s][j]); return t; }
static double partial2(int s,int u){ // grams affected by s or u, deduped
  double t=0; for(int j=0;j<naff[s];j++) t+=g(aff[s][j]);
  for(int j=0;j<naff[u];j++){ int i=aff[u][j]; int dup=0; for(int k=0;k<4;k++) if(sym[i+k]==s){dup=1;break;} if(!dup) t+=g(i);} return t; }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); M=malloc(456976*4); fread(M,4,456976,f); fclose(f);
  f=fopen(argv[2],"r"); fscanf(f,"%d",&K); char line[100000]; fgets(line,sizeof line,f);
  while(fgets(line,sizeof line,f)){ char*p=strtok(line," \n"); int any=0; while(p){ sym[N]=atoi(p); runid[N]=nr; N++; any=1; p=strtok(NULL," \n"); } if(any) nr++; } fclose(f);
  int ng=0; for(int i=0;i+3<N;i++){ valid[i]=(runid[i]==runid[i+3]); ng+=valid[i]; }
  for(int s=0;s<K;s++){ aff[s]=malloc(sizeof(int)*4*N); naff[s]=0; for(int i=0;i+3<N;i++) if(valid[i]){ for(int k=0;k<4;k++) if(sym[i+k]==s){ aff[s][naff[s]++]=i; break; } } }
  { FILE*u=fopen("es_uni.txt","r"); for(int l=0;l<26;l++){ fscanf(u,"%lf",&pu[l]); if(pu[l]<1e-5) pu[l]=1e-5;} fclose(u); }
  LAM=getenv("LAM")?atof(getenv("LAM")):0; NT=N; for(int i=0;i<N;i++) cnt[sym[i]]++;
  int R=atoi(argv[3]); long IT=atol(argv[4]); rs=atoll(argv[5])*0x9E3779B97F4A7C15ULL+1; for(int i=0;i<20;i++) rnd();
  for(int s=0;s<K;s++) fixedk[s]=-1;
  if(argc>6){ f=fopen(argv[6],"r"); int s; char c; while(fscanf(f,"%d %c",&s,&c)==2) fixedk[s]=c-'a'; fclose(f); }
  double T0=getenv("T0")?atof(getenv("T0")):1.0; T0=T0*ng/100.0;
  double gb=-1e18;
  for(int r=0;r<R;r++){
    for(int s=0;s<K;s++) key[s]= fixedk[s]>=0?fixedk[s]: rnd()%26;
    memset(lc,0,sizeof lc); for(int q=0;q<K;q++) lc[key[q]]+=cnt[q];
    double cur=klterm(); for(int i=0;i+3<N;i++) if(valid[i]) cur+=g(i); double bs=cur; memcpy(best,key,sizeof key);
    for(long it=0;it<IT;it++){
      double T=T0*(1.0-(double)it/IT)+1e-3;
      int s=rnd()%K; if(fixedk[s]>=0) continue; int old=key[s];
      if(rnd()%5==0){ int u=rnd()%K; if(u==s||fixedk[u]>=0||key[u]==old) continue;
        double a=partial2(s,u)+klterm(); int ou=key[u]; lc[old]+=cnt[u]-cnt[s]; lc[ou]+=cnt[s]-cnt[u]; key[s]=ou; key[u]=old; double b=partial2(s,u)+klterm(); double d=b-a;
        if(d>=0 || exp(d/T) > (rnd()%1000000)/1e6) cur+=d; else { lc[old]-=cnt[u]-cnt[s]; lc[ou]-=cnt[s]-cnt[u]; key[u]=key[s]; key[s]=old; } }
      else { int nl=rnd()%26; if(nl==old) continue; double a=partial(s)+klterm(); lc[old]-=cnt[s]; lc[nl]+=cnt[s]; key[s]=nl; double b=partial(s)+klterm(); double d=b-a;
        if(d>=0 || exp(d/T) > (rnd()%1000000)/1e6) cur+=d; else { key[s]=old; lc[old]+=cnt[s]; lc[nl]-=cnt[s]; } }
      if(cur>bs){ bs=cur; memcpy(best,key,sizeof key); }
    }
    if(bs>gb){ gb=bs; memcpy(gbest,best,sizeof best); }
  }
  printf("BEST %.4f\nKEY ", gb/ng); for(int s=0;s<K;s++) printf("%c",'a'+gbest[s]); printf("\nTEXT ");
  int pr=0; for(int i=0;i<N;i++){ if(runid[i]!=pr){ printf(" | "); pr=runid[i]; } printf("%c",'a'+gbest[sym[i]]); } printf("\n");
}
