#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <map>
#include <string>
#include <array>
#include <random>
#include <algorithm>
#include <cmath>
#include <cstdio>
using namespace std; typedef vector<int> V;
const int M=14; vector<string> T; vector<V> G; double lp[128]; double LS[M+1],LW[M+1]; const double A=0.3;
struct St{vector<vector<string>> z; map<int,map<string,int>> c; map<int,int> n;};
double p0(int g,const string&s){double x=(abs(g)>=200?LW:LS)[s.size()]; for(char ch:s)x+=lp[(int)ch]; return exp(x);}
double run(const vector<V>&G,mt19937&r,St&best){uniform_real_distribution<double>U(0,1);St s;s.z.resize(G.size());double bs=-1e18;
 const int IT=150; for(int it=0;it<IT;it++){double b=min(1.0,0.2+it/100.0); if(it>125)b=1+ (it-125)*0.2;
  for(size_t k=0;k<G.size();k++){const string&t=T[k];int n=G[k].size(),m=t.size();
   for(size_t i=0;i<s.z[k].size();i++){s.c[G[k][i]][s.z[k][i]]--;s.n[G[k][i]]--;}
   vector<vector<double>>F(n+1,V(0).size()?vector<double>():vector<double>(m+1,0)); vector<vector<array<double,M+1>>>W(n,vector<array<double,M+1>>(m+1)); F[n][m]=1;
   for(int i=n-1;i>=0;i--){int g=G[k][i];auto&cg=s.c[g];double ng=s.n[g];double mx=0;for(int j=0;j<=m;j++){double q=0;for(int l=0;l<=M;l++){W[i][j][l]=0;if(j+l>m)continue;if(F[i+1][j+l]==0)continue;string x=t.substr(j,l);auto f=cg.find(x);double c=f==cg.end()?0:f->second;double p=pow((c+A*p0(g,x))/(ng+A),b);p*=exp(2.8*b*l);W[i][j][l]=p*F[i+1][j+l];q+=W[i][j][l];}F[i][j]=q;mx=max(mx,q);}
     if(mx>0)for(int j=0;j<=m;j++)F[i][j]/=mx;}
   s.z[k].assign(n,"");int j=0;for(int i=0;i<n;i++){double q=0;for(int l=0;l<=M;l++)q+=W[i][j][l];double u=U(r)*q;int l=0,last=0;for(l=0;l<=M;l++){if(W[i][j][l]>0)last=l;u-=W[i][j][l];if(u<=0&&W[i][j][l]>0)break;}if(l>M)l=last;s.z[k][i]=t.substr(j,l);j+=l;s.c[G[k][i]][s.z[k][i]]++;s.n[G[k][i]]++;}
  }
  {for(size_t k=0;k<G.size();k++){size_t q=0;for(auto&x:s.z[k])q+=x.size();if(q!=T[k].size()){fprintf(stderr,"INCOMPLETE\n");exit(3);}}}
  if(it>90){double L=0;map<int,map<string,int>>c;map<int,int>n;for(size_t k=0;k<G.size();k++)for(size_t i=0;i<G[k].size();i++){int g=G[k][i];const string&x=s.z[k][i];L+=log((c[g][x]+A*p0(g,x))/(n[g]+A));c[g][x]++;n[g]++;}if(L>bs){bs=L;best=s;}}
 }return bs;}
int main(int c,char**v){ifstream f(v[1]);string l;while(getline(f,l)){auto p=l.find('|');T.push_back(l.substr(0,p));stringstream ss(l.substr(p+1));V g;int x;while(ss>>x)g.push_back(x);G.push_back(g);}
 map<char,int>h;int N=0;for(auto&t:T)for(char ch:t)h[ch]++,N++;for(auto&x:h)lp[(int)x.first]=log((double)x.second/N);
 double a[]={.05,.3,.33,.2,.06,.02,.01,.01,.005,.005,.004,.002,.002,.001,.001},w[]={.03,.02,.1,.17,.17,.13,.1,.08,.06,.05,.04,.02,.01,.01,.01};for(int i=0;i<=M;i++)LS[i]=log(a[i]),LW[i]=log(w[i]);
 int seed=atoi(v[2]);mt19937 r(1000+seed);auto H=G;if(seed>0)for(auto&g:H)shuffle(g.begin(),g.end(),r);
 double B=-1e18;map<int,map<string,int>>agree;map<int,int>cnt;for(auto&g:H)for(int x:g)cnt[x]++;
 for(int k=0;k<8;k++){St b;double x=run(H,r,b);B=max(B,x);printf("start %d %.2f\n",k,x);for(size_t q=0;q<H.size();q++){printf("S%zu:",q+1);for(size_t i=0;i<H[q].size();i++)printf(" %d=%s",H[q][i],b.z[q][i].c_str());puts("");}map<int,map<string,int>>cc;for(size_t q=0;q<H.size();q++)for(size_t i=0;i<H[q].size();i++)cc[H[q][i]][b.z[q][i]]++;for(auto&e:cc)for(auto&y:e.second)if(cnt[e.first]>1&&y.second>=2&&y.second*2>cnt[e.first])agree[e.first][y.first]++;}
 int ok=0;for(auto&e:agree)for(auto&y:e.second)if(y.second>=6&&y.first.size()){ok++;if(!seed)printf("  %d=%s (%d/8, n=%d)\n",e.first,y.first.c_str(),y.second,cnt[e.first]);}
 printf("seed %d best %.2f stable %d\n",seed,B,ok);}
