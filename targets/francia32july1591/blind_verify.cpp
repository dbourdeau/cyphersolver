// Blind ciphertext-only homophonic solver for verifying Catalogue #881 key recovery.
// Reads order-4 Italian LM log-probs from model.bin and anonymous token stream from stdin.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>

constexpr int A = 24;
constexpr int CTX = A * A * A * A;
const std::string ALPHABET = "abcdefghiklmnopqrstuwxyz";
float logp[CTX];

double score(const std::vector<int>& text, const std::vector<int>& key) {
    int h = 0, run = 0, counts[A] = {};
    double total = 0.0;
    int valid = 0;
    for (int x : text) {
        if (x < 0) {
            run = h = 0;
            continue;
        }
        int a = key[x];
        ++counts[a];
        ++valid;
        h = (h * A + a) % CTX;
        if (++run >= 4) total += logp[h];
    }
    for (int n : counts) {
        if (n) total -= 0.65 * n * std::log(double(n) / std::max(1, valid));
    }
    return total;
}

int main(int argc, char** argv) {
    std::ifstream fin("model.bin", std::ios::binary);
    if (argc != 4 || !fin.read(reinterpret_cast<char*>(logp), sizeof(logp))) return 1;
    int seed = std::stoi(argv[1]);
    int restarts = std::stoi(argv[2]);
    int steps = std::stoi(argv[3]);
    int n, k;
    if (!(std::cin >> n >> k) || n <= 0 || k <= 0) return 1;
    std::vector<int> text(n), key(k), best_key(k);
    for (int& x : text) {
        if (!(std::cin >> x) || x < -1 || x >= k) return 1;
    }
    std::mt19937 rng(seed);
    const std::string pool = "aeiourtnlsdcmphgbfz";
    auto rand_letter = [&]() { return (int)ALPHABET.find(pool[rng() % pool.size()]); };
    double best = -1e18;
    for (int r = 0; r < restarts; ++r) {
        for (int& x : key) x = rand_letter();
        double cur = score(text, key);
        for (int i = 0; i < steps; ++i) {
            int x = rng() % k, y = rng() % k;
            int a = key[x], b = key[y];
            if (rng() % 2) std::swap(key[x], key[y]);
            else key[x] = rand_letter();
            if (key[x] == a) continue;
            double delta = score(text, key) - cur;
            double temp = 5.5 * std::pow(0.015, double(i) / steps);
            if (delta >= 0 || delta > temp * std::log((rng() + 1.0) / 4294967297.0)) {
                cur += delta;
            } else {
                key[x] = a;
                key[y] = b;
            }
        }
        if (cur > best) {
            best = cur;
            best_key = key;
        }
    }
    std::cout << best << ' ';
    for (int v : best_key) std::cout << ALPHABET[v];
    std::cout << '\n';
    return 0;
}
