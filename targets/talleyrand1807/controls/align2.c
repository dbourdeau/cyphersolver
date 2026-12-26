/* Joint segmentation of a clear text by a sequence of code groups.
   cc -O2 -o align align.c -lm
   align train GROUPS TEXT SEED SWEEPS SHUFFLE FREEEND  -> prints the score, the consistency measure, and one line per group
   align hold  GROUPS TEXT KEY NCTRL FREESTART          -> places the frozen key in held-out text; prints agreement and controls
   GROUPS: numbers separated by blanks. TEXT: words separated by blanks. KEY: "number value uses agreeing" per line. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define MG 1400
#define MT 6000
#define ML 15            /* longest value: 14 letters */
#define W 700            /* half width of the band, letters */
#define ALPHA 0.6
static int G[MG], ng, nt; static char T[MT+1]; static int we[MT+1];
static uint64_t rs; static double U(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)/9007199254740992.0; }
/* length prior: null .02, then peaked on 2-5 letters */
static double pl[ML]={.02,.07,.17,.16,.14,.11,.09,.07,.05,.04,.03,.02,.015,.01,.005};
static double base[MT+1][ML];
static double TW[ML];  /* 12 per letter: letters left unread cost as much as letters read */
static int id[4096], nid; static int gi[MG];
typedef struct { char v[ML]; int c; } E;
static E tab[MG][MG/8]; static int nt_[MG], tot[MG];
static void loadg(const char*f){ FILE*h=fopen(f,"r"); int x; while(fscanf(h,"%d",&x)==1) G[ng++]=x; fclose(h); }
static void loadt(const char*f){ FILE*h=fopen(f,"r"); char w[64]; we[0]=1; while(fscanf(h,"%63s",w)==1){ int l=strlen(w); memcpy(T+nt,w,l); nt+=l; we[nt]=1; } fclose(h); T[nt]=0; }
static void mkbase(void){ for(int L=0;L<ML;L++) TW[L]=pow(12.0,L); for(int i=0;i<=nt;i++) for(int L=0;L<ML;L++){ if(i+L>nt){base[i][L]=0;continue;}
  double b=pl[L]*pow(12.0,-L); int cr=0; for(int k=i+1;k<i+L;k++) cr+=we[k];
  if(cr){ if(!(we[i]&&we[i+L])) b*=.02; b*=pow(.25,cr); }           /* phrases only as whole words */
  if(L){ if(we[i]&&we[i+L]) b*=3; else if(!we[i]&&!we[i+L]) b*=.4; } base[i][L]=b; } }
static int cnt(int g,const char*s,int L){ for(int k=0;k<nt_[g];k++) if((int)strlen(tab[g][k].v)==L&&!memcmp(tab[g][k].v,s,L)) return tab[g][k].c; return 0; }
static void add(int g,const char*s,int L,int d){ tot[g]+=d; for(int k=0;k<nt_[g];k++) if((int)strlen(tab[g][k].v)==L&&!memcmp(tab[g][k].v,s,L)){ tab[g][k].c+=d; return; }
  if(nt_[g]>=MG/8) return; memcpy(tab[g][nt_[g]].v,s,L); tab[g][nt_[g]].v[L]=0; tab[g][nt_[g]++].c=d; }
static double F[MG+1][2*W+1]; static int lo[MG+1];
static int cut[MG+1], best[MG+1];
static double joint(void){ double s=0; for(int g=0;g<nid;g++){ nt_[g]=0; tot[g]=0; }
  for(int j=0;j<ng;j++){ int i=cut[j],L=cut[j+1]-i,g=gi[j]; s+=log((cnt(g,T+i,L)+ALPHA*base[i][L]+1e-300)/(tot[g]+ALPHA)); add(g,T+i,L,1);} return s; }
