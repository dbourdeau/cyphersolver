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
struct K{int seq[21]={6,7,3,4,11,16,19,0,5,20,8,1,12,13,2,10,17,9,15,14,18};int edit[20]={}; int offset[21]={};};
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
 for(int i=0;i<40;++i)for(int x:k.seq)r.push_back(s[40*x+(i+k.offset[x]+40)%40]);
 return r;
}
double rate(const K&k,const string&s){
 double sum=0;for(int i=0;i<21;i++)sum-=3*abs(k.offset[i]);int a=0,b=0,c=0,t=0;
 for(int i=0;i<40;++i)for(int x:k.seq){
  int d=s[40*x+(i+k.offset[x]+40)%40]-65;if(d<0){t=0;continue;}
  sum+= t==0? L1[d]:t==1? L2[c*26+d]:t==2? L3[(b*26+c)*26+d]:L4[((a*26+b)*26+c)*26+d];t++;a=b;b=c;c=d;
 }
 return sum;
}
int main(int argc,char**argv){
 ifstream f("../solve_caw_alphabetic_2026-12-12/llr.bin",ios::binary);rd(f,L1);rd(f,L2);rd(f,L3);rd(f,L4);
 int trial=atoi(argv[1]);mt19937 rng(6216+trial);
 string all,t;vector<int> lens;
 while(cin>>t){source.push_back(t);if(t[0]!='/'){all+=t;if(t.size()!=5)lens.push_back(t.size());}}
 if(all.size()!=724||lens.size()>=20)abort();
 if(trial){shuffle(all.begin(),all.end(),rng);int h=0;for(auto&g:source)if(g[0]!='/')for(auto &c:g)c=all[h++];}
 ne=lens.size();
 K best;for(int i=0;i<ne;i++)best.edit[i]=i?lens[i]+1:0;
 int init[]={19,17,14,16,0,5,20,8,1,12,13,2,15,11,10,9,18,6,7,3,4};int ei[]={0,2,0,3,5};
 copy(init,init+21,best.seq);copy(ei,ei+5,best.edit);
 double top=rate(best,build(best));
 cout<<"initial "<<top/724<<endl;
 auto randn=[&](int n){return rng()%n;};
 for(int r=0;r<6;r++){
  K k=best; string s=build(k);double old=top;
  for(int m=0;m<35000;m++){
   K z=k;int act=randn(10),x=randn(21),y=randn(21);
   if(x>y)swap(x,y);
   string alt;
   if(act<3){int h=randn(ne);z.edit[h]=randn(lens[h]+2);alt=build(z);}
   else if(act<5){z.offset[x]=int(randn(7))-3;}else if(act<7)swap(z.seq[x],z.seq[y]);
   else if(act==7)reverse(z.seq+x,z.seq+y+1);
   else if(x<y)rotate(z.seq+x,z.seq+x+1+randn(y-x),z.seq+y+1);
   double q=rate(z,act<3?alt:s);
   double temp=20*exp(-4.25*m/35000.);
   if(q>=old||generate_canonical<double,32>(rng)<exp((q-old)/temp)){
    k=z;old=q;if(act<3)s=alt;
    if(q>top){best=k;top=q;}
   }
  }
 }
 cout<<"best "<<top/724<<"\n";
 for(auto col:best.seq)cout<<col<<' ';cout<<"\n";
 for(int i=0;i<ne;i++)cout<<lens[i]<<":"<<best.edit[i]<<' ';cout<<endl;
 for(auto i:best.offset)cout<<i<<" ";cout<<endl; string out=plain(best,build(best));
 for(int i=0;i<840;i+=21)cout<<out.substr(i,21)<<endl;
}
