/* Playfair simulated annealing (round 3, 14 Dec 2026). Usage: pfsa quad.bin seed restarts iters T0 CT1 [CT2 ...]
   Score: sum of log10 quadgram probabilities over the decrypts ('?' digraphs decode to '??' and break quadgrams).
   Prints the best square and score (per scored quadgram) of each restart. 5x5, I=J (J in cipher read as I). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static float *Q; static int ncts; static char *cts[16]; static int lens[16];
static unsigned long long rs; static double rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
static int ri(int n){ return (int)(rnd()*n); }
static double score(const char *sq, double *per){
  int pos[26]; for(int i=0;i<25;i++) pos[sq[i]-'A']=i; pos['J'-'A']=pos['I'-'A'];
  double s=0; int n=0; char buf[512];
  for(int k=0;k<ncts;k++){ const char *c=cts[k]; int L=lens[k];
    for(int i=0;i+1<L;i+=2){ char a=c[i],b=c[i+1];
      if(a=='?'||b=='?'){buf[i]='?';buf[i+1]='?';continue;}
      int pa=pos[a-'A'],pb=pos[b-'A'],ra=pa/5,ca=pa%5,rb=pb/5,cb=pb%5;
      if(ra==rb){buf[i]=sq[ra*5+(ca+4)%5];buf[i+1]=sq[rb*5+(cb+4)%5];}
      else if(ca==cb){buf[i]=sq[((ra+4)%5)*5+ca];buf[i+1]=sq[((rb+4)%5)*5+cb];}
      else{buf[i]=sq[ra*5+cb];buf[i+1]=sq[rb*5+ca];}
    }
    for(int i=0;i+3<L;i++){ if(buf[i]=='?'||buf[i+1]=='?'||buf[i+2]=='?'||buf[i+3]=='?') continue;
      s+=Q[(((buf[i]-'A')*26+(buf[i+1]-'A'))*26+(buf[i+2]-'A'))*26+(buf[i+3]-'A')]; n++; }
  }
  if(per) *per = n? s/n : -99; return s;
}
static void mv(char *s){ double m=rnd(); char t;
  if(m<0.85){int i=ri(25),j=ri(25); t=s[i];s[i]=s[j];s[j]=t;}
  else if(m<0.9){int a=ri(5),b=ri(5); for(int c=0;c<5;c++){t=s[a*5+c];s[a*5+c]=s[b*5+c];s[b*5+c]=t;}}
  else if(m<0.95){int a=ri(5),b=ri(5); for(int r=0;r<5;r++){t=s[r*5+a];s[r*5+a]=s[r*5+b];s[r*5+b]=t;}}
  else { for(int i=0;i<12;i++){t=s[i];s[i]=s[24-i];s[24-i]=t;} }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); Q=malloc(sizeof(float)*456976); fread(Q,sizeof(float),456976,f); fclose(f);
  rs=strtoull(argv[2],0,10)*2654435761ULL+1; int R=atoi(argv[3]); long it=atol(argv[4]); double T0=atof(argv[5]);
  ncts=argc-6; for(int k=0;k<ncts;k++){cts[k]=argv[6+k]; lens[k]=strlen(cts[k]);}
  const char *A25="ABCDEFGHIKLMNOPQRSTUVWXYZ";
  if(getenv("TESTSQ")){ double per; score(getenv("TESTSQ"),&per); printf("test %.4f\n",per); return 0; }
  for(int r=0;r<R;r++){ char sq[26],bs[26]; strcpy(sq,A25); for(int i=24;i>0;i--){int j=ri(i+1);char t=sq[i];sq[i]=sq[j];sq[j]=t;}
    if(getenv("START")) strcpy(sq,getenv("START"));   /* refinement: every restart starts from the given square */
    double s=score(sq,0), best=s; strcpy(bs,sq);
    for(long i=0;i<it;i++){ double T=T0*(1.0-(double)i/it)+0.05; char n[26]; strcpy(n,sq); mv(n); double ns=score(n,0);
      if(ns>s || rnd()<exp((ns-s)/T)){ strcpy(sq,n); s=ns; if(s>best){best=s;strcpy(bs,sq);} } }
    double per; score(bs,&per); printf("%.4f %s\n", per, bs); fflush(stdout);
  }
  return 0;
}
