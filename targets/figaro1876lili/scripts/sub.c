// sub corpus cipherfile seconds seed penalty reverse  : 5-gram annealing; symbols any byte; '\n' separates messages; ' ' kept if corpus has spaces
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define N 27
static float *T; static int c5(const char*p){int r=0;for(int i=0;i<5;i++)r=r*N+(p[i]==' '?0:p[i]-96);return r;}
static unsigned long long S; static double U(){S^=S<<13;S^=S>>7;S^=S<<17;return (S>>11)/9007199254740992.0;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");fseek(f,0,2);long L=ftell(f);rewind(f);char*t=malloc(L+1);fread(t,1,L,f);t[L]=0;
 int n5=N*N*N*N*N;float*C[6];int pw=1;for(int k=1;k<=5;k++){pw*=N;C[k]=calloc(pw,4);}
 for(long i=0;i+5<=L;i++){int r=0;for(int k=0;k<5;k++){r=r*N+(t[i+k]==' '?0:t[i+k]-96);C[k+1][r]++;}}
 T=malloc(n5*4);float*P=malloc(N*4);for(int i=0;i<N;i++)P[i]=(C[1][i]+.5)/(L+14);float*Q=P;int sz=N;
 for(int k=2;k<=5;k++){int nz=sz*N;float*R=malloc(nz*4);int lo=sz/N;for(int r=0;r<nz;r++){int ctx=r/N;int back=r%sz;double a=k<4?5:3;R[r]=(C[k][r]+a*Q[back])/(C[k-1][ctx]+a);}Q=R;sz=nz;}
 for(int i=0;i<n5;i++)T[i]=log(Q[i]+1e-9);
 int sp=strchr(t,' ')!=0;char b[20000];f=fopen(v[2],"rb");int m=fread(b,1,19999,f);b[m]=0;int seq[20000],n=0,map[256],K=0;unsigned char sy[256];memset(map,-1,sizeof map);
 int rev=atoi(v[6]);char*ln=strtok(b,"\r\n");while(ln){int l=strlen(ln);if(sp){seq[n++]=-1;}for(int i=0;i<l;i++){unsigned char x=ln[rev?l-1-i:i];if(x==' '){if(sp)seq[n++]=-1;continue;}if(map[x]<0){map[x]=K;sy[K++]=x;}seq[n++]=map[x];}if(sp)seq[n++]=-1;else seq[n++]=-2;ln=strtok(0,"\r\n");}
 int g[20000][5],G=0;for(int i=0;i+5<=n;i++){int ok=1;for(int k=0;k<5;k++)if(seq[i+k]==-2)ok=0;if(ok){memcpy(g[G++],seq+i,20);}}
 static int by[256][20000],nb[256];for(int s=0;s<K;s++)for(int i=0;i<G;i++)for(int k=0;k<5;k++)if(g[i][k]==s){by[s][nb[s]++]=i;break;}
 S=atoi(v[4])*7919ULL+88172645463325252ULL;double pen=atof(v[5]),sec=atof(v[3]);clock_t t0=clock();double B=-1e9;int bk[256],runs=0,hits=0;float cur[20000],nv[20000];static int mark[20000],id=0;
 #define V(ii) ({int z_=(ii),r=0;for(int w_=0;w_<5;w_++){int x=g[z_][w_];r=r*N+(x<0?0:k[x]);}T[r];})
 while((double)(clock()-t0)/CLOCKS_PER_SEC<sec){int k[256],u[27]={0};double tot=0;int perm[26];for(int i=0;i<26;i++)perm[i]=i+1;for(int i=25;i>0;i--){int j=U()*(i+1);int x=perm[i];perm[i]=perm[j];perm[j]=x;}for(int s=0;s<K;s++){k[s]=perm[s%26];u[k[s]]++;}for(int i=0;i<G;i++)tot+=cur[i]=V(i);double rb=-1e9;int rk[256];int st=60000;
  for(int e=0;e<st;e++){double ta=5*pow(1-(double)e/st,1.5)+.2;int a=U()*K,o=-1,oa=k[a],ob=0;double dp=0;if(U()<.5){o=U()*K;if(k[o]==k[a])continue;ob=k[o];k[a]=ob;k[o]=oa;}else{int x=1+(int)(U()*26);if(x==oa)continue;dp=-pen*((u[x]>0)-(u[oa]>1));k[a]=x;}
   id++;int li[4000],nl=0;double de=dp;for(int q=0;q<nb[a];q++){int i=by[a][q];mark[i]=id;li[nl++]=i;}if(o>=0)for(int q=0;q<nb[o];q++){int i=by[o][q];if(mark[i]!=id)li[nl++]=i;}
   for(int q=0;q<nl;q++){nv[q]=V(li[q]);de+=nv[q]-cur[li[q]];}
   if(de>=0||U()<exp(de/ta)){if(o<0){u[oa]--;u[k[a]]++;}tot+=de;for(int q=0;q<nl;q++)cur[li[q]]=nv[q];if(tot>rb){rb=tot;memcpy(rk,k,sizeof k);}}else{k[a]=oa;if(o>=0)k[o]=ob;}}
  runs++;if(rb>B+.5){B=rb;hits=1;memcpy(bk,rk,sizeof rk);}else if(rb>B-.5)hits++;}
 printf("%s rev%d pen%.0f runs %d hits %d per5gram %.3f | ",v[1]+strlen(v[1])-5,rev,pen,runs,hits,B/G);for(int i=0;i<n;i++)putchar(seq[i]==-1?' ':seq[i]==-2?'/':bk[seq[i]]+96);printf("\n   key ");for(int s=0;s<K;s++)printf("%c=%c ",sy[s],bk[s]+96);puts("");}
