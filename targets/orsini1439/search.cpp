// annealer, letter n-gram + word-bigram lattice. solve4 charlm N uni bi seq restarts it1 it2 seed np wp cp mu wordweight
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <cstdint>
#include <vector>
#include <string>
#include <unordered_map>
using namespace std;
#define A 21
#define M 22
static const char*AL="abcdefghilmnopqrstuxz-#";static const char*MV[M]={"che","que","con","per","non","et","de","da","di","ll","tt","ss","st","nn","in","la","le","lo","si","ui","ti","qu"};
static int ML[M],MC[M][4];static long OFF[9],PW[9];static float*lm;static int N;static uint64_t s0;
static inline uint64_t rn(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return s0;}static inline double ru(){return (rn()>>11)*(1.0/9007199254740992.0);}
static int seq[4000],L,K,cnt[300];static char nm[300][24];static double lpn,lpw,lpl,cp,mu,W,LG[4000];
struct T{int c[A];int id;};static vector<T> tr;static vector<float> lu,bo;
static vector<uint64_t> hk;static vector<float> hv;static uint64_t HM;
static float big(int a,int b){uint64_t k=((uint64_t)a<<32)|(uint32_t)b;uint64_t h=(k*0x9E3779B97F4A7C15ull)>>20&HM;while(hk[h]){if(hk[h]==k)return hv[h];h=(h+1)&HM;}return bo[a]+lu[b];}
static double lse(double a,double b){if(a<b)swap(a,b);return b<a-30?a:a+log1p(exp(b-a));}
static double wordscore(const int*x,const char*brk,int n){ // letters x[0..n), brk[i]=forced boundary before i
 static thread_local vector<vector<pair<int,double>>> st;st.assign(n+1,{});st[0].push_back({0,0.0});
 double cs[4001];cs[0]=0;for(int i=0;i<n;i++){long h=0;int m=0;for(int j=max(0,i-2);j<=i;j++){h=h*A+x[j];m++;}cs[i+1]=cs[i]+lm[OFF[m]+h];}
 double best0=-1e18;
 for(int i=0;i<n;i++){if(st[i].empty())continue;
  double tot=-1e18;for(auto&p:st[i])tot=lse(tot,p.second+bo[p.first]);
  int nd=0;for(int j=i;j<n&&j<i+18;j++){if(j>i&&brk[j])break;nd=tr[nd].c[x[j]];if(!nd)break;int id=tr[nd].id;if(!id)continue;double s=-1e18;for(auto&p:st[i])s=lse(s,p.second+big(p.first,id));st[j+1].push_back({id,s});}
  for(int j=i;j<n&&j<i+12;j++){if(j>i&&brk[j])break;double s=tot+lu[0]-0.9*fabs(j-i+1-6.0)*0.5-1.5+ (cs[j+1]-cs[i])-0.15*(j-i+1);auto&v=st[j+1];if(!v.empty()&&v[0].first==0)v[0].second=lse(v[0].second,s);else v.insert(v.begin(),{0,s});}
 }
 double r=-1e18;for(auto&p:st[n])r=lse(r,p.second);return r;}
static void expand(int*key,int*x,char*b,int&n){n=0;char f=0;for(int i=0;i<L;i++){int c=seq[i]>=1000?seq[i]-1000:key[seq[i]];if(c==A)continue;if(c==A+1){f=1;continue;}if(c>A+1){int m=c-A-2;for(int q=0;q<ML[m];q++){b[n]=f;f=0;x[n++]=MC[m][q];}}else{b[n]=f;f=0;x[n++]=c;}}}
static double lmscore(int*key){long h=0;int n=0;double s=0;for(int i=0;i<L;i++){int c=seq[i]>=1000?seq[i]-1000:key[seq[i]];if(c==A)continue;if(c==A+1){h=0;n=0;continue;}
 if(c>A+1){int m=c-A-2;for(int q=0;q<ML[m];q++){if(n<N)n++;h=(h*A+MC[m][q])%PW[n];s+=lm[OFF[n]+h];}continue;}
 if(n<N)n++;h=(h*A+c)%PW[n];if(seq[i]<1000)s+=lm[OFF[n]+h];}return s;}
