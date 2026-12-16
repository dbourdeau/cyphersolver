// Exhaustive keyword and geometry test. The supplied tasks contain seven rows each.
#include <fstream>
#include <array>
#include <vector>
#include <iostream>
#include <iomanip>
#include <sstream>
using namespace std;
using K=array<int,55>;
float table[29*29*29*29];
struct Trial{string name;vector<int> txt;double best=-1e30;int grid=-1,word=-1;};
int main(int argc,char** argv){
 if(argc!=2)return 2;
 ifstream weights(argv[1],ios::binary);
 if(!weights.read((char*)table,sizeof table))return 3;
 int g,w;cin>>g>>w;
 vector<array<int,26>> grids(g),alphabets(w);
 for(auto &a:grids)for(int &x:a)cin>>x;
 for(auto &a:alphabets)for(int &x:a)cin>>x;
 string line;getline(cin,line);
 vector<Trial>tasks;
 while(getline(cin,line)){
    stringstream r(line);Trial t;int x;r>>t.name;
    while(r>>x)t.txt.push_back(x);
    if(!t.txt.empty())tasks.push_back(t);
 }
 for(int gi=0;gi<g;gi++){
    K key;key.fill(27);key[0]=0;
    for(int wi=0;wi<w;wi++){
        for(int i=0;i<26;i++)key[grids[gi][i]]=alphabets[wi][i];
        for(auto &t:tasks){
            double s=0;int a=0,b=0,c=0;
            for(int i:t.txt){
                int d=key[i];
                if(d==0){a=b=c=0;continue;}
                s+=table[((a*29+b)*29+c)*29+d];
                a=b;b=c;c=d;
            }
            if(s>t.best){t.best=s;t.grid=gi;t.word=wi;}
        }
    }
 }
 for(const auto&t:tasks)cout<<t.name<<" "<<setprecision(10)<<t.best<<" "<<t.grid<<" "<<t.word<<endl;
}
