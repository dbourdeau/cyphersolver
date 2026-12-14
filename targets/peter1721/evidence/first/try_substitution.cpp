// Seeded annealing trial for one ciphertext and one fixed plaintext scoring table.
#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>

int main(int argc, char **argv) {
    if (argc != 6) return 2;
    std::ifstream model(argv[1], std::ios::binary);
    std::ifstream stream(argv[2]);
    const int restarts = std::stoi(argv[3]);
    const int steps = std::stoi(argv[4]);
    std::mt19937 random(std::stoul(argv[5]));
    uint32_t base = 0;
    model.read(reinterpret_cast<char*>(&base), sizeof(base));
    if (!model || base == 0 || base > 40) return 2;
    std::vector<float> weights(base * base * base * base);
    model.read(reinterpret_cast<char*>(weights.data()), weights.size() * sizeof(float));
    if (!model || !stream) return 2;
    std::vector<unsigned> cipher;
    for (unsigned symbol; stream >> symbol;) {
        if (symbol >= base) return 2;
        cipher.push_back(symbol);
    }
    if (cipher.size() < 4) return 2;

    auto score = [&](const std::vector<unsigned>& key) {
        unsigned index = key[cipher[0]] * base * base + key[cipher[1]] * base + key[cipher[2]];
        const unsigned modulus = base * base * base;
        float total = 0;
        for (size_t i = 3; i < cipher.size(); ++i) {
            index = (index % modulus) * base + key[cipher[i]];
            total += weights[index];
        }
        return total;
    };

    float record = -1e10;
    std::vector<unsigned> key(base);
    std::uniform_int_distribution<unsigned> choose(0, base - 1);
    std::uniform_real_distribution<double> probability(0, 1);
    for (int restart = 0; restart < restarts; ++restart) {
        std::iota(key.begin(), key.end(), 0);
        std::shuffle(key.begin(), key.end(), random);
        float value = score(key);
        for (int step = 0; step < steps; ++step) {
            const auto left = choose(random);
            const auto right = choose(random);
            std::swap(key[left], key[right]);
            const float trial = score(key);
            const double temperature = 15 * std::pow(0.02, double(step) / steps);
            if (trial >= value || probability(random) < std::exp((trial - value) / temperature)) {
                value = trial;
            } else {
                std::swap(key[left], key[right]);
            }
            if (value <= record) continue;
            record = value;
            std::cout << restart << '\t' << step << '\t' << record;
            for (unsigned mapped : key) std::cout << '\t' << mapped;
            std::cout << '\n';
        }
    }
}