static double em(int*key){int h[A+2+M]={0},t[A+2+M]={0};double s=0;for(int k=0;k<K;k++){h[key[k]]++;t[key[k]]+=cnt[k];s+=LG[cnt[k]];}
 for(int a=0;a<A+2+M;a++)if(h[a]){if(a>A+1)s-=mu*h[a];s+=LG[h[a]-1]-LG[t[a]+h[a]-1];if(h[a]>1&&a<A&&!strchr("aeiou",AL[a]))s-=cp*(h[a]-1);}
 int C=0;for(int k=0;k<K;k++)C+=cnt[k];s+=t[A]*lpn+t[A+1]*lpw+(C-t[A]-t[A+1])*lpl;return s;}
static double full(int*key,double w){double c=lmscore(key),e=em(key);if(w<=0)return c+e;int x[4000];char b[4000];int n;expand(key,x,b,n);return (1-w)*c+w*wordscore(x,b,n)+e;}
int main(int c,char**v){N=atoi(v[2]);PW[0]=1;OFF[1]=0;for(int i=1;i<=N;i++){PW[i]=PW[i-1]*A;OFF[i+1]=OFF[i]+PW[i];}long P=OFF[N+1];lm=(float*)malloc(P*4);FILE*f=fopen(v[1],"rb");if(!f||fread(lm,4,P,f)!=(size_t)P)return 1;fclose(f);
 double ep=getenv("EPS")?atof(getenv("EPS")):0;if(ep>0)for(int n=2;n<=N;n++)for(long q=0;q<PW[n];q++)lm[OFF[n]+q]=log((1-ep)*exp(lm[OFF[n]+q])+ep*exp(lm[q%A]));
 for(int m=0;m<M;m++){ML[m]=strlen(MV[m]);for(int q=0;q<ML[m];q++)MC[m][q]=strchr(AL,MV[m][q])-AL;}
 for(int i=1;i<4000;i++)LG[i]=LG[i-1]+log(i);
 {f=fopen(v[3],"r");int nv;double tot;if(fscanf(f,"%d %lf",&nv,&tot)!=2)return 2;T z;memset(&z,0,sizeof z);tr.push_back(z);lu.assign(nv+1,0);vector<double> cu(nv+1,0);char w[200];double in=0;for(int i=1;i<=nv;i++){double q;if(fscanf(f,"%199s %lf",w,&q)!=2)return 2;cu[i]=q;in+=q-0.7;lu[i]=log((q-0.7)/tot);int nd=0;for(char*p=w;*p;p++){int a=strchr(AL,*p)-AL;if(!tr[nd].c[a]){int t=tr.size();tr.push_back(z);tr[nd].c[a]=t;}nd=tr[nd].c[a];}tr[nd].id=i;}lu[0]=log(1-in/tot);fclose(f);
  f=fopen(v[4],"r");int nb;if(fscanf(f,"%d",&nb)!=1)return 2;uint64_t s=1;while(s<(uint64_t)nb*3)s<<=1;HM=s-1;hk.assign(s,0);hv.assign(s,0);vector<double> used(nv+1,0);vector<array<int,3>> bb(nb);for(auto&q:bb)if(fscanf(f,"%d %d %d",&q[0],&q[1],&q[2])!=3)return 2;fclose(f);
  for(auto&q:bb)used[q[0]]+=q[2]-0.8;bo.assign(nv+1,0);for(int i=1;i<=nv;i++)bo[i]=log(1-used[i]/(cu[i]+2));
  for(auto&q:bb){uint64_t k=((uint64_t)q[0]<<32)|(uint32_t)q[1];uint64_t h=(k*0x9E3779B97F4A7C15ull)>>20&HM;while(hk[h])h=(h+1)&HM;hk[h]=k;hv[h]=log((q[2]-0.8)/(cu[q[0]]+2)+exp(bo[q[0]]+lu[q[1]]));}}
 if(!strcmp(v[5],"-")){ // held-out test: lines on stdin
  char*ln=0;size_t z=0;while(getline(&ln,&z,stdin)>0){int x[4000],n=0;char b[4000]={0};for(char*p=ln;*p&&*p!='\n'&&n<400;p++){const char*q=strchr(AL,*p);if(q)x[n++]=q-AL;}double s=0;long h=0;int m=0;for(int i=0;i<n;i++){if(m<N)m++;h=(h*A+x[i])%PW[m];s+=lm[OFF[m]+h];}printf("%d letters: char %.3f word %.3f\n",n,s/n,wordscore(x,b,n)/n);}return 0;}
 f=fopen(v[5],"r");char w[200];while(fscanf(f,"%199s",w)==1){if(w[0]=='['){for(char*p=w+1;*p&&*p!=']';p++)seq[L++]=1000+(int)(strchr(AL,*p)-AL);}else{int k;for(k=0;k<K;k++)if(!strcmp(nm[k],w))break;if(k==K)strcpy(nm[K++],w);cnt[k]++;seq[L++]=k;}}
 int R=atoi(v[6]);long I1=atol(v[7]),I2=atol(v[8]);s0=88172645463325252ull^(strtoull(v[9],0,10)*0x9E3779B97F4A7C15ull);double np=atof(v[10]),wp=atof(v[11]);cp=atof(v[12]);mu=atof(v[13]);W=atof(v[14]);lpn=log(np);lpw=log(wp);lpl=log(1-np-wp);int top=A+2+M;
 static int fx[300];for(int k=0;k<K;k++)fx[k]=-1;if(getenv("FIX")){char b[4000];strcpy(b,getenv("FIX"));for(char*p=strtok(b," ");p;p=strtok(0," ")){char*e=strrchr(p,'=');*e=0;int val=-1;if(!e[2])val=strchr(AL,e[1])-AL;else for(int m=0;m<M;m++)if(!strcmp(MV[m],e+1))val=A+2+m;for(int k=0;k<K;k++)if(!strcmp(nm[k],p))fx[k]=val;}}
 int nf=0;for(int k=0;k<K;k++)nf+=fx[k]<0;
 for(int r=0;r<R;r++){int key[300],best[300];for(int k=0;k<K;k++)key[k]=fx[k]>=0?fx[k]:rn()%A;
  for(int ph=0;ph<2;ph++){double wt=ph?W:0;long I=ph?I2:I1;double T0=ph?2.5:6.0;if(nf<2)I=0;if(ph&&I1)memcpy(key,best,sizeof key);double s=full(key,wt),b=s;memcpy(best,key,sizeof key);
   for(long i=0;i<I;i++){double T=T0*pow(0.3/T0,(double)i/I);int k=rn()%K;if(fx[k]>=0)continue;int j=-1,o=key[k],oj=0;if(rn()%3==0){do j=rn()%K;while(fx[j]>=0);oj=key[j];key[k]=oj;key[j]=o;}else key[k]=rn()%top;
    double n=full(key,wt);if(n>=s||ru()<exp((n-s)/T)){s=n;if(s>b){b=s;memcpy(best,key,sizeof key);}}else{key[k]=o;if(j>=0)key[j]=oj;if(j==k)key[k]=o;}}
   if(ph||!I2){printf("%.2f\t",b);for(int i=0;i<L;i++){if(seq[i]>=1000)putchar('_');else if(best[seq[i]]>A+1)printf("(%s)",MV[best[seq[i]]-A-2]);else putchar(AL[best[seq[i]]]);}putchar('\t');for(int k=0;k<K;k++)if(best[k]>A+1)printf("%s=%s ",nm[k],MV[best[k]-A-2]);else printf("%s=%c ",nm[k],AL[best[k]]);putchar('\n');fflush(stdout);break;}}
 }}
