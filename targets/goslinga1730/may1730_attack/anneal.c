/* Homophonic annealer: one letter per group. Score = 4-gram log-probability of the letters (lower orders at the start
   of a run) + log-probability of the groups given the letters, i.e. -log(number of groups that share the letter).
   Without the second term the search piles every group on a few common letters (first version, see RESULTS.md).
   stdin: lines "RUNLEN g g g ..." ; argv: corpus restarts seed. Prints the best score per letter and the letters. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define A 26
static float lp[A*A*A*A], l3[A*A*A], l2[A*A], l1[A]; static double c4[A*A*A*A], c3[A*A*A], c2[A*A], c1[A];
static unsigned long long s=1; static double R(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*(1.0/9007199254740992.0);}
int t[2000], st[2000], n=0, K=0, key[500], best[500], gb[500], freq[500]; 
static double pos(int i){int r=st[i]; int m=i-r; if(m==0) return l1[key[t[i]]]; if(m==1) return l2[key[t[i-1]]*A+key[t[i]]]; if(m==2) return l3[(key[t[i-2]]*A+key[t[i-1]])*A+key[t[i]]]; return lp[((key[t[i-3]]*A+key[t[i-2]])*A+key[t[i-1]])*A+key[t[i]]];}
static double all(){double x=0;int g[A]={0},h[A]={0};for(int k=0;k<K;k++){g[key[k]]++;h[key[k]]+=freq[k];}for(int e=0;e<A;e++)if(g[e])x-=h[e]*log(g[e]);for(int i=0;i<n;i++)x+=pos(i);return x;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");int a=0,b=0,d=0,ch;long N=0;
 while((ch=fgetc(f))!=EOF){if(ch<'a'||ch>'z')continue;int e=ch-'a';N++;c1[e]++;c2[d*A+e]++;c3[(b*A+d)*A+e]++;c4[((a*A+b)*A+d)*A+e]++;a=b;b=d;d=e;}
 for(int w=0;w<A;w++)for(int x=0;x<A;x++)for(int y=0;y<A;y++){double q3=0;for(int z=0;z<A;z++)q3+=c4[((w*A+x)*A+y)*A+z];double q2=0;for(int z=0;z<A;z++)q2+=c3[(x*A+y)*A+z];double q1=0;for(int z=0;z<A;z++)q1+=c2[y*A+z];
  for(int z=0;z<A;z++){double p1=(c1[z]+.5)/(N+13),p2=(c2[y*A+z]+5*p1)/(q1+5),p3=(c3[(x*A+y)*A+z]+5*p2)/(q2+5);l1[z]=log(p1);l2[y*A+z]=log(p2);l3[(x*A+y)*A+z]=log(p3);lp[((w*A+x)*A+y)*A+z]=log((c4[((w*A+x)*A+y)*A+z]+5*p3)/(q3+5));}}
 int rs=atoi(v[2]);s=strtoull(v[3],0,10)*2654435761ULL+1;int L;while(scanf("%d",&L)==1){int s0=n;for(int i=0;i<L;i++){scanf("%d",&t[n]);if(t[n]+1>K)K=t[n]+1;st[n]=s0;n++;}}
 for(int i=0;i<n;i++)freq[t[i]]++;
 double cum[A],q=0;for(int i=0;i<A;i++){q+=c1[i]/N;cum[i]=q;}
 double GB=-1e18;for(int r=0;r<rs;r++){for(int k=0;k<K;k++){double u=R();int e=0;while(e<A-1&&cum[e]<u)e++;key[k]=e;}double cur=all(),B=cur;memcpy(best,key,sizeof key);int IT=120000;
  for(int it=0;it<IT;it++){double T=3.0*pow(0.03,(double)it/IT);int k=R()*K,o=key[k];double u=R();int e=0;while(e<A-1&&cum[e]<u)e++;int k2=-1,o2=0;if(R()<.4){k2=R()*K;o2=key[k2];e=o2;}
   if(e==o)continue;key[k]=e;if(k2>=0)key[k2]=o;double nw=all();if(nw>=cur||R()<exp((nw-cur)/T)){cur=nw;if(cur>B){B=cur;memcpy(best,key,sizeof key);}}else{key[k]=o;if(k2>=0)key[k2]=o2;}}
  if(B>GB){GB=B;memcpy(gb,best,sizeof best);}}
 printf("%.4f ",GB/n);for(int i=0;i<n;i++){if(i&&st[i]==i)putchar('/');putchar('a'+gb[t[i]]);}putchar('\n');return 0;}
