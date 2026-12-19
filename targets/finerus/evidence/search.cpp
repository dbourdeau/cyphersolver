#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
const int n=30,Q=n*n*n*n,T=n*n*n;
float quad[Q],tri[T],bi[n*n],mon[n];
int code(char c){return c==' '?29:c-'a';}
char sym(int a){return a==29?' ':char(a+'a');}
void learn(string line){
 int h=29;
 for(char c:line){int i=code(c); h=h%T*n+i;quad[h]++;tri[h%T]++;bi[h%900]++;mon[i]++;}
 for(int i=0;i<Q;i++){
  int a=i%T,b=i%900,c=i%n;
  float p1=(mon[c]+1)/(1+line.size());
  float p2=(bi[b]+50*p1)/(mon[b/n]+50);
  float p3=(tri[a]+15*p2)/(bi[a/n]+15);
  float p4=(quad[i]+10*p3)/(tri[i/n]+10);
  quad[i]=log(.30*p4+.35*p3+.30*p2+.05*p1)+.10*log(p2);
 }
}
using Key=array<int,30>;
int main(int argc,char**argv){
 string line;ifstream corpus(argv[1]);getline(corpus,line);learn(line);
 int ntry=atoi(argv[2]);
 while(getline(cin,line)){
  mt19937 gen(18020625);
  vector<int> c;for(char x:"  "+line+" ")c.push_back(code(x));
  auto score=[&](Key &k){float v=0;int h=29;for(int x:c){h=h%T*n+k[x];v+=quad[h];}return v;};
  Key k,best; iota(k.begin(),k.end(),0);float top=-1e9,aff=-1e9;Key f;
  for(int a=1;a<29;a++)for(int b=0;b<29;b++){
   for(int j=0;j<29;j++)k[j]=(a*j+b)%29;
   float s=score(k);if(s>aff){aff=s;f=k;}
  }
  for(int r=0;r<ntry;r++){
   if(r==0)k=f;else shuffle(k.begin(),k.begin()+29,gen);
   float v=score(k);
   for(int it=0;it<15000;it++){
    int a=gen()%29,b=gen()%29;if(a==b)continue;swap(k[a],k[b]);float t=score(k);
    if(t>=v || generate_canonical<double,32>(gen)<exp((t-v)/(5.0*(1.-it/15000)+0.12)))v=t;else swap(k[a],k[b]);
    if(v>top){best=k;top=v;}
   }
  }
  cout<<top<<" "<<aff<<" ";for(int v:best)cout<<sym(v);cout<<" ";for(int i:c)cout<<sym(best[i]);cout<<endl;
 }
}
