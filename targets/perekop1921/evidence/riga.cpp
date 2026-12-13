// CAW I.301.8.663/1 p.21. Exact incomplete columnar grid, 32 Cyrillic letters.
// Order is listed in wire sequence. Mutations on consecutive plaintext columns
// keep their lengths fixed when confined to either side of the last-row cut.
// Related approach: fable-caw colsa.c and Cyphersolver stomoniakov1921.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <numeric>
using namespace std;
constexpr int N=558;
using Key=array<int,64>;
static uint64_t seed;
static uint64_t nextR(){seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;return seed;}
static int pick(int n){return nextR()%n;}
static float Q2[1024],Q3[32768],Q4[1048576];
static unsigned char c[N],p[N];
int w,h,m;
template<class T> void readb(const char*fn,T &x){
    FILE*f=fopen(fn,"rb");if(!f || fread(&x,1,sizeof x,f)!=sizeof x)exit(2);fclose(f);
}
double score(const Key&k){
    int ptr=0;
    for(int j=0;j<w;j++){
        int col=k[j];
        for(int i=col;i<N;i+=w)p[i]=c[ptr++];
    }
    double s=0;unsigned g=0;int seen=0;
    for(auto a:p){
        if(a==32){seen=0;g=0;continue;}
        g=(g*32+a)&1048575;
        if(++seen>=4)s+=.58*Q4[g]+.30*Q3[g&32767]+.12*Q2[g&1023];
        else if(seen==3)s+=Q3[g];else if(seen==2)s+=Q2[g];
    }
    return s;
}
void moveKey(Key&k){
    int kind=pick(12),i=pick(w),j=pick(w);
    if(kind<2){swap(k[i],k[j]);return;}
    if(kind==2){j=(i+1+pick(3))%w;swap(k[i],k[j]);return;}
    if(kind==3){if(i>j)swap(i,j);rotate(k.begin()+i,k.begin()+i+pick(j-i+1),k.begin()+j+1);return;}
    int l=0,r=w;
    if(kind<10 && m>0){if(i<m)r=m;else l=m;}
    if(r-l<2)return;
    j=l+pick(r-l);if(i>j)swap(i,j);
    int a=i+pick(j-i+1)+1;
    for(int n=0;n<w;n++){
        int &x=k[n]; if(x<i||x>j)continue;
        if(kind==4 || kind==10){if(x==i)x=j;else if(x==j)x=i;}
        else if(kind==5)x=j+i-x;
        else x+= x<a ? j-a+1 : i-a;
    }
}
int main(int argc,char**argv){
    if(argc!=7)return 2;
    readb("q2.bin",Q2);readb("q3.bin",Q3);readb("q4.bin",Q4);readb(argv[1],c);
    for(w=atoi(argv[2]);w<=atoi(argv[3]);w++){
        if(w<2||w>64)return 2;
        h=N/w;m=N%w; int rounds=atoi(argv[4]),steps=atoi(argv[5]);
        double best=-1e9; Key win{};
        for(int r=0;r<rounds;r++){
            seed=strtoull(argv[6],nullptr,10)+r*17321+w*500009ULL;
            Key k{}; iota(k.begin(),k.end(),0);
            for(int i=w-1;i;i--)swap(k[i],k[pick(i+1)]);
            double s=score(k),temp=(r%2?2.5:4.)*sqrt(h/20.),ratio=pow(.035,1./steps);
            for(int z=0;z<steps;z++,temp*=ratio){
                Key v=k;moveKey(v);if(v==k)continue;
                double a=score(v);
                if(a>s || (nextR()>>11)*0x1p-53<exp((a-s)/temp)){k=v;s=a;}
                if(s>best){win=k;best=s;}
            }
        }
        printf("%d %.8f",w,best);
        for(int j=0;j<w;j++)printf(" %d",win[j]);
        printf("\n");fflush(stdout);
    }
}
