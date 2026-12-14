#include <algorithm>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
#include <string>
using namespace std;
float w[531441];
double score(const vector<unsigned char>&t, const vector<int>&loc){
 int a=19682;double v=0;for(int i:loc){a=a*27+t[i];v+=w[a];a%=19683;}return v/t.size();
}
int main(int argc,char**argv){
 ifstream model(argv[1],ios::binary);model.read((char*)w,sizeof(w));if(!model)return 2;
 ifstream f(argv[2]);int L,m,n;f>>L>>m>>n;vector<int>k(m);for(int&i:k)f>>i;
 vector<vector<unsigned char>>cand;
 string s;while(f>>s){if(s.size()!=L)return 3;vector<unsigned char>a;for(char c:s)a.push_back(c=='?'?26:c-65);cand.push_back(a);}
 if(cand.size()!=n)return 4;
 mt19937 gen(19201210+L);vector<int>idx(L);iota(idx.begin(),idx.end(),0);
 for(int rep=0;rep<=99;rep++){
 vector<int>loc(L);if(rep)shuffle(k.begin(),k.end(),gen);
 sort(idx.begin(),idx.end(),[&](int a,int b){return k[a%m]!=k[b%m]?k[a%m]<k[b%m]:a<b;});
 for(int j=0;j<L;j++)loc[idx[j]]=j;
 double best=-1e9;int at=-1;
 for(int j=0;j<n;j++){double z=score(cand[j],loc);if(z>best){best=z;at=j;}}
 cout<<rep<<'\t'<<best<<'\t'<<at<<'\n'<<flush;
 }
}
