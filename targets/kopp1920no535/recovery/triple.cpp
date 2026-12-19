#include <numeric> 
#include <iostream>
#include <string>
#include <cmath>
#include <random>
#include <fstream>
#include <vector>
#include <algorithm>
#include <thread>
#include <atomic>
#include <mutex>
#include <cassert>
using namespace std;
constexpr int N=1280, M=55;
float tab[27*27*27*27];
struct State{int a[M];int gap[3];};
struct Job{
 string name,raw;
 int w,trial,nit,reps,add;
 void run();
};
mutex out;
void Job::run(){
 mt19937 rng(13107+unsigned(stoi(name))*37+w*85+trial*20031);
 auto pick=[&](int n){return int(rng()%n);};
 int length=raw.size(); int n=length+add,r=n%w,h=n/w,steps=1+(min(n,length)/5); assert(n>0&&n<N);
 unsigned char t[N],plain[N];
 for(int i=0;i<length;i++)t[i]=raw[i]=='?'?26:raw[i]-65;
 if(trial){
  vector<int> pos;for(int i=0;i<length;i++)if(t[i]!=26)pos.push_back(i);
  for(int i=pos.size()-1;i;i--)swap(t[pos[i]],t[pos[pick(i+1)]]);
 }
 auto score=[&](State &k){
  int b[M],o=0; int piv[3]={k.gap[0]*5,k.gap[1]*5,k.gap[2]*5};
  sort(piv,piv+3);
  int ins[3]={5,5,5};
  assert(add==15);
  int a1=piv[0],a2=piv[1]+5,a3=piv[2]+10;
  for(int i=0;i<w;i++)b[k.a[i]]=i;
  for(int j=0;j<w;j++){
   int x=b[j],z=h+(x<r);
   for(int i=0;i<z;i++,o++)plain[x+w*i]=o<a1?t[o]:o<a1+5?26:o<a2?t[o-5]:o<a2+5?26:o<a3?t[o-10]:o<a3+5?26:t[o-15];
  }
  int a=26*729+26*27+26;double s=0;
  for(int i=0;i<n;i++){
   int idx=a*27+plain[i]; s+=tab[idx]; a=idx%19683;
  }
  return s;
 };
 State best{};double peak=-1e9;
 for(int z=0;z<reps;z++){
  State k=best;
  if(z%3!=2){iota(k.a,k.a+w,0);shuffle(k.a,k.a+w,rng);for(int j=0;j<3;j++)k.gap[j]=pick(steps);}
  double now=score(k);
  double temp=(z%3==2?2.8:6.4)*sqrt(double(h)),q=exp(-4.8/nit);
  for(int m=0;m<nit;m++,temp*=q){
   State p=k;int op=pick(18),x=pick(w),y=pick(w);
   if(x>y)swap(x,y);
   if(op<6&&r){
    if(x<r)y=pick(r);else y=r+pick(w-r);
    if(x>y)swap(x,y);
   }
   if(op==10&&r){
    int a=pick(w-1),b=a+1;for(int j=0;j<w;j++){if(k.a[j]==a)x=j;if(k.a[j]==b)y=j;}
   }
   if(op>=13){
    int j=pick(3);p.gap[j]=op<=14?pick(steps):(p.gap[j]+steps+pick(9)-4)%steps;
   }else if(x==y)continue;
   else if(op<3||op==6||op==7||op==10)swap(p.a[x],p.a[y]);
   else if(op==3||op==8)reverse(p.a+x,p.a+y+1);
   else if(op==11&&r){
    int j=pick(r),l=r+pick(w-r);
    rotate(p.a+j,p.a+r,p.a+r+1);rotate(p.a+r,p.a+l,p.a+l+1);
   }
   else rotate(p.a+x,p.a+x+1+pick(y-x),p.a+y+1);
   double s=score(p);
   if(s>=now||generate_canonical<double,32>(rng)<exp((s-now)/temp)){
    k=p;now=s;
    if(s>peak){peak=s;best=k;}
   }
  }
 }
 score(best);
 lock_guard<mutex> l(out);
 cout<<name<<'\t'<<trial<<'\t'<<w<<'\t'<<peak/n<<'\t';
 for(int i=0;i<w;i++)cout<<(i?",":"")<<best.a[i];
 cout<<'\t';for(int i=0;i<n;i++)cout<<char(plain[i]==26?'?':plain[i]+65);cout<<'\t'<<5*best.gap[0]<<","<<5*best.gap[1]<<","<<5*best.gap[2]<<endl;
}
int main(int argc,char**argv){
 if(argc!=3)return 2;
 ifstream f(argv[2],ios::binary);assert(f.read((char*)tab,sizeof tab));
 vector<Job> jobs;
 int lo,hi,trials,steps,reps,add;string name;
 while(cin>>name>>lo>>hi>>trials>>steps>>reps>>add){
  ifstream a("streams/"+name+".txt");string raw;a>>raw;assert(!raw.empty()&&raw.size()<N&&lo>2&&hi<M);
  for(int w=lo;w<=hi;w++) for(int j=0;j<=trials;j++)jobs.push_back({name,raw,w,j,steps,reps,add});
 }
 atomic<int> task{0};vector<thread> pool;
 for(int k=0;k<atoi(argv[1]);k++)pool.emplace_back([&](){for(;;){auto j=task++;if(j>=jobs.size())break;jobs[j].run();}});
 for(auto& x:pool)x.join();
 return 0;
}
