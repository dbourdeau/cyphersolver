#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float q[456976]; static int T[2000],N,K; static unsigned long long s;
static inline unsigned r(){s^=s<<13;s^=s>>7;s^=s<<17;return s>>32;}
static double u(){return r()/4294967296.0;}
static double F[26]={.105,.009,.043,.037,.120,.011,.017,.012,.108,.001,.0005,.058,.028,.069,.095,.029,.007,.064,.052,.062,.035,.014,.0002,.001,.0005,.009};static double W=1.0;
static double sc(int*k){double t=0;int h[26]={0};for(int i=0;i<N;i++)h[k[T[i]]]++;for(int i=0;i<26;i++)if(h[i])t-=W*h[i]*log(h[i]/(N*F[i]));int a=k[T[0]],b=k[T[1]],c=k[T[2]];for(int i=3;i<N;i++){int d=k[T[i]];t+=q[((a*26+b)*26+c)*26+d];a=b;b=c;c=d;}return t;}
int main(int ac,char**av){FILE*f=fopen("n4.bin","rb");fread(q,4,456976,f);fclose(f);for(int a=0;a<26;a++)for(int b=0;b<26;b++){q[a*17576+b*(676+26+1)]=-9;q[b*17576+a*703]=-9;q[a*(17576+676+26)+b]=-9;}
 s=atoll(av[1])*7919+12345;int R=atoi(av[2]);int sh=atoi(av[3]);int IT=atoi(av[4]);scanf("%d %d",&N,&K);for(int i=0;i<N;i++)scanf("%d",T+i);
 for(int i=0;i<20;i++)r();
 if(sh)for(int i=N-1;i>0;i--){int j=r()%(i+1);int t=T[i];T[i]=T[j];T[j]=t;}
 const char*L="aaaabbccddeeeefgghiiiillmmnnnooooppqrrrsssttttuuvz";int nl=strlen(L);
 for(int z=0;z<R;z++){int k[200],b[200];for(int i=0;i<K;i++)k[i]=L[r()%nl]-97;double c=sc(k),B=c;memcpy(b,k,sizeof k);
  for(int it=0;it<IT;it++){double t=12.0*pow(0.02,(double)it/IT);int i=r()%K,o=k[i],j=-1,p=0;
   if(r()%3){k[i]=L[r()%nl]-97;}else{j=r()%K;p=k[j];k[j]=o;k[i]=p;}
   double n=sc(k);if(n>=c||u()<exp((n-c)/t)){c=n;if(c>B){B=c;memcpy(b,k,sizeof k);}}else{if(j>=0)k[j]=p;k[i]=o;}}
  printf("%.2f ",B);for(int i=0;i<K;i++)putchar(b[i]+97);putchar(32);for(int i=0;i<N;i++)putchar(b[T[i]]+97);puts("");fflush(stdout);}
}
