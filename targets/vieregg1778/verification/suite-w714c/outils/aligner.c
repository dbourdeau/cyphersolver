/* aligner.c : alignement global d'une suite de mots chiffres (et de mots en clair de la lettre) sur les mots du clair.
   Entree (stdin) : M, puis M mots du clair ; NV, puis NV lignes "a|b|c" (variantes admises d'une valeur, "-" = sans valeur) ;
   N, puis N mots chiffres : type(N/W) np, puis np fois "v<indice> compte" ou "=<lettres> 0" ; R, puis R permutations des NV valeurs.
   libre=1 (argument) : bouts du chiffre gratuits (clair partiel). Les bouts du clair sont toujours gratuits.
   Points : +1 par piece juste ; -0,6 par mot du clair saute ou mot chiffre sans mot ; -0,3 par mot du clair au-dela du premier.
   A egalite, le placement qui donne le plus de pieces justes comptees. Sortie : une ligne "accords" par permutation ; la premiere avec le detail. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MM 1500
#define NN 1500
#define PP 8
static char W[MM][64],*V[600][4];static int nv[600];
static char buf[4096];
static int M,NV,N,R,np[NN],ty[NN],pv[NN][PP],pc[NN][PP];static char lit[NN][PP][64];
static double T[NN+1][MM+1];static int bk[NN+1][MM+1];static char sp[MM][5][260];static int sl[MM][5];
static int *P;
static int egal(const char*v,const char*s,int l){int a=strlen(v);if(a==l&&!strncmp(v,s,l))return 1;
  return (!strcmp(v,"d")&&l==2&&s[0]=='d'&&s[1]=='e')||(!strcmp(v,"de")&&l==1&&s[0]=='d');}
static int juste(int i,int k,const char*s,int l){if(pv[i][k]<0)return egal(lit[i][k],s,l);
  int v=P[pv[i][k]];for(int q=0;q<nv[v];q++)if(egal(V[v][q],s,l))return 1;return 0;}
static double part(int i,const char*s,int l,int*cut){ /* meilleur partage ; cut = fins */
  static double F[PP+1][260];static int H[PP+1][260];int n=np[i];if(l<n)return -99;
  for(int k=0;k<=n;k++)for(int p=0;p<=l;p++)F[k][p]=-99;F[0][0]=0;
  for(int k=0;k<n;k++)for(int p=k;p<l;p++)if(F[k][p]>-50)for(int e=p+1;e<=l-(n-k-1);e++){
    if(n==1&&e<l)continue; if(k==n-1&&e<l)continue;
    int o=juste(i,k,s+p,e-p);double z=F[k][p]+(o?1+1e-6*pc[i][k]:0);if(z>F[k+1][e]){F[k+1][e]=z;H[k+1][e]=p;}}
  if(cut){int e=l;for(int k=n;k>0;k--){cut[k]=e;e=H[k][e];}cut[0]=0;}
  return F[n][l];}
int main(int ac,char**av){int libre=ac>1&&atoi(av[1]);
  if(scanf("%d",&M)!=1)return 1;for(int j=0;j<M;j++)if(scanf("%63s",W[j])!=1)return 1;
  if(scanf("%d",&NV)!=1)return 1;for(int v=0;v<NV;v++){if(scanf("%4095s",buf)!=1)return 1;nv[v]=0;if(strcmp(buf,"-"))for(char*t=strtok(buf,"|");t&&nv[v]<4;t=strtok(0,"|"))V[v][nv[v]++]=strdup(t);}
  if(scanf("%d",&N)!=1)return 1;for(int i=0;i<N;i++){char c;if(scanf(" %c %d",&c,&np[i])!=2)return 1;ty[i]=c;for(int k=0;k<np[i];k++){if(scanf("%4095s %d",buf,&pc[i][k])!=2)return 1;if(buf[0]=='v')pv[i][k]=atoi(buf+1);else{pv[i][k]=-1;strncpy(lit[i][k],buf+1,63);}}}
  for(int j=0;j<M;j++){sp[j][0][0]=0;for(int k=1;k<=4&&j+k<=M;k++){strcpy(sp[j][k],sp[j][k-1]);strcat(sp[j][k],W[j+k-1]);sl[j][k]=strlen(sp[j][k]);}}
  if(scanf("%d",&R)!=1)return 1;P=malloc(sizeof(int)*(NV+1));
  for(int r=0;r<R;r++){for(int v=0;v<NV;v++)if(scanf("%d",&P[v])!=1)return 1;
    for(int i=0;i<=N;i++)for(int j=0;j<=M;j++){T[i][j]=-1e9;bk[i][j]=-9;}
    for(int j=0;j<=M;j++){T[0][j]=0;bk[0][j]=-3;}
    for(int i=0;i<=N;i++){
      if(libre)for(int j=0;j<=M;j++)if(T[i][j]<0){T[i][j]=0;bk[i][j]=-3;}
      for(int j=0;j<=M;j++){if(T[i][j]<-1e8)continue;double s=T[i][j];
        if(j<M&&s-.6>T[i][j+1]){T[i][j+1]=s-.6;bk[i][j+1]=-1;}
        if(i<N){if(s-.6>T[i+1][j]){T[i+1][j]=s-.6;bk[i+1][j]=0;}
          int km=ty[i]=='W'?1:4;for(int k=1;k<=km&&j+k<=M;k++){double u=part(i,sp[j][k],sl[j][k],0);if(u<-50)continue;u+=s-.3*(k-1);if(u>T[i+1][j+k]){T[i+1][j+k]=u;bk[i+1][j+k]=k;}}}}}
    int bi=N,bj=0;double best=-1e9;for(int i=libre?0:N;i<=N;i++)for(int j=0;j<=M;j++)if(T[i][j]>best){best=T[i][j];bi=i;bj=j;}
    /* retour : accords comptes, exacts (sans lire les decimales) */
    int acc=0,i=bi,j=bj;static int deb[NN],kk[NN];for(int q=0;q<N;q++)deb[q]=-1;
    while(bk[i][j]!=-3){int b=bk[i][j];if(b==-1)j--;else if(b==0){i--;deb[i]=j;kk[i]=0;}else{i--;j-=b;deb[i]=j;kk[i]=b;int cut[PP+1];part(i,sp[j][b],sl[j][b],cut);
        for(int k=0;k<np[i];k++)if(pc[i][k]&&juste(i,k,sp[j][b]+cut[k],cut[k+1]-cut[k]))acc++;}}
    printf("%d\n",acc);
    if(r==0){printf("ETENDUE %d %d %d %d %.1f\n",i,bi,j,bj,best);for(int q=i;q<bi;q++){printf("%d %d %d",q,deb[q],kk[q]);int cut[PP+1];if(kk[q])part(q,sp[deb[q]][kk[q]],sl[deb[q]][kk[q]],cut);
        for(int k=0;k<np[q];k++){if(kk[q])printf(" %.*s:%d",cut[k+1]-cut[k],sp[deb[q]][kk[q]]+cut[k],juste(q,k,sp[deb[q]][kk[q]]+cut[k],cut[k+1]-cut[k]));else printf(" -:0");}printf("\n");}}
  }return 0;}
