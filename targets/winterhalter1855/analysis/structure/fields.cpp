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
using K=array<int,90>;
using G=array<int,4>;
float w[29*29*29*29],freq[27];
mt19937 gen;
inline double unif(){return (gen()+0.5)/4294967296.;}
inline float score(G t,const K& k){return w[((k[t[0]]*29+k[t[1]])*29+k[t[2]])*29+k[t[3]]];}
int main(int argc,char** v){
 if(argc!=5)return 2;
 string model=v[1];ifstream table(model+".ng",ios::binary);if(!table.read((char*)w,sizeof w))return 3;
 ifstream single(model+".one",ios::binary);if(!single.read((char*)(freq+1),26*sizeof(float)))return 4;
 int nr=atoi(v[2]),it=atoi(v[3]);string method=v[4],line;
 while(getline(cin,line)){
 stringstream sr(line);string name;sr>>name;if(name.empty()) continue;
 gen.seed(7477);ifstream in(name+".tok");if(!in)return 5;
 vector<vector<int>> tt;vector<G> grams;K counts={},fixed={};
 vector<int> known,chars;
 int a;char l;
 while(sr>>a>>l){fixed[a]=l=='#'?27:l=='_'?28:l-'a'+1;}
 string u;
 while(getline(in,u)){stringstream s(u);vector<int>t,pad(3,0);
 while(s>>a){if(a<=0||a>54)return 9;t.push_back(a);pad.push_back(a);if(!counts[a]++)known.push_back(a);grams.push_back({pad.end()[-4],pad.end()[-3],pad.end()[-2],pad.back()});}tt.push_back(t);}
 if(grams.empty()||grams.size()>300) return 7;
 vector<G> gg[90][90];
 for(int i:known)if(!fixed[i]) chars.push_back(i);
 for(int i:chars)for(int j:chars)for(G g:grams)if(find(g.begin(),g.end(),i)!=g.end()||find(g.begin(),g.end(),j)!=g.end())gg[i][j].push_back(g);
 vector<int> letters; for(int i=1;i<=26;i++)letters.push_back(i);
 for(int i=0;i<10;i++)letters.push_back(27);
 for(int i=0;i<3;i++)letters.push_back(28);
 for(int i:known)if(fixed[i]){
 auto loc=find(letters.begin(),letters.end(),fixed[i]);if(loc==letters.end())return 8;letters.erase(loc);}
 int A=chars.size();int dummy=55;while(chars.size()<letters.size())chars.push_back(dummy++);
 int N=chars.size();double record=-1e30;K best={};
 int total=grams.size();
 double pen[29][320]={};
 for(int c=1;c<=28;c++)for(int x=1;x<=total;x++){
  if(c<=26)pen[c][x]=-.60*x*log(x/(total*.76*freq[c]));
  else if(c==28)pen[c][x]=-.016*pow(max(0.,x-total*.20),2);
  else pen[c][x]=-.012*pow(max(0.,x-total*.30),2);
 }
 for(int run=0;run<nr;run++){
 K key=fixed;shuffle(letters.begin(),letters.end(),gen);
 for(int i=0;i<N;i++)key[chars[i]]=letters[i];
 double val=0;for(auto g:grams)val+=score(g,key);
 K hist={};for(int c:known)hist[key[c]]+=counts[c];
 for(int c=1;c<=28;c++)val+=pen[c][hist[c]];
 for(int j=0;j<it;j++){
 int a=chars[gen()%A],b=chars[gen()%N],before=key[a],after=key[b];
 bool change=method=="free"&&(gen()%100<42);if(change)after=1+(gen()%28);
 if(before==after)continue;const auto& gs=gg[a][change||b>54?a:b];
 double diff=0;for(auto g:gs)diff-=score(g,key);
 if(!change)key[b]=before;key[a]=after;for(auto g:gs)diff+=score(g,key);
 int delta=counts[a]-(change?0:counts[b]);
 diff+=pen[before][hist[before]-delta]-pen[before][hist[before]]+pen[after][hist[after]+delta]-pen[after][hist[after]];
 double tm=.16+7.5*pow(1.-double(j)/it,2);
 if(diff>=0||diff>tm*log(unif())){hist[before]-=delta;hist[after]+=delta;val+=diff;if(val>record){record=val;best=key;}}else{key[a]=before;if(!change)key[b]=after;}
 }
 }
 cout<<model<<"\t"<<method<<"\t"<<line<<"\t"<<record/grams.size()<<"\t";for(auto t:tt){for(int a:t)cout<<(best[a]==27?'#':best[a]==28?'_':char(96+best[a]));cout<<" ";}cout<<endl;
 }
}
