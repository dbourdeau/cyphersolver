// fastscan BASE TEXT MODE [seed]  MODE: scan | control | pages
// Letter 4-gram model (22 letters + space) from BASE; every window of 3..5 words in every line of TEXT is scored as written and after
// 20 decodings. TEXT has "==> page <==" headers (MiDRASH) .
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> V; static float LP[23*23*23*23]; const int SP=22;
int cp2(int c){ // Hebrew code point -> 0..21
 static const int m[27]={0,1,2,3,4,5,6,7,8,9,10,10,11,12,12,13,13,14,15,16,16,17,17,18,19,20,21}; return (c>=0x5D0&&c<=0x5EA)?m[c-0x5D0]:-1;}
vector<V> words(const string&s){ vector<V> w; V c; bool paren=false; for(size_t i=0;i<s.size();){unsigned char a=s[i]; int cp,n; if(a<0x80){cp=a;n=1;}else if(a<0xE0){cp=((a&31)<<6)|(s[i+1]&63);n=2;}else if(a<0xF0){cp=0xFFFF;n=3;}else{cp=0xFFFF;n=4;} i+=n;
  int l=cp2(cp); if(l>=0)c.push_back(l); else if(cp==' '||cp=='.'||cp==','||cp==':'||cp=='/'||cp=='['||cp==']'){ if(c.size())w.push_back(c); c.clear(); if(cp=='['||cp==']')w.push_back(V());} }
 if(c.size())w.push_back(c); return w;}
