// Homophonic substitution on the proposed two-figure groups.
// Input consists of anonymous symbol IDs. -1 interrupts the language context.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>

constexpr int A = 24;
constexpr int contexts = A * A * A * A;
const std::string alphabet = "abcdefghiklmnopqrstuwxyz";
float logp[contexts];

double score(const std::vector<int>& text, const std::vector<int>& key) {
    int h = 0, run = 0, counts[A] = {};
    double total = 0;
    for (int x : text) {
        if (x < 0) {
            run = h = 0;
            continue;
        }
        int a = key[x];
        ++counts[a];
        h = (h * A + a) % contexts;
        if (++run >= 4) total += logp[h];
    }
    // Reward diversity so that common sequences do not absorb the alphabet.
    for (int n : counts) {
        if (n) total -= .72 * n * std::log(double(n) / text.size());
    }
    return total;
}

int main(int argc, char** argv) {
    std::ifstream table("model.bin", std::ios::binary);
    if (argc != 3 || !table.read(reinterpret_cast<char*>(logp), sizeof(logp))) return 1;
    int n, k;
    if (!(std::cin >> n >> k) || n <= 0 || k <= 0) return 1;
    std::vector<int> text(n), key(k);
    for (int& x : text) {
        if (!(std::cin >> x) || x < -1 || x >= k) return 1;
    }
    std::mt19937 rng(std::stoi(argv[1]));
    const std::string pool = "aeiourtnlsdcmphgbfzq";
    auto letter = [&]() { return alphabet.find(pool[rng() % pool.size()]); };
    double best = -1e10;
    for (int loop = 0; loop < std::stoi(argv[2]); ++loop) {
        for (int& x : key) x = letter();
        double current = score(text, key);
        for (int i = 0; i < 22000; ++i) {
            int x = rng() % k, y = rng() % k;
            int a = key[x], b = key[y];
            if (rng() % 2) std::swap(key[x], key[y]);
            else key[x] = letter();
            if (key[x] == a) continue;
            double delta = score(text, key) - current;
            double temperature = 5.8 * std::pow(.02, i / 22000.);
            if (delta >= 0 || delta > temperature * std::log((rng()+1.) / 4294967297.)) {
                current += delta;
            } else {
                key[x] = a;
                key[y] = b;
            }
        }
        if (current > best) {
            best = current;
            std::cout << current << ' ';
            for (int v : key) std::cout << alphabet[v];
            std::cout << ' ';
            for (int v : text) std::cout << (v < 0 ? '.' : alphabet[key[v]]);
            std::cout << '\n';
        }
    }
}
