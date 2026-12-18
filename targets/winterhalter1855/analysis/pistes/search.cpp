// Substitution specifically for the Florinda puzzle. Training data only on stdin.
// The 39 possible diagram cells are kept even when only some occur in the sample.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <random>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using K=array<int,55>;
using G=array<int,4>;
float w[29*29*29*29],fr[29];
mt19937 gen;
inline double randu(){return (gen()+.5)/4294967296.;}
inline float score(G t,const K& k){return w[((k[t[0]]*29+k[t[1]])*29+k[t[2]])*29+k[t[3]]];}
int main(int argc,char** argv){
 if(argc!=4)return 2;
 string model=argv[1],line;int nr=stoi(argv[2]),it=stoi(argv[3]);
 ifstream table(model+".ng",ios::binary),freq(model+".one",ios::binary);
 if(!table.read((char*)w,sizeof w)||!freq.read((char*)(fr+1),26*sizeof(float)))return 3;
 while(getline(cin,line)){
    stringstream inp(line);string id,mode;unsigned seed;
    if(!(inp>>id>>seed>>mode))return 4;
    gen.seed(seed);int a; K n={};vector<G> grams;G q={};
    while(inp>>a){
        if(!a){q={};continue;}
        if(a<0||a>54||a%10==0|| (a>=30 && a%10>4))return 5;
        q={q[1],q[2],q[3],a};grams.push_back(q);n[a]++;
    }
    const int N=grams.size();if(!N||N>310)return 6;
    vector<int> pool[4],perm[4],known;K part={};
    // groups: unrestricted; one level of dots reserved for digits & punctuation;
    // chevrons reserved for figures; upper-case letters merged by outline.
    for(int t=1;t<=54;t++){
        if(t%10==0||(t>30&&t%10>4))continue;
        int d=t/10%3;
        if(mode[0]=='d') part[t]=(d==mode[1]-'0');
        if(mode=="cross") part[t]=t>=30;
        if(mode[0]=='b') part[t]=(d==mode[1]-'0')?1:((d+3-(mode[1]-'0'))%3==1?2:3);
        if(mode=="padding"&&t==7)continue;
        pool[part[t]].push_back(t);if(n[t])known.push_back(t);
    }
    for(int i=1;i<=26;i++)perm[mode[0]=='b'?(i<=13?2:3):0].push_back(i);
    int spec=pool[1].empty()?0:1;
    for(int i=0;i<10;i++)perm[spec].push_back(27);
    for(int i=0;i<(mode=="padding"?2:3);i++)perm[mode=="cross"&&i==2?0:spec].push_back(28);
    for(int g=0;g<4;g++)if(perm[g].size()!=pool[g].size())return 9;
    vector<G> touched[55][55];
    for(auto g:grams){
        for(int i=0;i<4;i++){
            int t=g[i];if(!t||find(g.begin(),g.begin()+i,t)!=g.begin()+i)continue;
            for(int j:pool[part[t]]){
                if(t>j&&find(g.begin(),g.end(),j)!=g.end())continue;
                touched[t][j].push_back(g);
                if(t!=j)touched[j][t].push_back(g);
            }
        }
    }
    double pen[29][312]={};
    for(int c=1;c<=28;c++)for(int x=1;x<=N;x++){
        if(c<=26)pen[c][x]=-.54*x*log(x/(N*.78*fr[c]));
        if(c==28)pen[c][x]=-.032*pow(max(0.,x-N*.15),2);
        if(c==27)pen[c][x]=-.027*pow(max(0.,x-N*.32),2);
    }
    K best={};double record=-1e30;bool homo=mode=="free";
    int runs=0;
    for(int run=0;run<nr;run++){
        K k={},hist={};
        for(int g=0;g<4;g++){
            shuffle(perm[g].begin(),perm[g].end(),gen);
            for(size_t i=0;i<perm[g].size();i++)k[pool[g][i]]=perm[g][i];
        }
        double val=0;
        for(int t:known)hist[k[t]]+=n[t];
        for(auto g:grams)val+=score(g,k);
        for(int c=1;c<=28;c++)val+=pen[c][hist[c]];
        for(int j=0;j<it;j++){
            int x=known[gen()%known.size()],p=part[x],y=pool[p][gen()%pool[p].size()];
            bool change=homo&&(gen()%100<42);if(change)y=x;
            int u=k[x],v=change?1+gen()%28:k[y];
            if(u==v)continue;
            auto& seq=touched[x][y];
            int delta=n[x]-(change?0:n[y]);double diff=0;
            for(auto g:seq)diff-=score(g,k);
            if(!change)k[y]=u;k[x]=v;
            for(auto g:seq)diff+=score(g,k);
            diff+=pen[u][hist[u]-delta]-pen[u][hist[u]]+pen[v][hist[v]+delta]-pen[v][hist[v]];
            double z=1.-double(j)/it,tm=.08+6.6*z*z;
            if(diff>=0||diff>tm*log(randu())){
               hist[u]-=delta;hist[v]+=delta;val+=diff;
               if(val>record){record=val;best=k;runs=run;}
            }else{k[x]=u;if(!change)k[y]=v;}
        }
    }
    // Never use arbitrary assignments to unseen cells for prediction.
    cout<<id<<" "<<setprecision(10)<<record/N<<" "<<runs<<" ";
    for(int t=0;t<=54;t++)cout<<(!n[t]?'?':best[t]==27?'#':best[t]==28?'_':char(96+best[t]));
    cout<<endl;
 }
}