string U(const V&t){string r;for(int x:t){ if(x==SP){r+=' ';continue;} static const int o[22]={0,1,2,3,4,5,6,7,8,9,11,12,14,16,17,18,20,22,23,24,25,26}; int c=0x5D0+o[x]; r+=char(0xC0|(c>>6)); r+=char(0x80|(c&63));} return r;}
float sc(const V&t){ int a=SP,b=SP,c=SP; float r=0; for(size_t i=0;i<=t.size();i++){int d=i<t.size()?t[i]:SP; r+=LP[((a*23+b)*23+c)*23+d]; a=b;b=c;c=d;} return r/(t.size()+1);}
vector<string> N; vector<array<int,23>> M; // decoders
void addm(string n,function<int(int)>f){array<int,23>a;for(int i=0;i<22;i++)a[i]=f(i);a[22]=22;N.push_back(n);M.push_back(a);}
V revw(const V&t){V r=t;size_t s=0;for(size_t i=0;i<=t.size();i++)if(i==t.size()||t[i]==SP){reverse(r.begin()+s,r.begin()+i);s=i+1;}return r;}
V decode(const V&t,int k){ V r(t.size()); int nm=M.size(); if(k==nm)return revw(t); if(k==nm+1){for(size_t i=0;i<t.size();i++)r[i]=M[0][t[i]];return revw(r);} for(size_t i=0;i<t.size();i++)r[i]=M[k][t[i]]; return r;}
int main(int c,char**v){
 vector<double>n4(23*23*23*23),n3(23*23*23),n2(529),n1(23); ifstream b(v[1]); string s; vector<vector<V>> base; double tot=0;
 while(getline(b,s)){auto w=words(s); base.push_back(w); V t; for(auto&x:w){ if(x.empty())continue; t.insert(t.end(),x.begin(),x.end()); t.push_back(SP);} int a=SP,B=SP,C=SP; for(int d:t){n4[((a*23+B)*23+C)*23+d]++;n3[(B*23+C)*23+d]++;n2[C*23+d]++;n1[d]++;tot++;a=B;B=C;C=d;}}
 for(int a=0;a<23;a++)for(int B=0;B<23;B++)for(int C=0;C<23;C++){double h4=0,h3=0,h2=0;for(int d=0;d<23;d++){h4+=n4[((a*23+B)*23+C)*23+d];h3+=n3[(B*23+C)*23+d];h2+=n2[C*23+d];}for(int d=0;d<23;d++){double p=(n1[d]+1)/(tot+23);p=(n2[C*23+d]+4*p)/(h2+4);p=(n3[(B*23+C)*23+d]+4*p)/(h3+4);p=(n4[((a*23+B)*23+C)*23+d]+4*p)/(h4+4);LP[((a*23+B)*23+C)*23+d]=log(p);}}
 addm("atbash",[](int i){return 21-i;}); addm("albam",[](int i){return (i+11)%22;});
 auto pr=[&](string n,vector<pair<int,int>>p){addm(n,[p](int i){for(auto q:p){if(q.first==i)return q.second;if(q.second==i)return q.first;}return i;});};
 pr("atbah",{{0,8},{1,7},{2,6},{3,5},{9,17},{10,16},{11,15},{12,14},{18,21},{19,20},{4,13}});
 int cy[9][3]={{0,9,18},{1,10,19},{2,11,20},{3,12,21},{4,13,-1},{5,14,-1},{6,15,-1},{7,16,-1},{8,17,-1}};
 for(int z=0;z<2;z++)addm(z?"aikbekar_prev":"aikbekar_next",[=](int i){for(auto&g:cy){int n=g[2]<0?2:3;for(int j=0;j<n;j++)if(g[j]==i)return g[(j+(z?n-1:1))%n];}return i;});
 addm("ahas_beta",[](int i){return i<14?i+7:(i<21?i-14:i);}); addm("ahas_beta_inv",[](int i){return i<7?i+14:(i<21?i-7:i);});
 for(int k:{1,2,3,21,20,19})addm("shift"+to_string(k>11?k-22:k),[k](int i){return (i+k)%22;});
 // three more alphabets of the key table in Paris, BnF, Hebreu 1456, f. 136r (view 280)
 addm("abgad",[](int i){return i^1;}); addm("arbaq",[](int i){return i<20?19-i:41-i;});
 pr("azbu",{{0,6},{1,5},{2,4},{7,21},{8,20},{9,19},{10,18},{11,17},{12,16},{13,15},{3,14}});
 N.push_back("rev_words");N.push_back("atbash_rev"); int K=N.size(); string mode=v[3];
 auto join=[&](const vector<V>&w,int i,int k){V t;for(int j=i;j<i+k;j++){if(w[j].empty())return V();if(j>i)t.push_back(SP);t.insert(t.end(),w[j].begin(),w[j].end());}return t;};
 if(mode=="control"){ // encode real windows, add OCR-like noise, count detections
  mt19937 g(7); for(double noise:{0.0,0.1,0.2}){ map<string,array<int,2>>R; int al[2]={0,0};
   for(int it=0;it<34000;it++){auto&w=base[g()%base.size()]; int k=3+g()%3; if((int)w.size()<k)continue; V t=join(w,g()%(w.size()-k+1),k); if(t.size()<12||t.size()>26)continue; int m=it%K; V e; // find encoder by inverting map
     if(m<(int)M.size()){array<int,23>inv;for(int i=0;i<23;i++)inv[M[m][i]]=i;e=t;for(int&x:e)x=inv[x];}else e=decode(t,m); 
     for(int&x:e)if(x!=SP&&g()%1000<noise*1000)x=g()%22; float a=sc(e),q=sc(decode(e,m)); bool ok=(a<-2.7&&q-a>1.0&&q>-2.45); R[N[m]][0]+=ok;R[N[m]][1]++;al[0]+=ok;al[1]++;}
   printf("noise %.1f: %d/%d ",noise,al[0],al[1]); for(auto&r:R)printf(" %s %d%%",r.first.c_str(),100*r.second[0]/r.second[1]); puts("");} return 0;}
 ifstream f(v[2]); string page; long ln=0; 
 struct P{int l;float s;int n;}; vector<P> pg; auto flush=[&](){ if(mode!="pages"||pg.empty())return; double S=0,NN=0; for(auto&p:pg){S+=p.s*p.n;NN+=p.n;} // worst run of 3..8 lines vs rest
   double bd=0;int bi=0,bk=0;double bs=0; for(int k=3;k<=8;k++)for(int i=0;i+k<=(int)pg.size();i++){double a=0,n=0;for(int j=i;j<i+k;j++){a+=pg[j].s*pg[j].n;n+=pg[j].n;} if(n<45||NN-n<100)continue; double in=a/n,out=(S-a)/(NN-n); double z=(out-in)*sqrt(n); if(z>bd){bd=z;bi=i;bk=k;bs=in;}}
   printf("%s\t%zu\t%.0f\t%.2f\t%.2f\t%d\t%d\t%.2f\n",page.c_str(),pg.size(),NN,S/NN,bd,pg[bi].l,bk,bs); pg.clear();};
 while(getline(f,s)){ if(s.rfind("==> ",0)==0){flush();page=s.substr(4,s.size()-8);ln=0;continue;} ln++; auto w=words(s);
  if(mode=="good"){for(int k=2;k<=6;k++){bool d=false;for(int i=0;i+k<=(int)w.size();i++){V t=join(w,i,k);if(t.size()<14||t.size()>40)continue;float q=sc(t);if(q>-2.0){printf("%.2f\t%s\t%ld\t%s\n",q,page.c_str(),ln,U(t).c_str());d=true;break;}}if(d)break;}continue;}
  if(mode=="pages"){V t;for(auto&x:w){if(x.empty())continue;if(t.size())t.push_back(SP);t.insert(t.end(),x.begin(),x.end());} if(t.size()>=4)pg.push_back({(int)ln,sc(t),(int)t.size()}); continue;}
  float best=0;string out; for(int k=1;k<=5;k++)for(int i=0;i+k<=(int)w.size();i++){V t=join(w,i,k); if(t.size()<10||t.size()>30)continue; float a=sc(t); if(a>-2.7)continue; for(int m=0;m<K;m++){V d=decode(t,m);float q=sc(d); if(q>-2.3&&q-a>1.0){float z=(q-a)*t.size(); if(z>best){best=z;char h[99];sprintf(h,"%.1f\t%zu\t%s\t%.2f\t%.2f\t",z,t.size(),N[m].c_str(),a,q);out=string(h)+page+"\t"+to_string(ln)+"\t"+U(t)+"\t"+U(d);}}}}
  if(best>0)puts(out.c_str()); }
 flush();}
