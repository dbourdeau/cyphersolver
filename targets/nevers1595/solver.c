// Homophonic solver with letters, syllables, nulls (.) and unknown words (*). Windows threads; gcc -O3 solver.c -o solver.exe
// solver CORPUS RESTARTS MILLION_MOVES T0 T1 THREADS SEED 0 NULLCOST VALUESFILE WORDCOST ["sign=value,..."] < lines
// one line: name unit unit | unit ...   (| ends a passage)
// blind_runs.txt: solver corpus 8 25 3.5 0.8 4 77 0 2.5 solver_values.txt 2.5
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <windows.h>
#define A 22
#define NN 234256
static const char*AL="abcdefghilmnopqrstuxyz"; int ix[256]; float*P,*PT[6];
void lm(const char*fn){FILE*f=fopen(fn,"rb");fseek(f,0,2);long long n=ftell(f);rewind(f);unsigned char*s=malloc(n);fread(s,1,n,f);fclose(f);
 long long sz[7];sz[0]=1;for(int k=1;k<7;k++)sz[k]=sz[k-1]*A; float*prev=malloc(4);prev[0]=1.0/A;
 for(int k=1;k<=5;k++){unsigned*C=calloc(sz[k],4);long long h=0;int run=0;for(long long i=0;i<n;i++){int c=ix[s[i]];if(c<0){run=0;h=0;continue;}h=(h*A+c)%sz[k];if(++run>=k)C[h]++;}
  float*q=malloc(sz[k]*4);for(long long b=0;b<sz[k-1];b++){double t=0;int T=0;for(int c=0;c<A;c++){unsigned x=C[b*A+c];t+=x;T+=x>0;}long long lo=(k>1)?(b%(sz[k-2]))*A:0;
   for(int c=0;c<A;c++){double p0=k==1?prev[0]:prev[lo+c];q[b*A+c]=t? (C[b*A+c]+T*p0)/(t+T):p0;}}
  free(C);prev=q;PT[k]=q;}
 for(int k=1;k<=5;k++)for(long long i=0;i<sz[k];i++)PT[k][i]=logf(PT[k][i]);P=PT[5];free(s);}
#define MM 4000
#define SS 400
int tk[MM],M,S,cnt[SS],*ps[SS],segs[MM],sege[MM];char*nm[SS];
int R,TH;double xl[6000];double IT,T0,T1,LAM,NC;int SEED;
int V;char vs[400][8];int vl[400];unsigned char vc[400][8];float vp[400];float cum[400];short dt[16384];
typedef struct{double z;short k[SS];}Sol;Sol*best;
static const int pw[6]={1,22,484,10648,234256,5153632};double WC;int fx[SS];char fixs[4000];char wild[400];
static inline float cost(const short*k,int e){
 int v=k[tk[e]],n=vl[v];if(!n)return wild[v]?-WC:-NC;int ctx[4],m=0,stop=0;for(int j=e-1;j>=segs[e]&&m<4&&!stop;j--){int u=k[tk[j]];if(wild[u]){stop=1;break;}for(int q=vl[u]-1;q>=0&&m<4;q--)ctx[m++]=vc[u][q];}
 int h=0;for(int q=m-1;q>=0;q--)h=h*A+ctx[q];float z=0;for(int q=0;q<n;q++){int j=h*A+vc[v][q];z+=PT[m+1][j];if(m<4)m++;h=j%pw[m];}return z;}
DWORD WINAPI W(void*a){int id=(int)(size_t)a;int*st=calloc(MM,4),*li=malloc(4*MM);int stamp=0;
 for(int r=id;r<R;r+=TH){unsigned long long x=88172645463325252ULL*(r+1+SEED*1000ULL)+12345;
#define RN (x^=x<<13,x^=x>>7,x^=x<<17,(unsigned)(x>>20))
  for(int i=0;i<20;i++)RN;short k[SS];
  #define DRAW (dt[RN&16383])
  for(int i=0;i<S;i++)k[i]=fx[i]>=0?fx[i]:DRAW;double z=0;for(int e=0;e<M;e++)z+=cost(k,e);Sol b;b.z=z;memcpy(b.k,k,sizeof k);
  int Nv[400]={0};for(int i=0;i<S;i++)Nv[k[i]]+=cnt[i];
  #define X(n) (xl[n])
  for(int v=0;v<V;v++)z-=X(Nv[v]);b.z=z;
  long long N=(long long)(IT*1e6);double T=T0,f=pow(T1/T0,1.0/(N/1000));
  for(long long it=0;it<N;it++){if(it%1000==0&&it)T*=f;int i=RN%S,o=k[i],i2=-1,c,o2=0;if(fx[i]>=0)continue;if(RN%8==0){i2=RN%S;if(k[i2]==o||fx[i2]>=0)continue;c=k[i2];o2=c;}else c=(RN%3==0)?(int)(RN%V):DRAW;if(c==o)continue;
   stamp++;int n=0;for(int t=0;t<2;t++){int s=t?i2:i;if(s<0)break;for(int q=0;q<cnt[s];q++){int j=ps[s][q];int got=0;for(int e=j;e<sege[j];e++){if(st[e]!=stamp){st[e]=stamp;li[n++]=e;}if(e>j){int y=tk[e];got+=(y==i||y==i2)?0:wild[k[y]]?4:vl[k[y]];}if(got>=4)break;}}}
   double d=0;for(int q=0;q<n;q++)d-=cost(k,li[q]);k[i]=c;if(i2>=0)k[i2]=o;for(int q=0;q<n;q++)d+=cost(k,li[q]);
   int dn=cnt[i]-(i2>=0?cnt[i2]:0);d+=X(Nv[o])+X(Nv[c])-X(Nv[o]-dn)-X(Nv[c]+dn);
   if(d>=0||exp(d/T)*4294967296.0>RN){z+=d;Nv[o]-=dn;Nv[c]+=dn;if(z>b.z){b.z=z;memcpy(b.k,k,sizeof k);}}else{k[i]=o;if(i2>=0)k[i2]=o2;}}
  best[r]=b;}return 0;}