static int train(int sweeps,int freeend){
  double r=freeend? 3.55 : (double)nt/ng;
  for(int j=0;j<=ng;j++){ int c=(int)(r*j); lo[j]=c-W; }
  double bs=-1e300; int have=0;
  for(int g=0;g<nid;g++){nt_[g]=0;tot[g]=0;}
  for(int s=0;s<sweeps;s++){
    double t=s<sweeps*0.8? 0.35+0.65*s/(sweeps*0.8) : 1+3.0*(s-sweeps*0.8)/(sweeps*0.2);
    memset(F,0,sizeof F); if(0-lo[0]>=0) F[0][0-lo[0]]=1;
    static double P[2*W+1][ML];
    for(int j=0;j<ng;j++){ int g=gi[j]; double sum=0; int own=have?cut[j]:-1, oL=have?cut[j+1]-cut[j]:0;
      for(int a=0;a<=2*W;a++){ double f=F[j][a]; if(f<=0) continue; int i=lo[j]+a; if(i<0||i>nt) continue;
        for(int L=0;L<ML&&i+L<=nt;L++){ int b=i+L-lo[j+1]; if(b<0||b>2*W) continue;
          int c=have?cnt(g,T+i,L):0; if(have&&oL==L&&!memcmp(T+own,T+i,L)) c--; if(c<0)c=0;
          double p=TW[L]*(c+ALPHA*base[i][L])/((have?tot[g]-1:0)+ALPHA); if(p<=0) continue; F[j+1][b]+=f*pow(p,t); } }
      for(int b=0;b<=2*W;b++) if(F[j+1][b]>sum) sum=F[j+1][b]; if(sum<=0) return -1; for(int b=0;b<=2*W;b++) F[j+1][b]/=sum; }
    int nc[MG+1]; int e;
    if(freeend){ double z=0; for(int b=0;b<=2*W;b++) z+=F[ng][b]; double u=U()*z; int b=0; for(;b<2*W;b++){ u-=F[ng][b]; if(u<=0)break; } e=b+lo[ng]; } else { e=nt; if(e-lo[ng]<0||e-lo[ng]>2*W||F[ng][e-lo[ng]]<=0) return -1; }
    nc[ng]=e;
    for(int j=ng-1;j>=0;j--){ int g=gi[j]; double q[ML],z=0; int own=have?cut[j]:-1,oL=have?cut[j+1]-cut[j]:0;
      for(int L=0;L<ML;L++){ q[L]=0; int i=e-L; if(i<0) continue; int a=i-lo[j]; if(a<0||a>2*W||F[j][a]<=0) continue;
        int c=have?cnt(g,T+i,L):0; if(have&&oL==L&&!memcmp(T+own,T+i,L)) c--; if(c<0)c=0;
        double p=TW[L]*(c+ALPHA*base[i][L])/((have?tot[g]-1:0)+ALPHA); if(p>0) q[L]=F[j][a]*pow(p,t); z+=q[L]; }
      if(z<=0) return -1; double u=U()*z; int L=0; for(;L<ML-1;L++){ u-=q[L]; if(u<=0)break; } while(q[L]<=0&&L>0)L--; e-=L; nc[j]=e; }
    memcpy(cut,nc,sizeof(int)*(ng+1)); have=1; double J=joint(); J+=cut[ng]*log(12.0); if(J>bs){ bs=J; memcpy(best,cut,sizeof best);} }
  memcpy(cut,best,sizeof cut); joint(); return 0; }
