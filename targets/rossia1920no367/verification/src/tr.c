/* tr.c : recuit sur l'ordre des colonnes d'une transposition simple a colonnes
   (grille irreguliere : les N%W premieres colonnes du clair ont une ligne de plus ;
   bloc k du chiffre = colonne du clair p[k]). '.' ou '?' = signe inconnu (joker).
   Score : moyenne des log-prob 4-grammes valides. Usage :
   tr LM.bin CT.txt W restarts iters seed [perm-fixe "a,b,c"] */
#include "lm.h"
#define K 26
static float *T4; static int N, W; static unsigned char ct[4096], pl[4096];
static int L[64]; static float *T2; static double A[64][64];
static double score(const int *p){
  int off=0; for(int k=0;k<W;k++){int c=p[k]; for(int r=0;r<L[c];r++) pl[r*W+c]=ct[off+r]; off+=L[c];}
  double s=0; int n=0;
  for(int i=0;i+3<N;i++){ if(pl[i]>=K||pl[i+1]>=K||pl[i+2]>=K||pl[i+3]>=K) continue;
    s+=T4[((pl[i]*K+pl[i+1])*K+pl[i+2])*K+pl[i+3]]; n++; }
  return s/n;
}
int main(int ac,char**av){
  long sz; T4=lm_build(av[1],K,4,&sz);
  FILE*f=fopen(av[2],"r"); int ch; N=0;
  while((ch=fgetc(f))!=EOF){ if(ch>='a'&&ch<='z') ct[N++]=ch-'a'; else if(ch=='.'||ch=='?') ct[N++]=K; }
  fclose(f);
  W=atoi(av[3]); int R=atoi(av[4]); long IT=atol(av[5]); long seed=atol(av[6]);
  for(int c=0;c<W;c++) L[c]=N/W+(c<N%W);
  if(N%W==0){ T2=lm_build(av[1],K,2,&sz); int R0=N/W;
    for(int a=0;a<W;a++) for(int b=0;b<W;b++){ double s=0; int n=0; if(a==b){A[a][b]=-1e18;continue;}
      for(int r=0;r<R0;r++){ int x=ct[a*R0+r], y=ct[b*R0+r]; if(x<K&&y<K){ s+=T2[x*K+y]; n++; } }
      A[a][b]=n?s/n:-10; } }
  int p[64],q[64],best[64]; double gb=-1e9;
  if(ac>7){ /* evaluer un ordre donne */
    char*s=av[7]; for(int k=0;k<W;k++){p[k]=strtol(s,&s,10); if(*s==',')s++;}
    double v=score(p); printf("W=%d N=%d score %.4f\n",W,N,v);
    for(int i=0;i<N;i++){putchar(pl[i]<K?'a'+pl[i]:'?'); if(i%W==W-1)putchar('\n');} putchar('\n'); return 0; }
  for(int rs=0;rs<R;rs++){
    rng_t g; rng_seed(&g,seed,rs);
    for(int k=0;k<W;k++)p[k]=k;
    for(int k=W-1;k>0;k--){int j=rnd(&g)%(k+1);int t=p[k];p[k]=p[j];p[j]=t;}
    if(N%W==0 && (rs%2==0)){ /* depart glouton : chaine de blocs par affinite */
      int used[64]={0}, ord[64]; ord[0]=rnd(&g)%W; used[ord[0]]=1;
      for(int i=1;i<W;i++){ int cand[3]={-1,-1,-1}; double cv[3]={-1e18,-1e18,-1e18};
        for(int b=0;b<W;b++) if(!used[b]){ double v=A[ord[i-1]][b];
          for(int t=0;t<3;t++) if(v>cv[t]){ for(int u=2;u>t;u--){cv[u]=cv[u-1];cand[u]=cand[u-1];} cv[t]=v;cand[t]=b;break;} }
        int nc=0; for(int t=0;t<3;t++) if(cand[t]>=0) nc++;
        int pick=cand[(rnd(&g)%4==0)? rnd(&g)%nc : 0]; ord[i]=pick; used[pick]=1; }
      /* ord[i] = bloc place en colonne i du clair ; p[bloc]=colonne */
      for(int i=0;i<W;i++) p[ord[i]]=i; }
    double cur=score(p), lb=cur; int lbp[64]; memcpy(lbp,p,sizeof p);
    double T0=getenv("T0")?atof(getenv("T0")):0.02;
    for(long it=0;it<IT;it++){
      double temp=T0*(1.0-(double)it/IT)+1e-5;
      memcpy(q,p,sizeof(int)*W);
      int m=rnd(&g)%4, a=rnd(&g)%W, b=rnd(&g)%W;
      if(m==3){ int d=1+rnd(&g)%(W-1); for(int k=0;k<W;k++) q[k]=(p[k]+d)%W; goto ev; }
      if(a==b) continue; if(a>b){int t=a;a=b;b=t;}
      if(m==0){int t=q[a];q[a]=q[b];q[b]=t;}
      else if(m==1){for(int i=a,j=b;i<j;i++,j--){int t=q[i];q[i]=q[j];q[j]=t;}}
      else { /* deplacer un segment [a,b] a une autre place */
        int len=b-a+1; int tmp[64],seg[64]; memcpy(seg,q+a,len*sizeof(int)); int n=0;
        for(int i=0;i<W;i++) if(i<a||i>b) tmp[n++]=q[i];
        int pos=rnd(&g)%(n+1); int o=0; for(int i=0;i<pos;i++)q[o++]=tmp[i]; for(int i=0;i<len;i++)q[o++]=seg[i]; for(int i=pos;i<n;i++)q[o++]=tmp[i]; }
      ev:; double v=score(q);
      if(v>=cur || unif(&g)<exp((v-cur)/temp)){ memcpy(p,q,sizeof(int)*W); cur=v; if(v>lb){lb=v;memcpy(lbp,p,sizeof p);} }
    }
    if(lb>gb){gb=lb;memcpy(best,lbp,sizeof best);}
  }
  score(best);
  printf("W=%d N=%d best %.4f perm",W,N,gb); for(int k=0;k<W;k++)printf("%s%d",k?",":" ",best[k]);
  printf(" | "); for(int i=0;i<160&&i<N;i++)putchar(pl[i]<K?'a'+pl[i]:'?'); putchar('\n');
  return 0;
}