int cmp(const void*a,const void*b){double d=((Sol*)b)->z-((Sol*)a)->z;return d>0?1:d<0?-1:0;}
int main(int c,char**v){memset(ix,-1,sizeof ix);for(int i=0;i<A;i++)ix[(int)AL[i]]=i;lm(v[1]);R=atoi(v[2]);IT=atof(v[3]);T0=atof(v[4]);T1=atof(v[5]);TH=atoi(v[6]);SEED=atoi(v[7]);LAM=atof(v[8]);for(int i=1;i<6000;i++)xl[i]=i*log(i);NC=atof(v[9]);WC=atof(v[11]);if(c>12)strcpy(fixs,v[12]);
 FILE*f=fopen(v[10],"r");char w[32];float p;float s=0;while(fscanf(f,"%31s %f",w,&p)==2){if(w[0]=='*'){wild[V]=1;w[0]=0;}if(w[0]=='-')w[0]=0;strcpy(vs[V],w);vl[V]=strlen(w);for(int i=0;i<vl[V];i++)vc[V][i]=ix[(int)w[i]];s+=p;cum[V]=s;vp[V]=0;V++;}for(int i=0;i<V;i++)cum[i]/=s;for(int i=0,j=0;i<16384;i++){while(j<V-1&&cum[j]<(i+.5f)/16384)j++;dt[i]=j;}
 static char line[60000];while(fgets(line,60000,stdin)){char*t=strtok(line," \r\n");if(!t)continue;printf("## %s\n",t);M=S=0;int sg=0;memset(cnt,0,sizeof cnt);
  while((t=strtok(0," \r\n"))){if(*t=='|'){for(int e=sg;e<M;e++)sege[e]=M;sg=M;continue;}int i;for(i=0;i<S;i++)if(!strcmp(nm[i],t))break;if(i==S)nm[S++]=t;segs[M]=sg;tk[M++]=i;cnt[i]++;}for(int e=sg;e<M;e++)sege[e]=M;
  for(int i=0;i<S;i++){ps[i]=malloc(4*cnt[i]);int n=0;for(int j=0;j<M;j++)if(tk[j]==i)ps[i][n++]=j;}
  for(int i=0;i<S;i++)fx[i]=-1;{char tmp[4000];strcpy(tmp,fixs);char*q=tmp;while(*q){char*e=strchr(q,',');if(e)*e=0;char*g=strrchr(q,'=');*g=0;int a=-1,b=-1;for(int i=0;i<S;i++)if(!strcmp(nm[i],q))a=i;if(g[1]=='.'){for(int j=0;j<V;j++)if(!vl[j]&&!wild[j])b=j;}else for(int j=0;j<V;j++)if(!strcmp(vs[j],g+1)&&vl[j])b=j;if(a<0||b<0)fprintf(stderr,"bad %s %s\n",q,g+1);else fx[a]=b;if(!e)break;q=e+1;}}
  best=calloc(R,sizeof(Sol));HANDLE h[16];for(int i=0;i<TH;i++)h[i]=CreateThread(0,0,W,(void*)(size_t)i,0,0);WaitForMultipleObjects(TH,h,1,INFINITE);
  qsort(best,R,sizeof(Sol),cmp);printf("M=%d S=%d;",M,S);for(int r=0;r<R;r++){int n=0;for(int e=0;e<M;e++)n+=vl[best[r].k[tk[e]]];double z=-LAM*n;for(int e=0;e<M;e++){z+=cost(best[r].k,e);if(!vl[best[r].k[tk[e]]])z+=wild[best[r].k[tk[e]]]?WC:NC;}printf(" [%.0f n=%d %.3f]",best[r].z,n,z/n);}puts("");
  for(int r=0;r<R&&r<2;r++){for(int i=0;i<M;i++){if(i&&segs[i]==i)putchar('|');printf("%s",vs[best[r].k[tk[i]]]);if(!vl[best[r].k[tk[i]]])putchar(wild[best[r].k[tk[i]]]?'*':'.');}puts("");}
  for(int r=0;r<R;r++){printf("KEY %.0f",best[r].z);for(int i=0;i<S;i++)printf(" %s=%s",nm[i],wild[best[r].k[i]]?"*":vl[best[r].k[i]]?vs[best[r].k[i]]:".");puts("");}fflush(stdout);}
 return 0;}
