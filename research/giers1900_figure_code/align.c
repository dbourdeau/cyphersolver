// Joint alignment of code units with letter strings (Dirichlet-process score), block sampling with cooling.
// Input: number of documents; for each: N M, N unit numbers (0-999), M sign codes (letter 0-31, 40 full stop, 41 comma), M word-start flags.
// Arguments: seed, restarts, rounds, [q: score only]. Output: best score, then the cuts.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MD 48
#define MN 420
#define MM 1400
#define ML 11
typedef unsigned long long u64;
static int ND,N[MD],M[MD],U[MD][MN],T[MD][MM],W[MD][MM],B[MD][MN+1],best[MD][MN+1];
static u64 K[MD][MM][ML+1]; static double P[MD][MM][ML+1];
static u64 rs; static double rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)/9007199254740992.0;}
static const double AL=0.15, LC=2.85, CR=2.5;
static double LP[ML+1];
#define MO 64
static int nocc[1000],od[1000][MO],oi[1000][MO];
static void prep(){
  double w[ML+1]={0,.10,.24,.24,.15,.10,.06,.04,.03,.02,.01,.01};
  for(int l=1;l<=ML;l++)LP[l]=log(w[l]);
  for(int d=0;d<ND;d++)for(int a=0;a<M[d];a++)for(int l=1;l<=ML;l++){
    K[d][a][l]=0;P[d][a][l]=-1e9; if(a+l>M[d])continue;
    int s=a,e=a+l; while(s<e&&T[d][s]>=40)s++; while(e>s&&T[d][e-1]>=40)e--;
    if(s==e){ if(l==1){K[d][a][l]=1000+T[d][a];P[d][a][l]=T[d][a]==40?-3.2:-4.0;} continue;}
    u64 h=1469598103934665603ULL;int L=0,c=0,bad=0;
    for(int q=s;q<e;q++){ if(T[d][q]>=40){bad=1;break;} h=(h^(T[d][q]+1))*1099511628211ULL;L++; if(q>s&&W[d][q])c++;}
    if(bad)continue; K[d][a][l]=h|(1ULL<<63);
    P[d][a][l]=LP[L]-LC*L-CR*c-0.7*(l-L);
  }
}
static double total(){
  double E=0;
  for(int u=0;u<1000;u++){int n=nocc[u];if(!n)continue; u64 k[MO];int c[MO],m=0;double p[MO];
    for(int o=0;o<n;o++){int d=od[u][o],i=oi[u][o],a=B[d][i],l=B[d][i+1]-a;u64 q=K[d][a][l];int z;for(z=0;z<m;z++)if(k[z]==q)break;
      if(z==m){k[m]=q;c[m]=0;p[m]=P[d][a][l];m++;} else if(P[d][a][l]>p[z])p[z]=P[d][a][l];
      E+=log((c[z]+(c[z]?0:AL*exp(p[z]>-600?p[z]:-600)))/(o+AL)); c[z]++;}
  }
  return E;
}
static double *F;
static void block(int d,double Te){
  int n=N[d],m=M[d],bw=m/4+40; if(bw>150)bw=150;
  #define FF(i,a) F[(i)*(MM+1)+(a)]
  for(int i=0;i<=n;i++)for(int a=0;a<=m;a++)FF(i,a)=-1e18;
  FF(0,0)=0;
  static double S[MN][ML+1];
  for(int i=0;i<n;i++){
    int u=U[d][i],no=0;u64 k[MO];
    for(int o=0;o<nocc[u];o++){int e=od[u][o],j=oi[u][o];if(e==d&&j==i)continue;if(e>=ND)continue;if(B[e][0]<0)continue;k[no++]=K[e][B[e][j]][B[e][j+1]-B[e][j]];}
    int ce=(int)((double)i*m/n);
    for(int a=ce-bw<0?0:ce-bw;a<=ce+bw&&a<m;a++){double f=FF(i,a);if(f<-1e17)continue;
      for(int l=1;l<=ML&&a+l<=m;l++){double p=P[d][a][l];if(p<-1e8)continue;int c=0;u64 q=K[d][a][l];for(int z=0;z<no;z++)if(k[z]==q)c++;
        double w=log((c+AL*exp(p))/(no+AL))/Te; double g=f+w,h=FF(i+1,a+l);
        if(h<-1e17)FF(i+1,a+l)=g;else{double x=g>h?g:h,y=g>h?h:g;FF(i+1,a+l)=x+log1p(exp(y-x));}}}
  }
  if(FF(n,m)<-1e17)return;
  int a=m;B[d][n]=m;
  for(int i=n-1;i>=0;i--){
    int u=U[d][i],no=0;u64 k[MO];
    for(int o=0;o<nocc[u];o++){int e=od[u][o],j=oi[u][o];if(e==d&&j==i)continue;if(B[e][0]<0)continue;if(e==d){continue;}k[no++]=K[e][B[e][j]][B[e][j+1]-B[e][j]];}
    (void)no;(void)k;
    double r=-1e18,g[ML+1];
    // same neighbours as in the forward pass: previous state kept in OB
    for(int l=1;l<=ML;l++){g[l]=-1e18;if(a-l<0)continue;double f=FF(i,a-l);if(f<-1e17)continue;double p=P[d][a-l][l];if(p<-1e8)continue;
      int c=0,n2=0;u64 q=K[d][a-l][l];extern int OB[MD][MN+1];
      for(int o=0;o<nocc[u];o++){int e=od[u][o],j=oi[u][o];if(e==d&&j==i)continue;if(OB[e][0]<0)continue;n2++;if(K[e][OB[e][j]][OB[e][j+1]-OB[e][j]]==q)c++;}
      g[l]=f+log((c+AL*exp(p))/(n2+AL))/Te; if(g[l]>r)r=g[l];}
    double s=0;for(int l=1;l<=ML;l++)if(g[l]>-1e17)s+=exp(g[l]-r);
    double x=rnd()*s;int L=0;for(int l=1;l<=ML;l++)if(g[l]>-1e17){L=l;x-=exp(g[l]-r);if(x<=0)break;}
    a-=L;B[d][i]=a;
  }
  (void)S;
}
int OB[MD][MN+1];
int main(int c,char**v){
  rs=atoll(v[1])*2654435761ULL+88172645463325252ULL;int R=atoi(v[2]),IT=atoi(v[3]);int quiet=c>4;
  if(scanf("%d",&ND)!=1)return 1;
  for(int d=0;d<ND;d++){if(scanf("%d %d",&N[d],&M[d])!=2)return 1;for(int i=0;i<N[d];i++){scanf("%d",&U[d][i]);int u=U[d][i];if(nocc[u]<MO){od[u][nocc[u]]=d;oi[u][nocc[u]++]=i;}}
    for(int i=0;i<M[d];i++)scanf("%d",&T[d][i]);for(int i=0;i<M[d];i++)scanf("%d",&W[d][i]);}
  F=malloc(sizeof(double)*(MN+1)*(MM+1));prep();double bE=-1e18;
  for(int r=0;r<R;r++){
    for(int d=0;d<ND;d++)B[d][0]=-1;
    for(int t=0;t<IT;t++){double Te=t<IT*0.8?2.2-1.9*t/(IT*0.8):0.3;
      for(int d=0;d<ND;d++){memcpy(OB,B,sizeof B);block(d,Te);if(B[d][0]!=0){printf("FAILED\n");return 0;}}
      if(t>IT/2){double E=total();if(E>bE){bE=E;memcpy(best,B,sizeof B);}}}
  }
  printf("%.3f\n",bE);
  if(!quiet)for(int d=0;d<ND;d++){for(int i=0;i<=N[d];i++)printf("%d ",best[d][i]);printf("\n");}
}
