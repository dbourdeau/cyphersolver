#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>

constexpr int alphabet = 33;
constexpr int quadCount = alphabet * alphabet * alphabet * alphabet;
constexpr int restarts = 40;
constexpr int iterations = 15000;
constexpr int controls = 19;
using Quad = std::array<int, 4>;

struct Candidate {
    double score = -1e30;
    std::vector<int> key;
};

double contribution(const std::vector<float>& model, const Quad& quad,
                    const std::vector<int>& key) {
    auto [a, b, c, d] = quad;
    return model[((key[a] * alphabet + key[b]) * alphabet + key[c]) * alphabet + key[d]];
}

Candidate fit(const std::vector<float>& model, const std::vector<int>& text, int symbols) {
    std::vector<Quad> quads;
    for (size_t i = 0; i + 3 < text.size(); ++i) {
        Quad window = {text[i], text[i + 1], text[i + 2], text[i + 3]};
        if (std::none_of(window.begin(), window.end(), [](int x) { return x < 0; })) {
            quads.push_back(window);
        }
    }

    std::vector<std::vector<int>> affected(alphabet * alphabet);
    for (int a = 0; a < symbols; ++a) {
        for (int b = a + 1; b < alphabet; ++b) {
            auto& list = affected[a * alphabet + b];
            for (size_t i = 0; i < quads.size(); ++i) {
                const auto& quad = quads[i];
                if (std::find(quad.begin(), quad.end(), a) != quad.end() ||
                    std::find(quad.begin(), quad.end(), b) != quad.end()) {
                    list.push_back(static_cast<int>(i));
                }
            }
        }
    }

    std::mt19937 random(945367);
    std::uniform_int_distribution<int> pick(0, alphabet - 1);
    std::uniform_real_distribution<double> uniform(0, 1);
    Candidate best;
    std::vector<int> key(alphabet);
    std::vector<double> cache(quads.size());
    std::vector<double> altered(quads.size());

    for (int restart = 0; restart < restarts; ++restart) {
        std::iota(key.begin(), key.end(), 0);
        std::shuffle(key.begin(), key.end(), random);
        double total = 0;
        for (size_t i = 0; i < quads.size(); ++i) {
            cache[i] = contribution(model, quads[i], key);
            total += cache[i];
        }

        for (int proposal = 0; proposal < iterations; ++proposal) {
            int a = pick(random);
            int b = pick(random);
            if (a > b) std::swap(a, b);
            if (a == b || a >= symbols) continue;
            const auto& changed = affected[a * alphabet + b];
            std::swap(key[a], key[b]);

            double delta = 0;
            for (int i : changed) {
                altered[i] = contribution(model, quads[i], key);
                delta += altered[i] - cache[i];
            }
            double cooling = static_cast<double>(iterations - proposal) / iterations;
            double heat = .18 + 10.0 * cooling * cooling;
            if (delta >= 0 || uniform(random) < std::exp(delta / heat)) {
                total += delta;
                for (int i : changed) cache[i] = altered[i];
                if (total > best.score) best = {total, key};
            } else {
                std::swap(key[a], key[b]);
            }
        }
    }
    return best;
}

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "usage: refit model.bin cipher.txt\n";
        return 2;
    }
    std::vector<float> model(quadCount);
    std::ifstream language(argv[1], std::ios::binary);
    if (!language.read(reinterpret_cast<char*>(model.data()), sizeof(float) * quadCount)) return 2;
    std::ifstream source(argv[2]);
    if (!source) return 2;
    std::vector<int> text;
    std::string symbols;
    for (char ch; source.get(ch);) {
        if (ch == ' ' || ch == '\n' || ch == '\r') continue;
        if (ch == '?') {
            text.push_back(-1);
            continue;
        }
        size_t index = symbols.find(ch);
        if (index == std::string::npos) {
            index = symbols.size();
            symbols += ch;
        }
        text.push_back(static_cast<int>(index));
    }
    if (symbols.size() > alphabet) return 2;
    std::vector<int> shuffled;
    std::copy_if(text.begin(), text.end(), std::back_inserter(shuffled),
                 [](int x) { return x >= 0; });
    std::mt19937 shuffleRandom(871154);
    std::cout << "symbols\t" << symbols << "\n";
    std::cout << "trial\tscore\tkey\n";
    std::cout << std::fixed << std::setprecision(8);
    for (int trial = 0; trial <= controls; ++trial) {
        auto sample = text;
        if (trial > 0) {
            std::shuffle(shuffled.begin(), shuffled.end(), shuffleRandom);
            auto next = shuffled.begin();
            for (int& x : sample) {
                if (x >= 0) x = *next++;
            }
        }
        Candidate best = fit(model, sample, static_cast<int>(symbols.size()));
        std::cout << trial << "\t" << best.score << "\t";
        for (size_t i = 0; i < symbols.size(); ++i) {
            if (i > 0) std::cout << ",";
            std::cout << best.key[i];
        }
        std::cout << std::endl;
    }
}