/* held-out placement */
static char KV[4096][32]; static int KN[4096];
static double hold(const char v[][32], int slack, int*pm,int*pd,int*pn,int show){
  static double D[MG+1][MT+1]; static signed char B[MG+1][MT+1];
  for(int j=0;j<=ng;j++) for(int i=0;i<=nt;i++) D[j][i]=-1e18;
  for(int i=0;i<=slack&&i<=nt;i++) D[0][i]=0;
  for(int j=0;j<ng;j++){ const char*k=v[G[j]]; int kl=strlen(k);
    for(int i=0;i<=nt;i++){ if(D[j][i]<-1e17) continue; for(int L=0;L<ML&&i+L<=nt;L++){ double s;
      if(kl){ int p=0; while(p<L&&p<kl&&T[i+p]==k[p])p++; int m=L>kl?L:kl; s=2.0*p-m; }
      else s=L==0?-1:-0.15*abs(L-3);
      if(D[j][i]+s>D[j+1][i+L]){ D[j+1][i+L]=D[j][i]+s; B[j+1][i+L]=L; } } } }
  int i=nt,m=0,d=0,n=0; static int L_[MG];
  if(D[ng][nt]<-1e17){ *pm=0;*pd=1;*pn=0; return 0; }
  for(int j=ng;j>0;j--){ int L=B[j][i]; L_[j-1]=L; i-=L; }
  for(int j=0;j<ng;j++){ const char*k=v[G[j]]; int kl=strlen(k),L=L_[j]; if(kl){ int p=0; while(p<L&&p<kl&&T[i+p]==k[p])p++; m+=p; d+=L>kl?L:kl; n++; }
    if(show) printf("H %d %.*s %s\n",G[j],L,T+i,kl?k:"?"); i+=L; }
  *pm=m;*pd=d;*pn=n; return D[ng][nt]; }
int main(int c,char**a){
  loadg(a[2]); loadt(a[3]);
  if(!strcmp(a[1],"train")){ rs=88172645463325252ULL+1000003ULL*atoi(a[4]); for(int k=0;k<20;k++)U();
    if(atoi(a[6])) for(int i=ng-1;i>0;i--){ int k=(int)(U()*(i+1)); int x=G[i];G[i]=G[k];G[k]=x; }
    memset(id,-1,sizeof id); for(int j=0;j<ng;j++){ if(id[G[j]]<0) id[G[j]]=nid++; gi[j]=id[G[j]]; }
    mkbase(); int r=train(atoi(a[5]),atoi(a[7])); if(r){ printf("FAIL\n"); return 1; }
    int rep=0,ok=0,let=0; for(int j=0;j<ng;j++){ int L=cut[j+1]-cut[j],n=cnt(gi[j],T+cut[j],L),q=0; for(int k=0;k<nt_[gi[j]];k++) if(tab[gi[j]][k].c>q)q=tab[gi[j]][k].c; if(tot[gi[j]]>1){ rep++; if(L&&n==q&&n>1){ ok++; let+=L; } } }
    printf("SCORE %.2f MEASURE %d OF %d LETTERS %d END %d OF %d\n",joint()+cut[ng]*log(12.0),ok,rep,let,cut[ng],nt);
    if(!atoi(a[6])) for(int j=0;j<ng;j++) printf("A %d %.*s %d\n",G[j],cut[j+1]-cut[j],T+cut[j],cut[j]);
  } else { FILE*h=fopen(a[4],"r"); int x,u,w,n=0; char s[32]; static int ks[4096]; while(fscanf(h,"%d %31s %d %d",&x,s,&u,&w)==4){ strcpy(KV[x],s); ks[n++]=x; } fclose(h);
    int m,d,k; hold(KV,atoi(a[6]),&m,&d,&k,1); double A=(double)m/d; printf("KEY %d HELD-OUT GROUPS %d COVERED %d AGREEMENT %d/%d = %.4f\n",n,ng,k,m,d,A);
    int N=atoi(a[5]); double mx=0,sm=0,sq=0; rs=0x9E3779B97F4A7C15ULL; for(int r=0;r<N;r++){ static char V[4096][32]; memcpy(V,KV,sizeof V); for(int i=n-1;i>0;i--){ int q=(int)(U()*(i+1)); char t[32]; strcpy(t,V[ks[i]]); strcpy(V[ks[i]],V[ks[q]]); strcpy(V[ks[q]],t); }
      int m2,d2,k2; hold(V,atoi(a[6]),&m2,&d2,&k2,0); double z=(double)m2/d2; if(z>mx)mx=z; sm+=z; sq+=z*z; }
    double mu=sm/N,sd=sqrt(sq/N-mu*mu); printf("CONTROLS %d MAX %.4f MEAN %.4f SD %.4f Z %.1f\n",N,mx,mu,sd,(A-mu)/sd); }
  return 0; }
