// substitution annealer with word gaps: stream of fixed letters (0..K-1) and cipher symbols (100+s)
// symbols map to letters 0..KL-1 (KL=K-1: no symbol maps to the gap). prior: -BETA*sum_l max(0,cnt_l-1)^2
// usage: anns lm.bin restarts iters seed T0 BETA [fixfile] < job ; job: n tokens... ns
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s=88172645463325252ULL;static inline uint64_t rn(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static inline double ru(){return (rn()>>11)*(1.0/9007199254740992.0);}
int K,O,KL,n,ns,T[8000];double BETA=0;int cntL[64];float*L;int pos[256][2000],np_[256];int fixed[256];
static inline double win(const int*c,int i){int idx=0;for(int j=i-O+1;j<=i;j++)idx=idx*K+c[j];return L[idx];}
static double pen(int m){return m>1?(double)(m-1)*(m-1):0;}
int main(int a,char**v){FILE*f=fopen(v[1],"rb");int R=atoi(v[2]),I=atoi(v[3]);s^=(uint64_t)atoi(v[4])*0x9E3779B97F4A7C15ULL;double T0=atof(v[5]);BETA=atof(v[6]);
 fread(&K,4,1,f);fread(&O,4,1,f);KL=K-1;long N=1;for(int i=0;i<O;i++)N*=K;L=malloc(N*4);fread(L,4,N,f);fclose(f);
 if(scanf("%d",&n)!=1)return 1;for(int i=0;i<n;i++)scanf("%d",T+i);scanf("%d",&ns);
 for(int q=0;q<ns;q++)fixed[q]=-1;
 if(a>7){FILE*g=fopen(v[7],"r");int q,l;while(fscanf(g,"%d %d",&q,&l)==2)fixed[q]=l;fclose(g);}
 for(int i=0;i<n;i++)if(T[i]>=100){int q=T[i]-100;pos[q][np_[q]++]=i;}
 // pad: treat positions before start as gap
 double best=-1e18;int bk[256];
 for(int r=0;r<R;r++){int k[256],c[8000];for(int q=0;q<ns;q++)k[q]=fixed[q]>=0?fixed[q]:rn()%KL;
  memset(cntL,0,sizeof cntL);for(int q=0;q<ns;q++)cntL[k[q]]++;
  double pr=0;for(int l=0;l<KL;l++)pr-=BETA*pen(cntL[l]);
  double cur=pr;for(int i=0;i<n;i++)c[i]=T[i]<100?T[i]:k[T[i]-100];for(int i=O-1;i<n;i++)cur+=win(c,i);
  double rb=cur;int rk[256];memcpy(rk,k,sizeof k);
  for(int it=0;it<I;it++){double t=T0*pow(0.01,(double)it/I);
   int q=rn()%ns;if(fixed[q]>=0)continue;int old=k[q];int q2=-1,old2=0;
   if(rn()%2==0){q2=rn()%ns;if(q2==q||fixed[q2]>=0)continue;old2=k[q2];if(old2==old)continue;k[q]=old2;k[q2]=old;}
   else{int nw=rn()%KL;if(nw==old)continue;k[q]=nw;}
   double d=0;
   if(q2<0){d+=-BETA*(pen(cntL[old]-1)-pen(cntL[old]))-BETA*(pen(cntL[k[q]]+1)-pen(cntL[k[q]]));}
   static int touched[20000],mark[8000];int nt=0;
   int qs[2]={q,q2};
   for(int z=0;z<2;z++){int qq=qs[z];if(qq<0)continue;for(int m=0;m<np_[qq];m++){int p=pos[qq][m];for(int e=p;e<p+O&&e<n;e++){if(e<O-1)continue;if(mark[e]!=it+1){mark[e]=it+1;touched[nt++]=e;}}}}
   for(int y=0;y<nt;y++)d-=win(c,touched[y]);
   for(int z=0;z<2;z++){int qq=qs[z];if(qq<0)continue;for(int m=0;m<np_[qq];m++)c[pos[qq][m]]=k[qq];}
   for(int y=0;y<nt;y++)d+=win(c,touched[y]);
   if(d>=0||ru()<exp(d/t)){cur+=d;if(q2<0){cntL[old]--;cntL[k[q]]++;}if(cur>rb){rb=cur;memcpy(rk,k,sizeof k);}}
   else{k[q]=old;if(q2>=0)k[q2]=old2;for(int z=0;z<2;z++){int qq=qs[z];if(qq<0)continue;for(int m=0;m<np_[qq];m++)c[pos[qq][m]]=k[qq];}}
  }
  printf("%.4f",rb);for(int q=0;q<ns;q++)printf(" %d",rk[q]);printf("\n");fflush(stdout);
 }
}
