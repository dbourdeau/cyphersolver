#include <iostream>
#include <fstream>
#include <string>
#include <random>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
// Reads the Russian transliteration model by tttzqw with AI agents, as built in the Stomoniakov study.
float L1[26],L2[676],L3[17576],L4[456976];
template<size_t N>void rd(ifstream &f,float(&p)[N]){if(!f.read((char*)p,sizeof p))abort();}
struct K{int seq[21]={6,7,3,4,11,16,19,0,5,20,8,1,12,13,2,10,17,9,15,14,18};int edit[20]={};};
vector<string> source;
int ne;
string build(K k){
 string a,b;
 bool gap=false;
 for(int j=0,h=0;j<(int)source.size();++j){
  string g=source[j];if(g[0]=='/'){gap=true;continue;}
  if(g.size()!=5){
   int p=k.edit[h++];
   if(g.size()==4&&p<5)g.insert(p,"?");
   if(g.size()==6&&p<6)g.erase(p,1);
  }
  (gap?b:a)+=g;
 }
 return a+string(840-a.size()-b.size(),'?')+b;
}
string plain(K k,const string &s){
 string r;
 for(int i=0;i<40;++i)for(int x:k.seq)r.push_back(s[40*x+i]);
 return r;
}
float lp[27*27*27*27];
double rate(const K&k,const string&s){
 int a=26,b=26,c=26; double z=0;
 for(int i=0;i<40;i++)for(auto x:k.seq){
  int e=s[x*40+i]-65;if(e<0)e=26;
  z+=lp[((a*27+b)*27+c)*27+e];
  a=b;b=c;c=e;
 }
 return z;
}
int main(int argc,char**argv){
 ifstream f("warsaw/marginal.bin",ios::binary);rd(f,lp);
 int trial=atoi(argv[1]);mt19937 rng(6216+trial);
 string all,t;vector<int> lens;
 while(cin>>t){source.push_back(t);if(t[0]!='/'){all+=t;if(t.size()!=5)lens.push_back(t.size());}}
 if(all.size()!=724||lens.size()>=20)abort();
 if(trial){shuffle(all.begin(),all.end(),rng);int h=0;for(auto&g:source)if(g[0]!='/')for(auto &c:g)c=all[h++];}
 ne=lens.size();
 K best;for(int i=0;i<ne;i++)best.edit[i]=0;
 double top=rate(best,build(best));
 cout<<"initial "<<top/724<<endl;
 auto randn=[&](int n){return rng()%n;};
 for(int r=0;r<10;r++){
  K k=best;if(r%3==1)shuffle(k.seq,k.seq+21,rng); string s=build(k);double old=rate(k,s);
  for(int m=0;m<50000;m++){
   K z=k;int act=randn(10),x=randn(21),y=randn(21);
   if(x>y)swap(x,y);
   string alt;
   if(act<3){int h=randn(ne);z.edit[h]=randn(lens[h]==4?5:6);alt=build(z);}
   else if(act<6)swap(z.seq[x],z.seq[y]);
   else if(act==6)reverse(z.seq+x,z.seq+y+1);
   else if(x<y)rotate(z.seq+x,z.seq+x+1+randn(y-x),z.seq+y+1);
   double q=rate(z,act<3?alt:s);
   double temp=40*exp(-4.25*m/50000.);
   if(q>=old||generate_canonical<double,32>(rng)<exp((q-old)/temp)){
    k=z;old=q;if(act<3)s=alt;
    if(q>top){best=k;top=q;}
   }
  }
 }
 cout<<"best "<<top/724<<"\n";
 for(auto col:best.seq)cout<<col<<' ';cout<<"\n";
 for(int i=0;i<ne;i++)cout<<lens[i]<<":"<<best.edit[i]<<' ';cout<<endl;
 string out=plain(best,build(best));
 for(int i=0;i<840;i+=21)cout<<out.substr(i,21)<<endl;
}
