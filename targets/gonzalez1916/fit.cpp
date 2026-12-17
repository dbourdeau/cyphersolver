// Exhaustive Larra-model training on four shifted rows. No held-out data enter this program.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    std::array<std::vector<float>, 5> lm;
    int size = 1;
    for (int k = 1; k <= 4; ++k) {
        size *= 26;
        lm[k].resize(size);
        std::ifstream stream("es" + std::to_string(k) + ".bin", std::ios::binary);
        if (!stream.read(reinterpret_cast<char*>(lm[k].data()), size * sizeof(float))) return 3;
    }
    std::ifstream packet(argv[1]);
    int sign;
    std::vector<int> symbols;
    while (packet >> sign) symbols.push_back(sign);
    if (symbols.empty()) return 4;
    struct Result { double score; int rank; int mode; };
    std::vector<Result> best;
    const bool has_zero = std::find(symbols.begin(), symbols.end(), 0) != symbols.end();
    for (int rank = 0; rank < 26*26*26*26; ++rank) {
        int v = rank;
        std::array<int, 4> shifts{};
        for (int b = 3; b >= 0; --b) { shifts[b] = v % 26; v /= 26; }
        std::array<int, 100> key;
        for (int c = 1; c <= 100; ++c) key[c%100] = (shifts[(c-1)/26] + (c-1)%26) % 26;
        Result top{-INFINITY, rank, 0};
        for (int zero = 0; zero <= int(has_zero); ++zero) {
            double score = 0;
            int ctx = 0, k = 1;
            for (int c : symbols) {
                if (c < 0 || (!zero && c == 0)) {
                    if (c != -2) score -= std::log(26.);
                    ctx = 0; k = 1;
                } else {
                    int idx = ctx*26 + key[c];
                    score += lm[k][idx];
                    ctx = idx % (26*26*26);
                    k = std::min(4, k+1);
                }
            }
            if (score > top.score) top = {score,rank,zero};
        }
        if (best.size() < 2 || top.score > best[1].score) {
            best.push_back(top);
            std::stable_sort(best.begin(), best.end(), [](auto a, auto b){return a.score > b.score;});
            if (best.size() > 2) best.pop_back();
        }
    }
    for (auto r : best) {
        std::string heads(4,'A');
        for (int i=3; i>=0; --i) { heads[i] += r.rank%26; r.rank/=26; }
        std::cout << heads << " " << r.mode << " " << std::setprecision(16) << r.score << "\n";
    }
}
