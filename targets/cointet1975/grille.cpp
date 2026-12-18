// Read a dense en-modern log probability table on stdin, then 169 letters.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
using namespace std;

using Mask = array<int, 42>;
float lp[26*26*26*26];

int rotate_cell(int i) { return (i%13)*13 + 12-i/13; }

// Assign every cell to its pass. Scanning in index order sorts each pass.
array<int,168> route(const Mask &mask, int direction) {
    array<int,169> pass{};
    for (int j=0; j<42; ++j) {
        int cell = (j/7)*13+j%7;
        for (int r=0; r<4; ++r, cell=rotate_cell(cell))
            pass[cell] = (4+direction*(r-mask[j]))%4;
    }
    array<int,4> pos{0,42,84,126};
    array<int,168> order;
    for (int i=0; i<169; ++i)
        if (i!=84) order[pos[pass[i]]++] = i;
    return order;
}

string read_mask(const string &grid, const Mask &mask, int direction) {
    string s;
    s.reserve(168);
    for (int i : route(mask,direction)) s += grid[i];
    return s;
}

double score(const string &s) {
    int idx=0;
    double sum=0;
    for (size_t i=0; i<s.size(); ++i) {
        idx=(idx%(26*26*26))*26+s[i]-'A';
        if (i>=3) sum+=lp[idx];
    }
    return sum;
}

void search(const string &grid, const string &answer) {
    mt19937 rng(10782);
    uniform_real_distribution<double> uniform;
    double best=-1e9;
    string top;
    for (int dir : {1,-1}) {
        for (int trial=0; trial<60; ++trial) {
            Mask m;
            for (auto &v:m) v=rng()%4;
            double current=score(read_mask(grid,m,dir));
            for (int step=0; step<16000; ++step) {
                int j=rng()%42, old=m[j];
                m[j]=(old+1+rng()%3)%4;
                auto s=read_mask(grid,m,dir);
                double next=score(s), temp=12.0-11.8*step/16000;
                if (next>=current || uniform(rng)<exp((next-current)/temp))
                    current=next;
                else m[j]=old;
                if (next>best) {best=next; top=s;}
            }
        }
    }
    cout << best/165 << " ";
    if (!answer.empty()) cout << "exact=" << (top==answer);
    else cout << top;
    cout << endl;
}

int main() {
    string grid;
    cin.read(reinterpret_cast<char*>(lp),sizeof lp);
    if (!(cin>>grid) || grid.size()!=169) return 1;
    string prose="WHENWEARRIVEDATTHEHOUSETHEDOORWASOPENANDTHELIGHTWASSTILL"
                 "BURNINGINTHEHALLIWENTUPSTAIRSTOFINDOUTWHETHERANYONEHAD"
                 "HEARDTHESOUNDOFTHECARRIAGECOMINGDOWNTHEHILLINTHEMIDDLEOFTHENIGHT";
    prose.resize(168);
    mt19937 rng(1975);
    Mask m;
    for (auto &v:m) v=rng()%4;
    string control(169,'E');
    int j=0;
    for (int i:route(m,1)) control[i]=prose[j++];
    cout << "control "; search(control,prose);
    cout << "grid "; search(grid,"");
    for (int n=0; n<3; ++n) {
        shuffle(grid.begin(),grid.end(),rng);
        cout << "shuffle "; search(grid,"");
    }
}
