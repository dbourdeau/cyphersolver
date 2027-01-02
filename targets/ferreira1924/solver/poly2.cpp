// As poly.cpp; in the runs file lower-case letters are words in clear, kept as context and not changed.
// Used for no. 393: poly2 <corpus A-Z> runs_no393.txt 5 120 14 1, then once more with fixed_no393.txt as a last argument (one line for each alphabet, A-Z, - = free)
// Periodic independent alphabets from ciphertext alone, hill climbing with annealing on 5-gram-ish (4-gram) Spanish statistics.
// poly <corpus A-Z text> <runs file: one run per line, A-Z or '.'> <period> <seconds> <threads> <seed> [plant]
// Column restarts at 0 with each run unless the run line starts with "@k " (start column k).
#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <random>
#include <chrono>
#include <map>
#include <numeric>
#include <algorithm>
#include <atomic>
#include <iterator>
#include <cmath>
#include <cstdio>
#include <thread>
#include <mutex>
using namespace std; typedef vector<int> V;
static vector<float> Q; 
int main(int c,char**v){
 ifstream f(v[1]); string t((istreambuf_iterator<char>(f)),{}); vector<double> n(26*26*26*26,0);
 string a; for(char x:t) if(x>='A'&&x<='Z') a+=x-'A';
 for(size_t i=3;i<a.size();i++) n[((a[i-3]*26+a[i-2])*26+a[i-1])*26+a[i]]++;
 double N=a.size(); Q.resize(n.size()); for(size_t i=0;i<n.size();i++) Q[i]=log10((n[i]+0.02)/N);
 int P=atoi(v[3]); vector<string> FX(P,string(26,45)); if(c>7){ifstream h(v[7]); string q; for(int i=0;i<P&&getline(h,q);i++) FX[i]=q;} double sec=atof(v[4]); int T=atoi(v[5]); int seed=atoi(v[6]);
 ifstream g(v[2]); string l; vector<int> ct,col,st; 
 while(getline(g,l)){ if(l.empty()||l[0]=='#')continue; int k=0,k0=0; if(l[0]=='@'){k=k0=atoi(l.c_str()+1); l=l.substr(l.find(' ')+1);} 
  bool first=true; bool prevlow=true; for(char x:l) if(x>='a'&&x<='z'){ ct.push_back(-2-(x-'a')); col.push_back(0); st.push_back(first); first=false; prevlow=true; } else if((x>='A'&&x<='Z')||x=='.'){ if(prevlow){k=k0;prevlow=false;} ct.push_back(x=='.'?-1:x-'A'); col.push_back(k%P); st.push_back(first); first=false; k++; } }
 int L=ct.size(); vector<int> W; for(int i=3;i<L;i++) if(!st[i]&&!st[i-1]&&!st[i-2]&&ct[i]!=-1&&ct[i-1]!=-1&&ct[i-2]!=-1&&ct[i-3]!=-1&&(ct[i]>=0||ct[i-1]>=0||ct[i-2]>=0||ct[i-3]>=0)) W.push_back(i);
 // windows touching (column,letter)
 vector<vector<vector<int>>> tw(P,vector<vector<int>>(26)); for(int w=0;w<(int)W.size();w++) for(int d=0;d<4;d++){int j=W[w]-d; if(ct[j]<0)continue; auto&x=tw[col[j]][ct[j]]; if(x.empty()||x.back()!=w) x.push_back(w);}
 mutex m; double best=-1e18; vector<V> bk; auto t0=chrono::steady_clock::now(); atomic<long> rs(0); map<string,int> hits;
 auto work=[&](int id){ mt19937 r(seed*1000+id); 
  while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<sec){ rs++;
   vector<V> k(P,V(26)); for(auto&x:k){iota(x.begin(),x.end(),0);shuffle(x.begin(),x.end(),r);} for(int q=0;q<P;q++)for(int x=0;x<26;x++)if(FX[q][x]!='-'){int z=find(k[q].begin(),k[q].end(),FX[q][x]-'A')-k[q].begin(); swap(k[q][x],k[q][z]);}
   vector<int> p(L); for(int i=0;i<L;i++) p[i]=ct[i]==-1?-1:ct[i]<-1?-2-ct[i]:k[col[i]][ct[i]];
   auto sw=[&](int w){int i=W[w];return Q[((p[i-3]*26+p[i-2])*26+p[i-1])*26+p[i]];};
   vector<float> s(W.size()); double S=0; for(size_t w=0;w<W.size();w++) S+=s[w]=sw(w);
   vector<vector<int>> pos(P*26); for(int i=0;i<L;i++) if(ct[i]>=0) pos[col[i]*26+ct[i]].push_back(i);
   vector<int> ws; vector<char> mk(W.size(),0); uniform_real_distribution<double> U(0,1);
   int IT=300000; for(int it=0;it<IT;it++){ double Tm=3.0*(1-double(it)/IT)+0.05; int q=r()%P,x=r()%26,y=r()%26; if(x==y||FX[q][x]!='-'||FX[q][y]!='-')continue; if(tw[q][x].empty()&&tw[q][y].empty())continue;
    ws.clear(); for(int w:tw[q][x]) if(!mk[w]){mk[w]=1;ws.push_back(w);} for(int w:tw[q][y]) if(!mk[w]){mk[w]=1;ws.push_back(w);} 
    swap(k[q][x],k[q][y]); for(int i:pos[q*26+x])p[i]=k[q][x]; for(int i:pos[q*26+y])p[i]=k[q][y];
    double D=0; for(int w:ws){mk[w]=0; D+=sw(w)-s[w];}
    if(D>=0||U(r)<exp(D/Tm*2.302)){ for(int w:ws)s[w]=sw(w); S+=D; }
    else { swap(k[q][x],k[q][y]); for(int i:pos[q*26+x])p[i]=k[q][x]; for(int i:pos[q*26+y])p[i]=k[q][y]; } }
   lock_guard<mutex> g(m); if(S>best+1e-6){ best=S; bk=k; printf("%.0fs restart %ld score/window %.4f\n",chrono::duration<double>(chrono::steady_clock::now()-t0).count(),rs.load(),best/W.size());
     string o; for(int i=0;i<L;i++){ if(st[i]) o+=" | "; o+= p[i]<0?'.':char((ct[i]<0?'a':'A')+p[i]); } puts(o.c_str()); fflush(stdout);} 
  }};
 vector<thread> th; for(int i=0;i<T;i++) th.emplace_back(work,i); for(auto&x:th)x.join();
 printf("letters %d windows %zu restarts %ld best %.4f\n",L,W.size(),rs.load(),best/W.size());
 for(int q=0;q<P;q++){ string o; for(int x=0;x<26;x++) o+=tw[q][x].empty()?'-':char('A'+bk[q][x]); printf("alphabet %d  cipher A-Z -> %s\n",q,o.c_str()); }
}
