// Batched Smith-Waterman score only. One lane per independent query.
// Input: reference bytes, then binary equal-length query records. Output scores.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <vector>

using V = std::array<int16_t, 8>;
constexpr int MATCH = 2, MISMATCH = -2, OPEN = 5, EXTEND = 1;
constexpr int NEG = -10000;
std::vector<unsigned char> read(const char* path) {
    std::ifstream f(path, std::ios::binary);
    if (!f) throw std::runtime_error("cannot read input");
    return {std::istreambuf_iterator<char>(f), std::istreambuf_iterator<char>()};
}

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    const auto ref = read(argv[1]), queries = read(argv[2]);
    const size_t len = std::stoul(argv[3]);
    if (!len || len > 15000 || ref.empty() || queries.empty() || queries.size()%len)
        return 2;
    const size_t count = queries.size()/len;
    std::vector<V> h(len+1), f(len+1), q(len);
    for (size_t base=0; base<count; base+=8) {
        for (size_t j=0; j<len; ++j)
            for (size_t k=0; k<8; ++k)
                q[j][k] = queries[(base+std::min(k,count-base-1))*len+j];
        for (auto& x : h) x.fill(0);
        for (auto& x : f) x.fill(NEG);
        V best{};
        for (const auto c : ref) {
            V e, diag{};
            e.fill(NEG);
            for (size_t j=1; j<=len; ++j) {
                const V up = h[j];
                const V left = h[j-1];
                for (size_t k=0; k<8; ++k) {
                    e[k] = std::max<int>(left[k]-OPEN, e[k]-EXTEND);
                    f[j][k] = std::max<int>(up[k]-OPEN, f[j][k]-EXTEND);
                    const int s = diag[k]+(q[j-1][k]==255 || c==255?0:q[j-1][k]==c?MATCH:MISMATCH);
                    h[j][k] = std::max({0,s,(int)e[k],(int)f[j][k]});
                    best[k] = std::max(best[k],h[j][k]);
                }
                diag = up;
            }
        }
        for (size_t k=0; k<8 && base+k<count; ++k)
            std::cout << best[k] << '\n';
    }
}
