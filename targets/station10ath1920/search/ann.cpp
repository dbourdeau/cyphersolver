#include <bits/stdc++.h>
#include <thread>
using namespace std; typedef mt19937 R;
float U[1000]; static float J[1000][1000]; vector<vector<array<int,3>>> M; // d1, pair id, d4 ; -1 missing
double sc(int*b,int*p,int*c){double s=0;for(auto&m:M){int q=-1;for(auto&g:m){if(g[0]<0){q=-1;continue;}int i=b[g[0]]*100+p[g[1]]*10+c[g[2]];s+=U[i];if(q>=0)s+=J[q][i];q=i;}}return s;}
int main(int n,char**a){ // tables msgfile pairs(comma) restarts iters threads seed
 ifstream f(a[1]);for(auto&u:U)f>>u;for(auto&r:J)for(auto&x:r)f>>x; vector<string>P;{stringstream s(a[3]);string t;while(getline(s,t,','))P.push_back(t);}
 ifstream g(a[2]);string l;while(getline(g,l)){stringstream s(l);string w;s>>w;M.push_back({});while(s>>w){array<int,3>x{-1,-1,-1};if(w.find('.')==string::npos){auto k=find(P.begin(),P.end(),w.substr(1,2));if(k!=P.end())x={w[0]-'0',int(k-P.begin()),w[3]-'0'};}M.back().push_back(x);}}
 int RS=atoi(a[4]);long IT=atol(a[5]);int TH=atoi(a[6]);int seed=atoi(a[7]);
 struct Q{double s;int k[3][10];};vector<Q>res(RS);atomic<int>nx{0};vector<thread>t;
 for(int h=0;h<TH;h++)t.emplace_back([&]{int r;while((r=nx++)<RS){R e(seed*1000+r);Q q;for(auto&z:q.k){iota(z,z+10,0);shuffle(z,z+10,e);}
  double s=sc(q.k[0],q.k[1],q.k[2]);Q best=q;best.s=s;uniform_real_distribution<double>u(0,1);
  for(long i=0;i<IT;i++){double T=6.0*pow(0.35/6.0,double(i)/IT);int w=e()%3,x=e()%10,y=e()%10;if(x==y)continue;swap(q.k[w][x],q.k[w][y]);
   int w2=-1,x2,y2;if(e()%4==0){w2=e()%3;x2=e()%10;y2=e()%10;swap(q.k[w2][x2],q.k[w2][y2]);}
   double v=sc(q.k[0],q.k[1],q.k[2]);if(v>=s||u(e)<exp((v-s)/T)){s=v;if(s>best.s){best=q;best.s=s;}}else{if(w2>=0)swap(q.k[w2][x2],q.k[w2][y2]);swap(q.k[w][x],q.k[w][y]);}}
  res[r]=best;}});for(auto&x:t)x.join();
 sort(res.begin(),res.end(),[](const Q&a,const Q&b){return a.s>b.s;});
 for(int i=0;i<min(RS,6);i++){printf("%.2f ",res[i].s);for(auto&z:res[i].k){for(int x:z)printf("%d",x);printf(" ");}puts("");}}
