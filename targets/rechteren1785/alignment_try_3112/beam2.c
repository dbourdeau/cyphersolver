#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct{double s;int par;int L;uint64_t h;}C;
static int cmp(const void*a,const void*b){double x=((C*)a)->s,y=((C*)b)->s;return x<y?1:x>y?-1:0;}
static uint64_t mix(uint64_t x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;x^=x>>31;return x;}
/* rep[i]: index of the repeated type of group i or -1; R repeated types; P n x (K+1) probabilities, ids string ids */
int beam(int m,int n,int K,int R,const double*P,const int*ids,const int*rep,double alpha,int cap,int band,const int*anc,int*ends,double*score){
 int W=K+1;double*lp=malloc(n*W*8);for(int i=0;i<n*W;i++)lp[i]=P[i]>0?log(P[i]):-1e9;
 int*left=calloc(R+1,4),*seen=calloc(R+1,4);for(int i=0;i<m;i++)if(rep[i]>=0)left[rep[i]]++;
 int maxs=(2*band+2)*cap;
 double*S=malloc(maxs*8),*S2=malloc(maxs*8);uint64_t*H=malloc(maxs*8),*H2=malloc(maxs*8);int*A=malloc((size_t)maxs*(R+1)*4),*A2=malloc((size_t)maxs*(R+1)*4);
 int*st=calloc(n+2,4),*ct=calloc(n+2,4),*st2=calloc(n+2,4),*ct2=calloc(n+2,4);
 int**bpP=malloc(m*sizeof(int*));unsigned char**bpL=malloc(m*sizeof(char*));
 C*c=malloc((size_t)cap*(K+1)*sizeof(C));int hs=1;while(hs<cap*8)hs*=2;uint64_t*set=malloc(hs*8);
 ct[0]=1;S[0]=0;H[0]=1;for(int r=0;r<=R;r++)A[r]=-1;
 int last=0;
 for(int i=0;i<m;i++){
  int r=rep[i],k=r>=0?seen[r]:0;if(r>=0){seen[r]++;left[r]--;}
  int act=r>=0&&left[r]>0;int N=0;memset(ct2,0,(n+2)*4);
  int*PP=malloc(maxs*4);unsigned char*LL=malloc(maxs);
  int a0=i+1,a1=i+1;while(a0>0&&anc[a0]<0)a0--;while(anc[a1]<0)a1++;int mid=a0==a1?anc[a0]:(int)(anc[a0]+(double)(i+1-a0)*(anc[a1]-anc[a0])/(a1-a0)),lo=mid-band,hi=mid+band;if(lo<i+1)lo=i+1;if(hi>n-(m-i-1))hi=n-(m-i-1);
  if(lo<anc[a0]+(i+1-a0))lo=anc[a0]+(i+1-a0);if(hi>anc[a1]-(a1-i-1))hi=anc[a1]-(a1-i-1);
  for(int q=lo;q<=hi;q++){int nc=0;
   for(int L=1;L<=K&&L<=q;L++){int p=q-L;if(!ct[p])continue;int x=p*W+L;if(P[x]<=0)continue;double l0=lp[x];int id=ids[x];
    double nomatch=k?log(alpha/(alpha+k))+l0:l0,match=k?log((alpha*P[x]+k)/(alpha+k)):l0;
    for(int z=0;z<ct[p];z++){int s=st[p]+z;C*o=c+nc++;o->par=s;o->L=L;
     int old=r>=0?A[(size_t)s*(R+1)+r]:-1;o->s=S[s]+((k&&old==id)?match:nomatch);
     uint64_t h=H[s];if(r>=0){if(old>=0)h^=mix(((uint64_t)(r+1)<<32)|old);if(act)h^=mix(((uint64_t)(r+1)<<32)|id);}o->h=h;}}
   if(!nc)continue;qsort(c,nc,sizeof(C),cmp);memset(set,0,hs*8);st2[q]=N;
   for(int z=0;z<nc&&ct2[q]<cap;z++){uint64_t h=c[z].h|1;size_t u=(h>>7)&(hs-1);int dup=0;while(set[u]){if(set[u]==h){dup=1;break;}u=(u+1)&(hs-1);}if(dup)continue;set[u]=h;
    S2[N]=c[z].s;H2[N]=c[z].h;int*a=A2+(size_t)N*(R+1);memcpy(a,A+(size_t)c[z].par*(R+1),(R+1)*4);
    if(r>=0)a[r]=act?ids[(q-c[z].L)*W+c[z].L]:-1;
    PP[N]=c[z].par;LL[N]=c[z].L;N++;ct2[q]++;}
  }
  bpP[i]=realloc(PP,(N+1)*4);bpL[i]=realloc(LL,N+1);if(!N)return -1-i;
  void*t;
  t=S;S=S2;S2=t;t=H;H=H2;H2=t;t=A;A=A2;A2=t;t=st;st=st2;st2=t;t=ct;ct=ct2;ct2=t;
 }
 int s=st[n];*score=S[s];int p=n;for(int i=m-1;i>=0;i--){ends[i]=p;p-=bpL[i][s];s=bpP[i][s];}
 for(int i=0;i<m;i++){free(bpP[i]);free(bpL[i]);}
 free(bpP);free(bpL);free(lp);free(left);free(seen);free(S);free(S2);free(H);free(H2);free(A);free(A2);free(st);free(ct);free(st2);free(ct2);free(c);free(set);
 return p;}

