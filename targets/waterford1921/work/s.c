// s SYSTEM cipher nwit seed : best over list + witnesses (cipher alphabet permuted for subst systems, positions shuffled for T)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float Q[456976]; static char (*W)[24]; static int nW; static unsigned long long rs;
static unsigned rnd(unsigned n){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)%n;}
static double sc(int*p,int n){double s=0;int m=0;for(int i=0;i+3<n;i++){if(p[i]<0||p[i+1]<0||p[i+2]<0||p[i+3]<0)continue;s+=Q[((p[i]*26+p[i+1])*26+p[i+2])*26+p[i+3]];m++;}return m?s/m:-99;}
static int kw(char*w,int*o,int*u){int n=0;memset(u,0,26*4);u[9]=1;for(;*w;w++){int c=*w-'A';if(c==9)c=8;if(!u[c]){u[c]=1;o[n++]=c;}}return n;}
static int K[1000000][26];static int nK;
static int layoutk(char*w,int*k){int t[26],u[26];int n=kw(w,t,u);if(n>13)return 0;for(int c=0;c<26&&n<13;c++)if(!u[c]){u[c]=1;t[n++]=c;}
 for(int i=0;i<26;i++)k[i]=i;int j=0;for(int c=25;c>=0&&j<12;c--)if(!u[c]){k[t[j]]=c;k[c]=t[j];j++;}return 1;}
static int firstk(char*w,int*k){int t[26],u[26];int n=kw(w,t,u);if(n>13)return 0;memset(u,0,sizeof u);u[9]=1;for(int i=0;i<26;i++)k[i]=i;
 for(int i=0;i<n;i++){int c=t[i];if(u[c])continue;u[c]=1;int r=25;while(r>=0&&u[r])r--;if(r<0)break;u[r]=1;k[c]=r;k[r]=c;}
 int a=0,b=25;for(;;){while(a<26&&u[a])a++;while(b>=0&&u[b])b--;if(a>=b)break;k[a]=b;k[b]=a;u[a]=u[b]=1;}return 1;}
static int dec(char sys,int wi,int var,int*c,int n,int*p){char*w=W[wi];int L=strlen(w);
 if(sys=='S'){int*k=K[wi*2+var];if(k[0]<0)return 0;for(int i=0;i<n;i++)p[i]=c[i]<0?-1:(k[c[i]]==9?8:k[c[i]]);return n;}
 if(sys=='V'){if(L>15)return 0;for(int i=0;i<n;i++){int k=w[i%L]-'A';p[i]=c[i]<0?-1:(var==0?(c[i]-k+26)%26:var==1?(k-c[i]+26)%26:(c[i]+k)%26);if(p[i]==9)p[i]=8;}return n;}
 if(sys=='T'){if(L>15)return 0;int o[24];for(int i=0;i<L;i++)o[i]=i;for(int i=1;i<L;i++)for(int j=i;j&&w[o[j]]<w[o[j-1]];j--){int t=o[j];o[j]=o[j-1];o[j-1]=t;}
  int x=0;for(int a=0;a<L;a++)for(int r=o[a];r<n;r+=L){if(var==0)p[r]=c[x++];else p[x++]=c[r];}return n;}
 if(sys=='P'){int t[26],u[26],pos[26];int m=kw(w,t,u);for(int i=0;i<26;i++)if(!u[i])t[m++]=i;for(int i=0;i<25;i++)pos[t[i]]=i;pos[9]=pos[8];
  int off=var;int q=0;for(int i=off;i+1<n;i+=2){if(c[i]<0||c[i+1]<0){p[q++]=-1;p[q++]=-1;continue;}int a=pos[c[i]],b=pos[c[i+1]];int ar=a/5,ac=a%5,br=b/5,bc=b%5;
   if(ar==br){p[q++]=t[ar*5+(ac+4)%5];p[q++]=t[br*5+(bc+4)%5];}else if(ac==bc){p[q++]=t[(ar+4)%5*5+ac];p[q++]=t[(br+4)%5*5+bc];}else{p[q++]=t[ar*5+bc];p[q++]=t[br*5+ac];}}return q;}
 return 0;}
typedef struct{double s;int w,v,d;}B;
static B run(char sys,int*c,int n,int top,B*tb){B b={-99,0,0,0};int nv=sys=='V'?3:2;int p[256];for(int d=0;d<2;d++){if(sys=='S'&&d==0)continue;if(sys=='P'&&d==1)continue;int*cc=c+3*d,nn=n-6*d;
 for(int v=0;v<nv;v++)for(int i=0;i<nW;i++){int m=dec(sys,i,v,cc,nn,p);if(!m)continue;double s=sc(p,m);if(s>b.s){b.s=s;b.w=i;b.v=v;b.d=d;}
  if(top&&s>tb[top-1].s){int dup=0;for(int k=0;k<top;k++)if(fabs(tb[k].s-s)<1e-9)dup=1;if(dup)continue;int k=top-1;while(k&&tb[k-1].s<s){tb[k]=tb[k-1];k--;}tb[k]=(B){s,i,v,d};}}}return b;}
int main(int a,char**v){FILE*f=fopen("w/quad.bin","rb");fread(Q,4,456976,f);fclose(f);W=malloc(24*500000);f=fopen("w/words.txt","r");while(fscanf(f,"%23s",W[nW])==1)nW++;fclose(f);
 char sys=v[1][0];int n=strlen(v[2]),c[256];for(int i=0;i<n;i++)c[i]=v[2][i]=='?'?-1:v[2][i]-'A';int nw=atoi(v[3]);rs=strtoull(v[4],0,10)*2654435761ULL+88172645463325252ULL;
 if(sys=='S')for(int i=0;i<nW;i++){if(!layoutk(W[i],K[2*i]))K[2*i][0]=-1;if(!firstk(W[i],K[2*i+1]))K[2*i+1][0]=-1;}
 int top=8;B tb[8];for(int i=0;i<8;i++)tb[i].s=-99;run(sys,c,n,top,tb);int p[256];
 for(int i=0;i<top;i++){int d=tb[i].d;int m=dec(sys,tb[i].w,tb[i].v,c+3*d,n-6*d,p);printf("%.4f %s v%d d%d ",tb[i].s,W[tb[i].w],tb[i].v,d);for(int j=0;j<m;j++)putchar(p[j]<0?'?':'a'+p[j]);puts("");}
 int ge=0;double mx=-99,su=0;for(int t=0;t<nw;t++){int e[256];if(sys=='T'){memcpy(e,c,sizeof e);for(int i=n-1;i>0;i--){int j=rnd(i+1),x=e[i];e[i]=e[j];e[j]=x;}}
  else{int l[25],m=0;for(int i=0;i<26;i++)if(i!=9)l[m++]=i;for(int i=24;i>0;i--){int j=rnd(i+1),x=l[i];l[i]=l[j];l[j]=x;}for(int i=0;i<n;i++)e[i]=c[i]<0?-1:l[c[i]>9?c[i]-1:c[i]];}
  B b=run(sys,e,n,0,0);su+=b.s;if(b.s>mx)mx=b.s;if(b.s>=tb[0].s)ge++;}
 if(nw)printf("WIT n=%d mean=%.4f max=%.4f ge=%d p=%.5f\n",nw,su/nw,mx,ge,(ge+1.0)/(nw+1));}
