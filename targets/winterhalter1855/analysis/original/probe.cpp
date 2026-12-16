#include <algorithm>
#include <array>
#include <vector>
#include <numeric>
#include <fstream>
#include <sstream>
#include <iostream>
#include <cmath>
#include <random>
#include <string>
using namespace std;
using K=array<int,64>;
float w[26*26*26*26]; mt19937 gen;
inline double unif(){return (gen()+0.5)/4294967296.;}
using G=array<int,4>;
inline float score(G t,const K& k){return w[((k[t[0]]*26+k[t[1]])*26+k[t[2]])*26+k[t[3]]];}
int main(int argc,char** v){
 string model=v[1];ifstream(model+".table",ios::binary).read((char*)w,sizeof w);ifstream in(v[2]); string line;vector<vector<int>> tt;
 while(getline(in,line)){stringstream s(line);int a;vector<int> t;while(s>>a)t.push_back(a);tt.push_back(t);}
 float expected[26]={};
 ifstream(model+".prior",ios::binary).read((char*)expected,sizeof expected);
 int n=atoi(v[3]),iters=atoi(v[4]), mode=atoi(v[5]);gen.seed(777+mode);
 while(getline(cin,line)){
 stringstream sr(line);string label;sr>>label;int a;K skip={},freq={};while(sr>>a)skip[a]=1;
 vector<G> grams;vector<int> chars;
 for(auto t:tt){vector<int> f;for(int a:t)if(!skip[a]){if(!freq[a]++)chars.push_back(a);f.push_back(a);if(f.size()>=4)grams.push_back({f.end()[-4],f.end()[-3],f.end()[-2],f.back()});}}
 int A=chars.size();vector<G> gg[64][64];
 for(int a:chars)for(int b:chars)for(G g:grams)if(find(g.begin(),g.end(),a)!=g.end()||find(g.begin(),g.end(),b)!=g.end())gg[a][b].push_back(g);
 vector<int> letters; for(int i=0;i<26;i++)letters.push_back(i);string ex=model=="de"?"enisratdhulcgmo":model=="fr"?"eaisntrloudcmpv":"etaoinshrdlucmf";
 while(letters.size()<chars.size())letters.push_back(ex[letters.size()-26]-'a');
 while(chars.size()<26)chars.push_back(63-(chars.size()-A));
 int size=chars.size();
 int total=0;for(int a:chars) total+=freq[a];
 double pen[26][512]={};
 if(mode==2)for(int c=0;c<26;c++)for(int x=1;x<=total;x++)
 pen[c][x]=-1.22*x*log(x/(total*expected[c]));
 double record=-1e30;K best={};
 for(int run=0;run<n;run++){
 K key={};shuffle(letters.begin(),letters.end(),gen);
 for(int i=0;i<size;i++)key[chars[i]]=letters[i];
 double val=0;for(auto g:grams)val+=score(g,key);
 K hist={}; for (int a:chars) hist[key[a]]+=freq[a];
 for(int c=0;c<26;c++) val+=pen[c][hist[c]];
 for(int j=0;j<iters;j++){
 int a=chars[gen()%A],b=chars[gen()%size],before=key[a],after=key[b];bool change=mode&&(gen()%100<42);if(change)after=gen()%26;
 if(before==after)continue;const auto& gs=gg[a][change||b>54?a:b];
 double diff=0;for(auto g:gs)diff-=score(g,key);
 if(!change)key[b]=before;key[a]=after;for(auto g:gs)diff+=score(g,key);
 int delta=freq[a]-(change?0:freq[b]);
 diff+=pen[before][hist[before]-delta]-pen[before][hist[before]]+pen[after][hist[after]+delta]-pen[after][hist[after]];
 double tm=.25+11.*pow(1.-double(j)/iters,2);
 if(diff>=0||diff>tm*log(unif())){hist[before]-=delta;hist[after]+=delta;val+=diff;if(val>record){record=val;best=key;}}else{key[a]=before;if(!change)key[b]=after;}
 }
 }
 cout<<model<<" "<<label<<" "<<mode<<" "<<A<<" "<<grams.size()<<" "<<record/grams.size()<<" ";for(auto t:tt){for(int a:t)cout<<(skip[a]?'-':char(97+best[a]));cout<<" ";}cout<<endl;
 }
}
