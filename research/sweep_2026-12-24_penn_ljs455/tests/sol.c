// recuit : signes -> 28 lettres, homophones permis (aucune contrainte), coups : changer une valeur ou echanger deux signes
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
float *L; static unsigned long long r=1; static inline unsigned R(){r^=r<<13;r^=r>>7;r^=r<<17;return (unsigned)(r>>11);} static inline double u(){return (R()&0xffffff)/16777216.0;}
int n,m,s[4000];double PEN;double fr[28];
static double sc(int*k){double t=0;int c[28]={0};for(int i=0;i+3<n;i++)t+=L[((k[s[i]]*28+k[s[i+1]])*28+k[s[i+2]])*28+k[s[i+3]]];
 // rappel des frequences de l'arabe : -PEN * n * KL(obs||arabe)
 for(int i=0;i<n;i++)c[k[s[i]]]++;double kl=0;for(int i=0;i<28;i++)if(c[i])kl+=(double)c[i]/n*log(c[i]/(n*fr[i]));return t-PEN*n*kl;}
int main(int c,char**v){L=malloc(614656*4);FILE*f=fopen(v[1],"rb");fread(L,4,614656,f);for(int i=0;i<28;i++){float x;fread(&x,4,1,f);fr[i]=x;}fclose(f);int rs=atoi(v[2]),it=atoi(v[3]);double T0=atof(v[4]),T1=atof(v[5]);PEN=atof(v[6]);
 while(scanf("%d %d",&n,&m)==2){for(int i=0;i<n;i++)scanf("%d",s+i);r=88172645463325252ULL^((unsigned long long)n<<32)^(s[0]*7919+s[1]*104729+s[n/2]*31);
  int best[400];double B=-1e18;
  for(int q=0;q<rs;q++){int k[400];for(int i=0;i<m;i++)k[i]=R()%28;double S=sc(k);
   for(int x=0;x<it;x++){double T=T0*pow(T1/T0,(double)x/it);int a=R()%m,b=-1,oa=k[a],ob=0;
     if(R()&1){k[a]=R()%28;}else{b=R()%m;ob=k[b];k[a]=ob;k[b]=oa;}
     double N=sc(k);if(N>=S||u()<exp((N-S)/T)){S=N;if(S>B){B=S;memcpy(best,k,sizeof k);}}else{k[a]=oa;if(b>=0&&b!=a)k[b]=ob;}}}
  printf("%.5f",B/(n-3));for(int i=0;i<m;i++)printf(" %d",best[i]);puts("");fflush(stdout);}
}
