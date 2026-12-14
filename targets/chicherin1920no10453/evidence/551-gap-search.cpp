#include <algorithm>
#include <array>
#include <cstring>
#include <numeric>
#include <random>
#include <fstream>
#include <iostream>
#include <string>
#include <cmath>
#include <thread>
#include <atomic>
#include <vector>
#include <mutex>
using namespace std;
float wt[27*27*27*27];
using ranktype=array<int,22>;
using slots=array<int,11>;
mutex mx;
int main(int argc,char**argv){
 ifstream model(argv[1],ios::binary);model.read((char*)wt,sizeof wt);
 string n,t;ranktype rank;for(int &i:rank)cin>>i;
 vector<pair<string,string>> tapes;while(cin>>n>>t)tapes.push_back({n,t});
 atomic<int> job{0};
 auto run=[&](){
 while(1){
 int j=job++,z=j%tapes.size(),trial=j/tapes.size();if(trial>atoi(argv[2]))break;
 mt19937 rng(1306677+trial);
 auto pick=[&](int n){return int(rng()%n);};
 ranktype key=rank;
 if(trial>0)shuffle(key.begin(),key.end(),rng);
 auto s=tapes[z].second;if(s.size()!=383)abort();
 int x[438],w[438],a[438],idx[438],ord[22],best[438];
 for(int i=0;i<383;i++)x[i]=s[i]=='?'?26:s[i]-65;
 for(int i=0;i<22;i++)ord[key[i]]=i;
 int m=0;for(int k:ord)for(int i=k;i<438;i+=22)idx[i]=m++;
 if(m!=438)abort();
 auto sc=[&](slots v){
 sort(v.begin(),v.end());int h=0,p=0;
 for(int b:v){int end=5*b;for(;h<end;h++)w[p++]=x[h];for(int e=0;e<5;e++)w[p++]=26;}
 for(;h<383;h++)w[p++]=x[h];
 double sum=0;int prev=19682;
 for(int i=0;i<438;i++){int y=27*prev+(a[i]=w[idx[i]]);sum+=wt[y];prev=y%19683;}
 return sum;
 };
 double high=-1e8;slots top{};
 int iterations=atoi(argv[3]);
 for(int restart=0;restart<6;restart++){
 slots g=top;
 if(restart<4){for(int &b:g)b=pick(77);}
 double u=sc(g),temp=12,fall=exp(-5./iterations);
 for(int i=0;i<iterations;i++,temp*=fall){
 slots v=g;int b=pick(11),ty=pick(10);
 if(ty<4)v[b]=pick(77);
 else if(ty<7)v[b]=clamp(v[b]+pick(7)-3,0,76);
 else if(ty<9)v[b]=v[pick(11)];
 else {int old=v[b],nv=pick(77);for(int&y:v)if(y==old)y=nv;}
 double d=sc(v);
 if(d>high){high=d;top=v;copy(a,a+438,best);}
 if(d>u||generate_canonical<double,32>(rng)<exp((d-u)/temp)){u=d;g=v;}
 }
 }
 sort(top.begin(),top.end());
 lock_guard<mutex> l(mx);cout<<tapes[z].first<<'\t'<<trial<<'\t'<<high/438<<'\t';for(int i:top)cout<<i*5<<',';cout<<'\t';for(int y:best)cout<<(y==26?'?':char(y+65));cout<<endl;
 }
 };
 vector<thread> pool;for(int i=0;i<5;i++)pool.emplace_back(run);for(auto &t:pool)t.join();
}
