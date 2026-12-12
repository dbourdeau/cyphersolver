// Read an encoded sequence of four-grams, fixed assignments and a dense LM.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;

int main(int argc, char **argv) {
    int n, fixed, count, runs, steps;
    cin >> n >> fixed >> count >> runs >> steps;
    vector<int> key(n);
    for (auto &x : key) cin >> x;
    vector<array<int,4>> grams(count);
    for (auto &g : grams) for (int &x : g) cin >> x;
    vector<float> lm(n*n*n*n);
    if (!ifstream(argv[1], ios::binary).read((char*)lm.data(), lm.size()*sizeof(float))) return 1;
    auto score = [&]() {
        double s = 0;
        for (auto g : grams)
            s += lm[((key[g[0]]*n + key[g[1]])*n + key[g[2]])*n + key[g[3]]];
        return s;
    };
    mt19937 rng(2832);
    for (int i=0; i<runs; i++) {
        shuffle(key.begin()+fixed, key.end(), rng);
        double cur = score(), best = cur;
        auto solution = key;
        for (int step=0; step<steps; step++) {
            int a = fixed + rng()%(n-fixed), b = fixed + rng()%(n-fixed);
            if (a==b) continue;
            swap(key[a], key[b]);
            double s = score(), t = 0.12 + 7.0*pow(1.0-double(step)/steps, 2);
            if (s>cur || generate_canonical<double,32>(rng)<exp((s-cur)/t)) {
                cur = s;
                if (cur>best) { best = cur; solution = key; }
            } else swap(key[a], key[b]);
        }
        cout << best;
        for (int x:solution) cout << " " << x;
        cout << endl;
    }
}
