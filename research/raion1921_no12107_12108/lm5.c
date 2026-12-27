// lm5 < corpus > lm5.f32 : 26^5 log10 probabilities, interpolated (Witten-Bell like)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(){double*p=malloc(26*sizeof(double)),*q;long P[7];P[0]=1;for(int i=1;i<7;i++)P[i]=P[i-1]*26;
 float*C[6];for(int k=1;k<=5;k++)C[k]=calloc(P[k],4);int c;long h=0;int n=0;
 while((c=getchar())!=EOF){if(c=='\n'){n=0;h=0;continue;}if(c<'a'||c>'z')continue;h=(h*26+c-'a')%P[5];n++;for(int k=1;k<=5;k++)if(n>=k)C[k][h%P[k]]++;}
 double t=0;for(int i=0;i<26;i++)t+=C[1][i];for(int i=0;i<26;i++)p[i]=(C[1][i]+1)/(t+26);
 for(int k=2;k<=5;k++){q=malloc(P[k]*sizeof(double));for(long x=0;x<P[k-1];x++){double s=0,d=0;for(int a=0;a<26;a++){double v=C[k][x*26+a];s+=v;d+=v>0;}
   double w=3*d+2;for(int a=0;a<26;a++)q[x*26+a]=(C[k][x*26+a]+w*p[(x*26+a)%P[k-1]])/(s+w);}free(p);p=q;}
 float*o=malloc(P[5]*4);for(long i=0;i<P[5];i++)o[i]=log10(p[i]);fwrite(o,4,P[5],stdout);}
