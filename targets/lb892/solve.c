/* Many-to-one substitution solver. solve MODEL.bin A ORDER seqfile restarts seed ; seqfile: ints, -1 = break. Prints best mean logprob per scored gram and the key. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long s; static double U(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*(1.0/9007199254740992.0);}
int main(int c,char**v){int A=atoi(v[2]),O=atoi(v[3]),R=atoi(v[5]);s=88172645463325252ULL^(atoll(v[6])*2654435761ULL);
 long T=1;for(int i=0;i<O;i++)T*=A;float*lp=malloc(T*4);FILE*f=fopen(v[1],"rb");if(fread(lp,4,T,f)!=T)return 1;fclose(f);
 static int x[4000];int n=0,K=0;f=fopen(v[4],"r");while(fscanf(f,"%d",&x[n])==1){if(x[n]>=K)K=x[n]+1;n++;}
 static int g[4000][6];int G=0;for(int i=0;i+O<=n;i++){int ok=1;for(int j=0;j<O;j++)if(x[i+j]<0)ok=0;if(ok){memcpy(g[G],x+i,O*sizeof(int));G++;}}
 static int us[64][4000],nu[64];for(int k=0;k<K;k++)for(int i=0;i<G;i++)for(int j=0;j<O;j++)if(g[i][j]==k){us[k][nu[k]++]=i;break;}
 int key[64],bk[64];double best=-1e9;static float gs[4000];
 #define S(i) ({long q=0;for(int j=0;j<O;j++)q=q*A+key[g[i][j]];lp[q];})
 int N=60000;for(int r=0;r<R;r++){int cnt[64]={0};
  for(int k=0;k<K;k++){key[k]=k%A;} for(int k=K-1;k>0;k--){int j=U()*(k+1);int t=key[k];key[k]=key[j];key[j]=t;}
  for(int k=0;k<K;k++)cnt[key[k]]++;
  double sc=0;for(int i=0;i<G;i++){gs[i]=S(i);sc+=gs[i];}
  /* at most MX signs share a letter, and each extra one costs P; without this Latin collapses onto i */
  double P=4.0;int MX=K>2*A?3:2;
  for(int it=0;it<N;it++){double t=6.0*pow(0.03,(double)it/N);int a=U()*K,b=-1,oa=key[a],ob=0;double pd=0;
   if(U()<.75){b=U()*K;if(key[b]==oa)continue;ob=key[b];key[a]=ob;key[b]=oa;}else{int l=U()*A;if(l==oa||cnt[l]>=MX)continue;key[a]=l;pd=P*((cnt[l]>0)-(cnt[oa]>1));}
   double d=0;for(int z=0;z<nu[a];z++){int i=us[a][z];d+=S(i)-gs[i];}
   if(b>=0)for(int z=0;z<nu[b];z++){int i=us[b][z],h=0;for(int j=0;j<O;j++)if(g[i][j]==a)h=1;if(!h)d+=S(i)-gs[i];}
   if(d-pd>=0||U()<exp((d-pd)/t)){sc+=d;for(int z=0;z<nu[a];z++)gs[us[a][z]]=S(us[a][z]);if(b>=0)for(int z=0;z<nu[b];z++)gs[us[b][z]]=S(us[b][z]);else{cnt[oa]--;cnt[key[a]]++;}}
   else{key[a]=oa;if(b>=0)key[b]=ob;}}
  if(sc>best){best=sc;memcpy(bk,key,sizeof key);}}
 printf("%.4f",best/G);for(int k=0;k<K;k++)printf(" %d",bk[k]);puts("");return 0;}
